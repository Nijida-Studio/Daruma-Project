# SPEC file for drm-curl
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #221
# https://github.com/Nijida-Studio/Daruma-Project/issues/221

Name:           drm-curl
Version:        8.24.0
Release:        2
Summary:        Native curl CLI and libcurl for Daruma (bootstrap)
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
BuildRequires:  drm-xz
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       curl = %{version}-%{release}
Provides:       libcurl = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native curl tool, wcurl wrapper and shared libcurl with Daruma OpenSSL and
its CA bundle, zlib, Brotli and Zstandard. This initial bootstrap intentionally
omits unavailable protocol providers; final native feature coverage is separate.

%package devel
Summary:        Headers, static library and development metadata for libcurl
Requires:       %{name} = %{version}-%{release}
Requires:       drm-openssl-devel
Requires:       drm-zlib-devel
Requires:       drm-brotli-devel
Requires:       drm-zstd-devel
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
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir}"
test "$(/usr/bin/uname -m)" = arm64
# Bootstrap requires only the already accepted Daruma providers. No SDK
# replacement libraries or Homebrew protocol backends are selected.
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --mandir="%{_mandir}" \
    --enable-shared --enable-static --enable-threaded-resolver \
    --with-openssl="%{_prefix}" --with-zlib="%{_prefix}" \
    --with-brotli="%{_prefix}" --with-zstd="%{_prefix}" \
    --with-ca-bundle="%{_sysconfdir}/ssl/cert.pem" --with-ca-path="%{_sysconfdir}/ssl/certs" \
    --disable-ca-native --without-ca-fallback \
    --without-libpsl --without-libidn2 --without-nghttp2 --without-ngtcp2 --without-nghttp3 \
    --without-libssh2 --without-libssh --without-libgsasl --without-gssapi \
    --disable-ares --disable-ldap --disable-ldaps \
    --with-zsh-functions-dir="%{_datadir}/zsh/site-functions" \
    --with-fish-functions-dir="%{_datadir}/fish/vendor_completions.d"
%{__make} -j4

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
# Run the original test suite, including its feature-based skips.
%{__make} test TFLAGS=-j4
binary="%{buildroot}%{_bindir}/curl"
lib="%{buildroot}%{_libdir}/libcurl.4.dylib"
for f in "$binary" "$lib"; do
 test "$(/usr/bin/lipo -archs "$f")" = arm64
 /usr/bin/otool -L "$f"
 if /usr/bin/otool -L "$f" | /usr/bin/tail -n +2 | grep -Eq '/opt/homebrew/|/rpm/build/BUILD/'; then exit 1; fi
done
export DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}"
"$binary" --version
for feature in OpenSSL zlib brotli zstd; do "$binary" --version | grep -Fi "$feature"; done
"$binary" --version | grep -F 'https'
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
