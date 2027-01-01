# SPEC file for ruby-net-ftp
# Daruma — a Nijida Studio project
# Copyright (c) 2027 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
#
# -----------------------------------------------------------------------------
# ODTS Project Information:
# ODTS Package Epic: #454
#   https://github.com/Nijida-Studio/Daruma-Project/issues/454
# ODTS Item: #455
#   https://github.com/Nijida-Studio/Daruma-Project/issues/455
# ODTS Native build Work: #457
#   https://github.com/Nijida-Studio/Daruma-Project/issues/457
%global ruby /opt/daruma.opt/ruby/bin/ruby
%global ruby_gem /opt/daruma.opt/ruby/bin/gem
%global gemdir /opt/daruma.opt/ruby/lib/ruby/gems/4.1.0
Name:           ruby-net-ftp
Version:        0.3.9
Release:        1
%global gemroot %{gemdir}/gems/net-ftp-%{version}
Summary:        Ruby File Transfer Protocol (FTP and FTPS) client library
License:        Ruby OR BSD-2-Clause
URL:            https://github.com/ruby/net-ftp
# Official v0.3.9 tag commit 4d48bec568251d0a94190b7508106fb8ca4b7c1c, GitHub signature valid.
Source0:        https://github.com/ruby/net-ftp/archive/refs/tags/v%{version}.tar.gz#/net-ftp-%{version}.tar.gz
# SHA256: 41c75c626be162060554e0aff8cb302dd36f69a241c83fa03c177157b719b96c
Source1:        https://rubygems.org/gems/net-ftp-%{version}.gem
# SHA256 (published RubyGems API): 307817ccf7f428f79d083f7e36dbb46a9d1d375e0d23027824de1866f0b13b65
BuildArch:      noarch
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  ruby >= 4.1.0
BuildRequires:  ruby < 4.2
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
# The actual native Ruby RPM supplies net-protocol, time, OpenSSL, Rake,
# Test::Unit and ostruct. Their versions and activation are verified during
# the build. Do not invent independent rubygem(...) RPM providers for them.
Requires:       daruma-skeleton
Requires:       ruby >= 4.1.0
Requires:       ruby < 4.2
Provides:       rubygem(net-ftp) = %{version}

%description
Net::FTP is a pure Ruby client library for the File Transfer Protocol and
FTP over TLS. Its upstream gem declares net-protocol and time dependencies;
both are actual default gems provided by Daruma Ruby 4.1. The native Ruby
OpenSSL implementation provides optional FTPS support. The noarch main RPM
contains the library, installed gem specification, short README and license.
English is the source language; no separate translations are supplied.

%prep
printf '%%s  %%s\n' 41c75c626be162060554e0aff8cb302dd36f69a241c83fa03c177157b719b96c '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 307817ccf7f428f79d083f7e36dbb46a9d1d375e0d23027824de1866f0b13b65 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
%setup -q -n net-ftp-%{version}
%{ruby} -rfileutils -rrubygems/package -rtmpdir -e '
  g=Gem::Package.new(ARGV[0]);s=g.spec
  abort unless s.name=="net-ftp" && s.version.to_s==ARGV[1] && s.platform=="ruby" && s.executables.empty?
  abort unless s.runtime_dependencies.map(&:name).sort==%%w[net-protocol time] && s.files.size==12
  Dir.mktmpdir("net-ftp-verify", Dir.pwd) do |d|
    g.extract_files(d)
    abort unless s.files.all?{|f|File.file?(f)&&File.binread(f)==File.binread(File.join(d,f))}
  end
  puts "All 12 published gem files byte-identical to source tag"
' '%{SOURCE1}' '%{version}'

%build
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE
%{ruby} -Ilib -rnet/ftp -e 'abort unless Net::FTP::VERSION=="%{version}"; puts Net::FTP::VERSION'

