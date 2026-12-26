# SPEC file for drm-curl
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #224
# https://github.com/Nijida-Studio/Daruma-Project/issues/224

Name:           drm-curl
Version:        8.24.0
Release:        4
Summary:        Native curl CLI and libcurl for Daruma
License:        curl
URL:            https://curl.se/
Source0:        https://curl.se/download/curl-%{version}.tar.xz
# Source0 SHA256: fc2186817a3966cc99567da5d7284bcd5ed0538d654a634f666ebeeeebe4b174
Source99:       daruma-dsym-gnu.sh
Requires:       daruma-skeleton
Requires:       drm-openssl
Requires:       drm-ca-certificates
Requires:       drm-zlib
Requires:       drm-brotli
Requires:       drm-zstd
Requires:       drm-libidn2
Requires:       drm-libpsl
Requires:       drm-nghttp2
Requires:       drm-nghttp3
Requires:       drm-ngtcp2
Requires:       drm-libssh2
Requires:       drm-libgsasl >= 2.2.5-2
Requires:       drm-krb5 >= 1.22.5-1
Requires:       drm-c-ares
Requires:       drm-openldap
Requires:       drm-cyrus-sasl >= 2.1.28-2
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-perl
BuildRequires:  drm-pkgconf
BuildRequires:  drm-openssl-devel
BuildRequires:  drm-ca-certificates
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-brotli-devel
BuildRequires:  drm-zstd-devel
BuildRequires:  drm-libidn2-devel
BuildRequires:  drm-libpsl-devel
BuildRequires:  drm-nghttp2-devel
BuildRequires:  drm-nghttp3-devel
BuildRequires:  drm-ngtcp2-devel
BuildRequires:  drm-libssh2-devel
BuildRequires:  drm-libgsasl-devel >= 2.2.5-2
BuildRequires:  drm-krb5-devel >= 1.22.5-1
BuildRequires:  drm-cyrus-sasl-devel >= 2.1.28-2
BuildRequires:  drm-c-ares-devel
BuildRequires:  drm-openldap-devel
BuildRequires:  drm-xz
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       curl = %{version}-%{release}
Provides:       libcurl = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native curl tool, wcurl wrapper and shared libcurl with Daruma OpenSSL and
its CA bundle, zlib, Brotli, Zstandard, native asynchronous DNS, IDN, PSL,
HTTP/2, HTTP/3, SSH, SASL and LDAP support. GSSAPI uses native MIT Kerberos.
Separate test infrastructure is required for server-dependent integration cases.

%package devel
Summary:        Headers, static library and development metadata for libcurl
Requires:       %{name} = %{version}-%{release}
Requires:       drm-openssl-devel
Requires:       drm-zlib-devel
Requires:       drm-brotli-devel
Requires:       drm-zstd-devel
Requires:       drm-libidn2-devel
Requires:       drm-libpsl-devel
Requires:       drm-nghttp2-devel
Requires:       drm-nghttp3-devel
Requires:       drm-ngtcp2-devel
Requires:       drm-libssh2-devel
Requires:       drm-libgsasl-devel >= 2.2.5-2
Requires:       drm-krb5-devel >= 1.22.5-1
Requires:       drm-cyrus-sasl-devel >= 2.1.28-2
Requires:       drm-c-ares-devel
Requires:       drm-openldap-devel
%description devel
Development interfaces for software using the Daruma libcurl library.

%package debug
Summary:        Native symbols and source files for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and source files from the same native build.

