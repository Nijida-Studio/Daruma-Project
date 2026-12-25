# SPEC file for drm-openssl
# Daruma — a Nijida Studio project
#
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
#
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
#
# -----------------------------------------------------------------------------
# ODTS Project Information:
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #15
#   https://github.com/Nijida-Studio/Daruma-Project/issues/15

# ODTS Task: #150 — split development files and provide native symbols for #149.
#   https://github.com/Nijida-Studio/Daruma-Project/issues/150
# ODTS Task: #194 — rebuild with native Perl and compression providers.
#   https://github.com/Nijida-Studio/Daruma-Project/issues/194
%global daruma_perl /opt/daruma.opt/perl/bin/perl
%global daruma_perl_bin /opt/daruma.opt/perl/bin
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}
%global ssl_dir %{_sysconfdir}/ssl

Name:           drm-openssl
Version:        3.5.10
Release:        5
Summary:        OpenSSL cryptographic and TLS libraries
License:        Apache-2.0
URL:            https://openssl-library.org/
Source0:        https://github.com/openssl/openssl/releases/download/openssl-%{version}/openssl-%{version}.tar.gz
# Source0 SHA256: 809c73022dfbda5dc7c6c6908cb838d59cbbace61c02f4e6b5cbf0b3c456ca03

Source99:       daruma-dsym-gnu.sh
Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-zlib
Requires:       drm-brotli
Requires:       drm-zstd
Requires:       drm-ca-certificates
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-brotli-devel
BuildRequires:  drm-zstd-devel
BuildRequires:  drm-perl
BuildRequires:  drm-perl-text-template
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}

Provides:       openssl = %{version}-%{release}
Provides:       libcrypto = %{version}-%{release}
Provides:       libssl = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%description
OpenSSL provides general-purpose cryptography and TLS support. This
package builds the OpenSSL 3.5 LTS CLI, libraries, providers, engines,
headers and development metadata for Apple Silicon macOS. Configuration
and the certificate directory live in Daruma's /usr/local/etc/ssl.
The separate Daruma CA certificate package supplies the default trust bundle.
Brotli, Zstandard and zlib are linked as native libraries. The separately
packaged Perl helpers are optional; the validated FIPS provider is separate.

%package devel
Summary:        Headers, linker interfaces and metadata for OpenSSL
Requires:       %{name} = %{version}-%{release}
Requires:       drm-zlib-devel
Requires:       drm-brotli-devel
Requires:       drm-zstd-devel

%description devel
Development files for OpenSSL applications.

%package perl-helpers
Summary:        Optional legacy OpenSSL certificate management scripts
Requires:       %{name} = %{version}-%{release}
Requires:       drm-perl

%description perl-helpers
Optional upstream c_rehash and CA.pl Perl scripts. The native openssl rehash
command does not require these scripts or Perl.

%package tsget
Summary:        Optional OpenSSL timestamp request transport helper
Requires:       %{name} = %{version}-%{release}
Requires:       drm-perl
Requires:       drm-perl-www-curl

%description tsget
Upstream tsget Perl script using the Daruma WWW::Curl binding to send timestamp
requests to a timestamp authority. Not required by OpenSSL itself.

%package debug
Summary:        Native symbols and matching OpenSSL sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and sources for the OpenSSL command, libraries and modules.

%prep
echo '809c73022dfbda5dc7c6c6908cb838d59cbbace61c02f4e6b5cbf0b3c456ca03  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n openssl-%{version}

%build
export PATH="%{daruma_perl_bin}:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH OPENSSL_CONF OPENSSL_MODULES OPENSSL_ENGINES
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MB_OPT PERL_MM_OPT
export PERL="%{daruma_perl}"
export HASHBANGPERL="$PERL"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
test -x "$PERL"
"$PERL" -MIPC::Cmd -MDigest::SHA -MTest::More -e 1
# The upstream fallback appends its bundled search path; require native Text::Template.
"$PERL" -Iutil/perl -MOpenSSL::fallback=external/perl/MODULES.txt -MOpenSSL::Template \
    -e 'print "$Text::Template::VERSION $INC{q(Text/Template.pm)}\n"; die "Non-Daruma Text::Template" unless $Text::Template::VERSION >= 1.61 && $INC{q(Text/Template.pm)} =~ m{^/opt/daruma\.opt/perl/vendor/};'

"$PERL" Configure darwin64-arm64-cc \
    --prefix="%{_prefix}" \
    --openssldir="%{ssl_dir}" \
    --libdir=lib \
    shared zlib --with-zlib-include=%{_includedir} --with-zlib-lib=%{_libdir} \
    enable-brotli --with-brotli-include=%{_includedir} --with-brotli-lib=%{_libdir} \
    enable-zstd --with-zstd-include=%{_includedir} --with-zstd-lib=%{_libdir} \
    no-md2 no-rc5 no-sctp no-ssl3 no-fips \
    -O2 -g -gdwarf-4 "-fdebug-prefix-map=$PWD=%{debug_path}/source" "-Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source"

"$PERL" configdata.pm --dump
%{__make} -j"$(/usr/sbin/sysctl -n hw.logicalcpu)"

%install
%{daruma_compilers}
export PATH="%{daruma_perl_bin}:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install_sw install_ssldirs install_man_docs DESTDIR="%{buildroot}"

# Keep upstream optional scripts and their manuals in separate subpackages.
# The main CLI, libraries and native rehash do not acquire a Perl dependency.

# The private key directory is package-specific; never grant group access.
chmod 0700 "%{buildroot}%{ssl_dir}/private"

/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README.md INSTALL.md NEWS.md CHANGES.md \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 LICENSE.txt "%{buildroot}%{_defaultlicensedir}/%{name}/"

