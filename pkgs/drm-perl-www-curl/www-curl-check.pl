# Daruma #229. Run the upstream tests unmodified, including the cookie and
# historical TLS cases. No issuer or proxy settings leave this process tree.
# SPDX-License-Identifier: Apache-2.0
use strict;
use warnings;
use File::Temp qw(tempdir);
use IPC::Open2;
use WWW::Curl::Easy;

use Cwd qw(realpath);
use Errno qw(EINVAL);
use WWW::Curl::Form ();
use WWW::Curl::Multi;
use WWW::Curl::Share ();

my ($server, $consumer, $expected_xs) = splice @ARGV, 0, 3;
die "missing fixtures or test command\n" unless $expected_xs && @ARGV;
my @xs = grep m{/auto/WWW/Curl/Curl\.bundle\z}, @DynaLoader::dl_shared_objects;
die "unexpected XS bundle\n" unless @xs == 1 && -f $expected_xs
    && realpath($xs[0]) eq realpath($expected_xs);
print "XS $xs[0], Perl $^V, WWW::Curl $WWW::Curl::VERSION\n";

my %values;
for my $name (@WWW::Curl::Easy::EXPORT) {
    die "duplicate $name\n" if exists $values{$name};
    my $value = WWW::Curl::Easy::constant($name);
    die "$name: $!" if $!;
    no strict 'refs';
    die "export $name\n" unless &{"main::$name"}() eq $value;
    $values{$name} = $value;
}
for my $pkg (qw(WWW::Curl::Form WWW::Curl::Share)) {
    no strict 'refs';
    for my $name (@{"$pkg\::EXPORT"}) {
        die "$pkg $name\n" unless exists $values{$name} && &{"$pkg\::$name"}() eq $values{$name};
    }
}
for my $bad (qw(CURLINC_CURL_H CURLOPT CURLOPTDEPRECATED CURL_DEPRECATED
                CURL_DID_MEMORY_FUNC_TYPEDEFS CURL_HAS_DECLSPEC_ATTRIBUTE
                CURL_IGNORE_DEPRECATION CURL_STRICTER CURL_LAST UNKNOWN_SYMBOL)) {
    my $v = WWW::Curl::Easy::constant($bad);
    die "non-value $bad\n" unless $! == EINVAL && $v == 0 && !exists $values{$bad};
}
open(my $api, '-|', $consumer) or die "C consumer: $!";
my $version = <$api> // die "missing C version\n";
my ($v) = $version =~ /^libcurl=(\d+\.\d+\.\d+)$/ or die $version;
die "wrong libcurl runtime\n" unless WWW::Curl::Easy::version() =~ m{^libcurl/\Q$v\E(?: |$)};
my $checked = 0;
while (<$api>) {
    my ($k, $value) = /^(CURL\w+)=(-?\d+)$/ or die "malformed C result: $_";
    die "C mismatch $k\n" unless exists $values{$k} && $values{$k} eq $value;
    $checked++;
}
close $api or die "C consumer failed ($?)\n";
die "incomplete C inventory\n" unless $checked > 23;
print scalar(keys %values), " Easy exports, $checked comparisons with libcurl $v\n";

umask 0077;
$| = 1;
my $dir = tempdir('www-curl-XXXXXXXX', TMPDIR => 1, CLEANUP => 1);
delete @ENV{qw(http_proxy https_proxy all_proxy no_proxy HTTP_PROXY
               HTTPS_PROXY ALL_PROXY NO_PROXY CURL_TEST_URL CURL_CA_BUNDLE
               SSL_CERT_FILE SSL_CERT_DIR SSLKEYLOGFILE OPENSSL_CONF
               HARNESS_OPTIONS HARNESS_PERL_SWITCHES)};

sub certificate {
    my ($name, @args) = @_;
    system('/usr/local/bin/openssl', 'req', '-new', '-x509', '-noenc',
           '-newkey', 'ec', '-pkeyopt', 'ec_paramgen_curve:prime256v1',
           '-days', '1', '-subj', "/CN=WWW-Curl fixture $name",
           '-keyout', "$dir/$name.key", '-out', "$dir/$name.crt", @args)
        == 0 or die "Cannot make temporary $name certificate\n";
}

certificate('ca', '-addext', 'basicConstraints=critical,CA:TRUE',
            '-addext', 'keyUsage=critical,keyCertSign,cRLSign');
my @leaf = ('-addext', 'basicConstraints=critical,CA:FALSE',
            '-addext', 'extendedKeyUsage=serverAuth');
certificate('trusted', @leaf, '-CA', "$dir/ca.crt", '-CAkey', "$dir/ca.key",
            '-addext', 'subjectAltName=IP:127.0.0.1,DNS:www.microsoft.com,DNS:www.verisign.com,DNS:www.thawte.com');