%prep
echo 'fc2186817a3966cc99567da5d7284bcd5ed0538d654a634f666ebeeeebe4b174  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n curl-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH SSL_CERT_FILE SSL_CERT_DIR CURL_CA_BUNDLE
%{daruma_compilers}
export PERL=/opt/daruma.opt/perl/bin/perl
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG="%{_bindir}/pkg-config" PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -Wa,-fdebug-prefix-map=$(pwd -P)=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$(pwd -P)=%{debug_path}/source -arch arm64"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir}"
test "$(/usr/bin/uname -m)" = arm64
# Native Daruma providers are explicitly selected, including MIT Kerberos.
# No Homebrew libraries or experimental HTTP/3 proxy backend.
export KRB5CONFIG="%{_bindir}/krb5-config"
test "$($PKG_CONFIG --modversion mit-krb5-gssapi)" = "$("$KRB5CONFIG" --version | sed 's/Kerberos 5 release //')"
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --mandir="%{_mandir}" \
    --enable-shared --enable-static --disable-threaded-resolver --enable-ares="%{_prefix}" \
    --with-openssl="%{_prefix}" --with-zlib="%{_prefix}" \
    --with-brotli="%{_prefix}" --with-zstd="%{_prefix}" \
    --with-ca-bundle="%{_sysconfdir}/ssl/cert.pem" --with-ca-path="%{_sysconfdir}/ssl/certs" \
    --disable-ca-native --without-ca-fallback \
    --with-libpsl="%{_prefix}" --with-libidn2="%{_prefix}" --with-nghttp2="%{_prefix}" \
    --with-ngtcp2="%{_prefix}" --with-nghttp3="%{_prefix}" \
    --with-libssh2="%{_prefix}" --without-libssh --with-libgsasl="%{_prefix}" --with-gssapi="%{_prefix}" --disable-gssapi-apple \
    --enable-ldap --enable-ldaps --with-ldap="%{_prefix}" \
    --with-test-sshd="%{_builddir}/daruma-isolated-sshd-not-available" \
    --with-zsh-functions-dir="%{_datadir}/zsh/site-functions" \
    --with-fish-functions-dir="%{_datadir}/fish/vendor_completions.d"
%{__make} -j2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
%{daruma_compilers}
%{__make} install DESTDIR="%{buildroot}"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README RELEASE-NOTES CHANGES.md "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH SSL_CERT_FILE SSL_CERT_DIR CURL_CA_BUNDLE
%{daruma_compilers}
# Run the original local fixtures and preserve feature-based skips. The
# separate SSH daemon and other external test services require isolation.
%{__make} test TFLAGS="-j2 ${DARUMA_CURL_TEST_SELECTION:-}"
binary="%{buildroot}%{_bindir}/curl"
lib="%{buildroot}%{_libdir}/libcurl.4.dylib"
for f in "$binary" "$lib"; do
 test "$(/usr/bin/lipo -archs "$f")" = arm64
 /usr/bin/otool -L "$f"
 if /usr/bin/otool -L "$f" | /usr/bin/tail -n +2 | grep -Eq '/opt/homebrew/|/rpm/build/BUILD/'; then exit 1; fi
done
export DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}"
"$binary" --version
for feature in OpenSSL zlib brotli zstd c-ares libidn2 libpsl libssh2 nghttp2 nghttp3 ngtcp2 libgsasl OpenLDAP; do "$binary" --version | grep -Fi "$feature"; done
for protocol in https ldap ldaps scp sftp; do "$binary" --version | grep -E "Protocols:.*[[:space:]]$protocol([[:space:]]|$)"; done
for feature in HTTP2 HTTP3 AsynchDNS GSS-API IDN PSL; do "$binary" --version | grep -F "$feature"; done
/usr/bin/otool -L "$lib" | grep -F "%{_libdir}/libldap.2.dylib"
/usr/bin/otool -L "$lib" | grep -F "%{_libdir}/liblber.2.dylib"
/usr/bin/otool -L "$lib" | grep -F "%{_libdir}/libgssapi_krb5.2.2.dylib"
if /usr/bin/otool -L "$lib" | grep -Eq "/System/Library/Frameworks/(GSS|Kerberos)\.framework"; then exit 1; fi
printf 'Daruma curl local transfer\n' > curl-check.txt
"$binary" --fail --silent --show-error "file://$PWD/curl-check.txt" > curl-check.out
cmp curl-check.txt curl-check.out
unset DYLD_LIBRARY_PATH

%files
%defattr(-,root,wheel,-)
%{_bindir}/curl
%{_bindir}/wcurl
%{_libdir}/libcurl.[0-9]*.dylib
%{_mandir}/man1/curl.1*
%{_mandir}/man1/wcurl.1*
%{_datadir}/zsh/site-functions/_curl
%{_datadir}/fish/vendor_completions.d/curl.fish
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/RELEASE-NOTES
%doc %{_defaultdocdir}/packages/%{name}/CHANGES.md
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files devel
%defattr(-,root,wheel,-)
%{_bindir}/curl-config
%{_libdir}/libcurl.dylib
%{_libdir}/libcurl.a
%{_includedir}/curl/
%{_libdir}/pkgconfig/libcurl.pc
%{_mandir}/man1/curl-config.1*
%{_datadir}/aclocal/libcurl.m4
%{_mandir}/man3/CURL*.3*
%{_mandir}/man3/curl*.3*
%{_mandir}/man3/libcurl*.3*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