%install
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/daruma-home" TMPDIR="$PWD/daruma-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{ruby} -rrubygems -e 'abort unless Gem.default_dir==ARGV[0]; %%w[net-protocol time].each{|g|s=Gem::Specification.find_by_name(g);abort unless s.default_gem?;puts s.full_name}' '%{gemdir}'
install -d '%{buildroot}%{gemdir}' '%{buildroot}%{_defaultlicensedir}/%{name}' '%{buildroot}%{_defaultdocdir}/packages/%{name}'
# Local-only installation uses already-installed native Ruby default gems;
# dependency checks are enabled, nothing installed into the native gem repo.
# Explicit --install-dir makes RubyGems ignore installed default providers;
# verify the private GEM_HOME instead and keep normal dependency resolution.
GEM_HOME='%{buildroot}%{gemdir}' GEM_PATH='%{buildroot}%{gemdir}:%{gemdir}' %{ruby} -rrubygems -e 'abort unless Gem.dir==ARGV[0]' '%{buildroot}%{gemdir}'
GEM_HOME='%{buildroot}%{gemdir}' GEM_PATH='%{buildroot}%{gemdir}:%{gemdir}' %{ruby} %{ruby_gem} install --local --no-document --no-user-install '%{SOURCE1}'
root='%{buildroot}%{gemroot}'
test -f '%{buildroot}%{gemdir}/specifications/net-ftp-%{version}.gemspec'
cache='%{buildroot}%{gemdir}/cache/net-ftp-%{version}.gem'
test -f "$cache"
/bin/rm -- "$cache"
test ! -e "$cache"
for f in BSDL COPYING LICENSE.txt; do install -m0644 "$root/$f" '%{buildroot}%{_defaultlicensedir}/%{name}/'; done
install -m0644 "$root/README.md" '%{buildroot}%{_defaultdocdir}/packages/%{name}/README.md'
# All listed development and CI files are retained in the authenticated SRPM;
# they are not runtime files. Keep only the actual Ruby library and gemspec.
/bin/rm -- "$root/.gitignore" "$root/BSDL" "$root/COPYING" "$root/LICENSE.txt" "$root/Gemfile" "$root/README.md" "$root/Rakefile" "$root/net-ftp.gemspec"
/bin/rm -r -- "$root/.github"
test "$(find "$root" -type f | wc -l | tr -d '[:space:]')" = 1

%check
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
export HOME="$PWD/daruma-home" TMPDIR="$PWD/daruma-tmp" LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# Original tests require ostruct; Ruby 4 makes it bundled rather than default.
# Retain the original Gemfile and assertions, declare only that installed
# prerequisite in a separate test manifest, and resolve locally.
{ cat Gemfile; printf '\ngem "ostruct"\n'; } > Gemfile.daruma-tests
export BUNDLE_GEMFILE="$PWD/Gemfile.daruma-tests"
/opt/daruma.opt/ruby/bin/bundle lock --local
/opt/daruma.opt/ruby/bin/bundle exec %{ruby} -Ilib -rnet/ftp -rostruct -e 'abort unless Net::FTP::VERSION=="%{version}" && $LOADED_FEATURES.any?{|f|f==File.expand_path("lib/net/ftp.rb")}; %%w[net-protocol time test-unit rake bundler ostruct].each{|g|puts Gem.loaded_specs.fetch(g).full_name}'
# Original upstream CI rake test target with the same test files and assertions.
/opt/daruma.opt/ruby/bin/bundle exec rake test
unset BUNDLE_GEMFILE
# Actual staged runtime and ordinary FTP connection to a dedicated local test
# server. No external target; no live service changes.
(
  cd "$TMPDIR"
  export GEM_HOME='%{buildroot}%{gemdir}' GEM_PATH='%{buildroot}%{gemdir}:%{gemdir}'
  %{ruby} -rrubygems -rnet/ftp -rtimeout -e '
    s=Gem.loaded_specs.fetch("net-ftp"); abort unless s.version.to_s=="%{version}" && s.full_gem_path.start_with?(ARGV[0]); abort unless s.runtime_dependencies.map(&:name).sort==%%w[net-protocol time]
    %%w[net-protocol time openssl].each{|g|puts Gem.loaded_specs.fetch(g).full_name}
    server=TCPServer.new("127.0.0.1",0); commands=[]
    Timeout.timeout(10) do
      th=Thread.new do
        sock=server.accept
        begin
          sock.write("220 local FTP fixture\r\n")
          commands<<sock.gets; sock.write("200 OK\r\n")
          commands<<sock.gets; sock.write("221 Bye\r\n")
        ensure
          sock.close
        end
      end
      ftp=Net::FTP.new; begin; ftp.connect("127.0.0.1",server.addr[1]);ftp.noop;ftp.quit;ensure;ftp.close;end
      th.value; abort commands.inspect unless commands==["NOOP\r\n","QUIT\r\n"]
    end
    server.close; puts "staged Net::FTP activation and local FTP NOOP/QUIT PASS"
  ' '%{buildroot}%{gemroot}'
)

%files
%defattr(-,root,wheel,-)
%dir %{gemroot}
%dir %{gemroot}/lib
%dir %{gemroot}/lib/net
%{gemroot}/lib/net/ftp.rb
%{gemdir}/specifications/net-ftp-%{version}.gemspec
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/BSDL
%license %{_defaultlicensedir}/%{name}/COPYING
%license %{_defaultlicensedir}/%{name}/LICENSE.txt
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
