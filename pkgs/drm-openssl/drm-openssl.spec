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

%global ssl_dir %{_sysconfdir}/ssl

Name:           drm-openssl
Version:        3.5.10
Release:        3
Summary:        OpenSSL cryptographic and TLS libraries
License:        Apache-2.0
URL:            https://openssl-library.org/
Source0:        https://github.com/openssl/openssl/releases/download/openssl-%{version}/openssl-%{version}.tar.gz
# Source0 SHA256: 809c73022dfbda5dc7c6c6908cb838d59cbbace61c02f4e6b5cbf0b3c456ca03

Requires:       daruma-skeleton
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
A trusted CA certificate bundle is not included in this bootstrap package.

%prep
%setup -q -n openssl-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH OPENSSL_CONF OPENSSL_MODULES OPENSSL_ENGINES
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export PERL=/usr/bin/perl
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
test -x "$PERL"
"$PERL" -MIPC::Cmd -MDigest::SHA -MTest::More -e 1

"$PERL" Configure darwin64-arm64-cc \
    --prefix="%{_prefix}" \
    --openssldir="%{ssl_dir}" \
    --libdir=lib \
    shared no-zlib

%{__make} -j"$(/usr/sbin/sysctl -n hw.logicalcpu)"

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install_sw install_ssldirs install_man_docs DESTDIR="%{buildroot}"

# Perl is a build-host tool. Do not impose a new Perl runtime dependency
# for legacy certificate management helper scripts in the bootstrap RPM.
rm -f "%{buildroot}%{_bindir}/c_rehash"
rm -rf "%{buildroot}%{ssl_dir}/misc"
rm -f "%{buildroot}%{_mandir}/man1/c_rehash.1" \
      "%{buildroot}%{_mandir}/man1/CA.pl.1" \
      "%{buildroot}%{_mandir}/man1/tsget.1"

# The private key directory is package-specific; never grant group access.
chmod 0700 "%{buildroot}%{ssl_dir}/private"

/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README.md INSTALL.md NEWS.md CHANGES.md \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 LICENSE.txt "%{buildroot}%{_defaultlicensedir}/%{name}/"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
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
%{_libdir}/libcrypto*.dylib
%{_libdir}/libssl*.dylib
%{_libdir}/libcrypto.a
%{_libdir}/libssl.a
%{_libdir}/pkgconfig/libcrypto.pc
%{_libdir}/pkgconfig/libssl.pc
%{_libdir}/pkgconfig/openssl.pc
%{_libdir}/cmake/OpenSSL/
%{_libdir}/engines-3/
%{_libdir}/ossl-modules/
%{_includedir}/openssl/
%dir %{ssl_dir}
%dir %{ssl_dir}/certs
%attr(0700,root,wheel) %dir %{ssl_dir}/private
%config(noreplace) %{ssl_dir}/openssl.cnf
%config(noreplace) %{ssl_dir}/ct_log_list.cnf
%{ssl_dir}/openssl.cnf.dist
%{ssl_dir}/ct_log_list.cnf.dist
%{_mandir}/man1/*
%{_mandir}/man3/*
%{_mandir}/man5/*
%{_mandir}/man7/*
%doc %{_defaultdocdir}/packages/%{name}/
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE.txt