certificate('untrusted', @leaf, '-addext', 'subjectAltName=IP:127.0.0.3,DNS:www.rapidssl.com');

# 08ssl.t checks this exact path and changes its expectations if missing.
# Never overwrite an existing file or leave the link behind.
my $bundle = 'ca-bundle.crt';
symlink("$dir/ca.crt", $bundle) or die "create $bundle: $!";
END {
    unlink $bundle or warn "unlink $bundle: $!"
        if defined $bundle && -l $bundle && readlink($bundle) eq "$dir/ca.crt";
}

my $pid = open2(my $events, my $lifetime, $server,
                map { "$dir/$_" } qw(trusted.crt trusted.key untrusted.crt untrusted.key));
my $port = <$events> // die "loopback server failed to start\n";
chomp $port;
die "invalid listener\n" unless $port =~ /^\d+$/ && $port > 0 && $port <= 65535;
$ENV{http_proxy} = $ENV{https_proxy} = $ENV{all_proxy} = "http://127.0.0.1:$port";

# Prove both proxy routes using only numeric loopback URLs before starting
# the unmodified harness. Vary peer trust and host matching independently.
sub probe {
    my ($url, $peer, $host, $expected, $reason) = @_;
    my $c = WWW::Curl::Easy->new;
    my $body = '';
    for my $arg ([CURLOPT_URL, $url], [CURLOPT_TIMEOUT, 10],
                 [CURLOPT_WRITEDATA, \$body], [CURLOPT_CAINFO, $bundle],
                 [CURLOPT_SSL_VERIFYPEER, $peer], [CURLOPT_SSL_VERIFYHOST, $host]) {
        $c->setopt(@$arg) == CURLE_OK or die "setopt @$arg\n";
    }
    my $rc = $c->perform;
    my $err = $c->errbuf;
    print "Control $url peer=$peer host=$host code=$rc $err\n";
    die "unexpected result for $url\n" unless $rc == $expected;
    if ($rc == CURLE_OK) {
        die "wrong response or origin\n" unless $body eq "Daruma curl!\n"
            && $c->getinfo(CURLINFO_RESPONSE_CODE) == 200
            && $c->getinfo(CURLINFO_PRIMARY_IP) eq '127.0.0.1'
            && $c->getinfo(CURLINFO_PRIMARY_PORT) == $port;
    } else {
        die "unexpected TLS failure\n" unless $err =~ $reason && $body eq '';
    }
}

probe('http://127.0.0.1:1/', 1, 2, CURLE_OK);
probe('https://127.0.0.1:1/', 1, 2, CURLE_OK);
probe('https://127.0.0.2:1/', 1, 0, CURLE_OK);
probe('https://127.0.0.2:1/', 1, 2, CURLE_PEER_FAILED_VERIFICATION, qr/subject|host name/i);
probe('https://127.0.0.2:1/', 0, 2, CURLE_PEER_FAILED_VERIFICATION, qr/subject|host name/i);
probe('https://127.0.0.3:1/', 0, 2, CURLE_OK);
probe('https://127.0.0.3:1/', 1, 0, CURLE_PEER_FAILED_VERIFICATION, qr/self.signed/i);
probe('https://127.0.0.3:1/', 1, 2, CURLE_PEER_FAILED_VERIFICATION, qr/self.signed/i);

my $status = system { $ARGV[0] } @ARGV;
close $lifetime;
my @log = <$events>;
close $events;
waitpid($pid, 0) == $pid && $? == 0 or die "loopback server failed ($?)\n";
print "Local fixture: $_" for @log;
die "test command failed ($status)\n" if $status;

# Count the actual upstream traffic separately from the eight controls.
# A silent skip, connection failure or unexpected TLS rejection must fail.
my @http = grep { /^GET http:\/\/www\.google\.com\/$/ } @log;
my @tls = grep { /^TLS www\./ } @log;
my @expected = (('microsoft') x 2, ('verisign') x 4, ('thawte') x 2, ('rapidssl') x 4);
die "unexpected HTTP traffic\n" unless @http == 17;
die "unexpected TLS traffic\n" unless @tls == @expected;
for my $i (0 .. $#expected) {
    my $outcome = $i < 10 ? 'GET' : 'no-HTTP';
    die "unexpected TLS case $i\n" unless $tls[$i] eq "TLS www.$expected[$i].com:443 $outcome\n";
}
die "unexpected additional traffic\n" unless @log == 8 + @http + @tls;
print "Local fixture verified 17 HTTP requests and 12 TLS cases (10 GET, 2 peer rejections).\n";