/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export PATH="%{daruma_perl_bin}:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH OPENSSL_CONF OPENSSL_MODULES OPENSSL_ENGINES
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"

# Full upstream test suite, using locally built libraries.
HARNESS_JOBS=4 %{__make} test

# Exercise the staged binary and libraries without touching the host trust store.
export DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}"
export OPENSSL_CONF="%{buildroot}%{ssl_dir}/openssl.cnf"
export OPENSSL_MODULES="%{buildroot}%{_libdir}/ossl-modules"
export OPENSSL_ENGINES="%{buildroot}%{_libdir}/engines-3"
openssl="%{buildroot}%{_bindir}/openssl"
"$openssl" version | /usr/bin/grep -F 'OpenSSL %{version}'
printf 'abc' | "$openssl" dgst -sha256 | /usr/bin/grep -F 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
"$openssl" list -providers -provider default | /usr/bin/grep -F default
"$openssl" list -providers -provider legacy | /usr/bin/grep -F legacy
# Confirm optional scripts use Daruma Perl; no host CA or filesystem changes.
for script in "%{buildroot}%{_bindir}/c_rehash" \
    "%{buildroot}%{ssl_dir}/misc/CA.pl" \
    "%{buildroot}%{ssl_dir}/misc/tsget.pl"; do
    test "$(/usr/bin/head -n 1 "$script")" = "#!%{daruma_perl}"
    # tsget requires WWW::Curl only at runtime. Test that consumer separately
    # under #223; requiring it here would create an OpenSSL/curl build cycle.
    case "$script" in
        */tsget.pl) : ;;
        *) "%{daruma_perl}" -c "$script" ;;
    esac
done
test -L "%{buildroot}%{ssl_dir}/misc/tsget"
"$openssl" list -disabled
if "$openssl" list -disabled | /usr/bin/grep -E '^[[:space:]]*(BROTLI|ZSTD|ZLIB)[[:space:]]*$'; then
    echo "Required compression support disabled" >&2
    exit 1
fi
/usr/bin/otool -L "%{buildroot}%{_libdir}/libcrypto.3.dylib" | /usr/bin/grep -F '%{_libdir}/libbrotlidec'
/usr/bin/otool -L "%{buildroot}%{_libdir}/libcrypto.3.dylib" | /usr/bin/grep -F '%{_libdir}/libbrotlienc'
/usr/bin/otool -L "%{buildroot}%{_libdir}/libcrypto.3.dylib" | /usr/bin/grep -F '%{_libdir}/libzstd'
unset DYLD_LIBRARY_PATH OPENSSL_CONF OPENSSL_MODULES OPENSSL_ENGINES

for binary in "$openssl" \
      "%{buildroot}%{_libdir}/libcrypto.3.dylib" \
      "%{buildroot}%{_libdir}/libssl.3.dylib" \
      "%{buildroot}%{_libdir}/ossl-modules/"*.dylib \
      "%{buildroot}%{_libdir}/ossl-modules/"*.so \
      "%{buildroot}%{_libdir}/engines-3/"*.dylib \
      "%{buildroot}%{_libdir}/engines-3/"*.so; do
    test -f "$binary" || continue
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    linked_libraries="$(/usr/bin/otool -L "$binary" | /usr/bin/sed '1d')"
    printf '%%s\n' "$linked_libraries"
    if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/'; then
        echo "Unexpected dependency: $binary" >&2
        exit 1
    fi
done
/usr/bin/otool -L "$openssl" | /usr/bin/grep -F "%{_libdir}/libcrypto.3.dylib"
/usr/bin/otool -L "$openssl" | /usr/bin/grep -F "%{_libdir}/libssl.3.dylib"

%files
%defattr(-,root,wheel,-)
%{_bindir}/openssl
%{_libdir}/libcrypto.3.dylib
%{_libdir}/libssl.3.dylib
%{_libdir}/engines-3/
%{_libdir}/ossl-modules/
%dir %{ssl_dir}
%dir %{ssl_dir}/certs
%dir %{ssl_dir}/misc
%attr(0700,root,wheel) %dir %{ssl_dir}/private
%config(noreplace) %{ssl_dir}/openssl.cnf
%config(noreplace) %{ssl_dir}/ct_log_list.cnf
%{ssl_dir}/openssl.cnf.dist
%{ssl_dir}/ct_log_list.cnf.dist
%{_mandir}/man1/*
%exclude %{_mandir}/man1/c_rehash.1ossl*
%exclude %{_mandir}/man1/CA.pl.1ossl*
%exclude %{_mandir}/man1/tsget.1ossl*
%{_mandir}/man5/*
%{_mandir}/man7/*
%doc %{_defaultdocdir}/packages/%{name}/
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE.txt

%files devel
%defattr(-,root,wheel,-)
%{_libdir}/libssl.dylib
%{_libdir}/libcrypto.dylib
%{_libdir}/libcrypto.a
%{_libdir}/libssl.a
%{_libdir}/pkgconfig/libcrypto.pc
%{_libdir}/pkgconfig/libssl.pc
%{_libdir}/pkgconfig/openssl.pc
%{_libdir}/cmake/OpenSSL/
%{_includedir}/openssl/
%{_mandir}/man3/*

%files perl-helpers
%defattr(-,root,wheel,-)
%{_bindir}/c_rehash
%{ssl_dir}/misc/CA.pl
%{_mandir}/man1/c_rehash.1ossl*
%{_mandir}/man1/CA.pl.1ossl*

%files tsget
%defattr(-,root,wheel,-)
%{ssl_dir}/misc/tsget
%{ssl_dir}/misc/tsget.pl
%{_mandir}/man1/tsget.1ossl*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
