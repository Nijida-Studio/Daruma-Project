# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #296
Name:           drm-gnutls
Version:        3.8.14
Release:        1
Summary:        Native GNU TLS library and development utilities
License:        LGPL-2.1-or-later AND GPL-3.0-or-later AND GFDL-1.3-or-later
URL:            https://www.gnutls.org/
Source0:        https://www.gnupg.org/ftp/gcrypt/gnutls/v3.8/gnutls-%{version}.tar.xz
Source1:        https://www.gnupg.org/ftp/gcrypt/gnutls/v3.8/gnutls-%{version}.tar.xz.sig
Source2:        gnutls-release-keyring.asc
Source99:       daruma-dsym.sh
# Release signature verified with primary E987AB7F7E89667776D05B3BB0E9DD20B29F1432.
Requires:       daruma-skeleton
Requires:       drm-nettle
Requires:       drm-gmp
Requires:       drm-libtasn1
Requires:       drm-p11-kit
Requires:       drm-libunistring
Requires:       drm-libidn2
Requires:       drm-zlib
Requires:       drm-brotli
Requires:       drm-zstd
Requires:       drm-unbound
Requires:       drm-ca-certificates
Requires:       drm-libiconv
Requires:       drm-gettext
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-llvm21 >= 21.1.8
BuildRequires:  drm-nettle-devel
BuildRequires:  drm-gmp-devel
BuildRequires:  drm-libtasn1-devel
BuildRequires:  drm-libtasn1-tools
BuildRequires:  drm-p11-kit-devel
BuildRequires:  drm-libunistring-devel
BuildRequires:  drm-libidn2-devel
BuildRequires:  drm-unbound-devel
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-brotli-devel
BuildRequires:  drm-zstd-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-libev-devel
BuildRequires:  drm-openssl-devel
BuildRequires:  drm-libtool
BuildRequires:  drm-bison
BuildRequires:  drm-bash
BuildRequires:  %{__make}
Provides:       gnutls = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native GNU TLS shared libraries for Apple Silicon Daruma, including C++,
DANE and PKCS#11 integration using independently packaged Daruma dependencies.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-nettle-devel
Requires:       drm-gmp-devel
Requires:       drm-libtasn1-devel
Requires:       drm-p11-kit-devel
Requires:       drm-unbound-devel
%description devel
Headers, library links, static archives, pkg-config files and API documentation.

%package tools
Summary:        GNU TLS command-line tools
Requires:       %{name} = %{version}-%{release}
%description tools
Upstream GNU TLS command-line programs and their manual pages.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and source files from the same package build.

%prep
printf '%%s  %%s\n' 7e2d258071f5db9620aa7ff34259331d004f7beafa3eb18560cfaf60acfbf02a '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' e4222359b690313eb9b5a1ad325c0c501a99d5036acaa956f639c9c93f092260 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' a47ae67e65375cedf0e0af830db4f29b29365283c1c3661a47d3d67601b9eada '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n gnutls-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# Native Daruma Clang is needed for Apple SDK XPC headers.
export CC=/opt/daruma.opt/llvm21/bin/clang CXX=/opt/daruma.opt/llvm21/bin/clang++
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export CPPFLAGS="-I%{_includedir}"
export CFLAGS="-std=gnu17 -O2 -g -gdwarf-4 -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CXXFLAGS="-O2 -g -gdwarf-4 -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LDFLAGS="-arch arm64 -L%{_libdir}"
# Use shipped documentation rather than regenerating it before native Python exists.
# TPM hardware integrations are irrelevant to the native Apple Silicon baseline.
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" --mandir="%{_mandir}" --infodir="%{_infodir}" --sysconfdir="%{_sysconfdir}" --enable-shared --enable-static --with-libiconv-prefix="%{_prefix}" --with-libintl-prefix="%{_prefix}" --with-zlib=link --with-brotli=link --with-zstd=link --with-default-trust-store-file="%{_sysconfdir}/ssl/cert.pem" --with-unbound-root-key-file="%{_datadir}/dns/root.key" --without-tpm --without-tpm2 --disable-doc --enable-manpages
%{__make} -j4

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libgnutls.la" "%{buildroot}%{_libdir}/libgnutlsxx.la" "%{buildroot}%{_libdir}/libgnutls-dane.la" "%{buildroot}%{_infodir}/dir" "%{buildroot}%{_mandir}/man1/tpmtool.1"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}/html" "%{buildroot}%{_defaultdocdir}/packages/%{name}/api" "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{_infodir}"
/usr/bin/install -m 0644 README.md NEWS AUTHORS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING COPYING.LESSERv2 "%{buildroot}%{_defaultlicensedir}/%{name}/"
/usr/bin/install -m 0644 doc/gnutls.info* doc/gnutls-*.png doc/pkcs11-vision.png "%{buildroot}%{_infodir}/"
/usr/bin/install -m 0644 doc/gnutls.html doc/gnutls-*.png doc/pkcs11-vision.png doc/texinfo.css "%{buildroot}%{_defaultdocdir}/packages/%{name}/html/"
/bin/cp -R doc/reference/html/. "%{buildroot}%{_defaultdocdir}/packages/%{name}/api/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
# Native Daruma Clang is needed for Apple SDK XPC headers.
export CC=/opt/daruma.opt/llvm21/bin/clang CXX=/opt/daruma.opt/llvm21/bin/clang++
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
%{__make} -j1 check
for artifact in "%{buildroot}%{_libdir}/libgnutls.dylib" "%{buildroot}%{_libdir}/libgnutlsxx.dylib" "%{buildroot}%{_libdir}/libgnutls-dane.dylib" "%{buildroot}%{_libdir}/libgnutls.a" "%{buildroot}%{_libdir}/libgnutlsxx.a" "%{buildroot}%{_libdir}/libgnutls-dane.a"; do
  test "$(/usr/bin/lipo -archs "$artifact")" = arm64
done
for f in "%{buildroot}%{_libdir}"/libgnutls*.dylib "%{buildroot}%{_bindir}"/*; do
  case "$(/usr/bin/file -Lb "$f")" in
    Mach-O*)
      test "$(/usr/bin/lipo -archs "$f")" = arm64
      if /usr/bin/otool -L "$f" | sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
      ;;
  esac
done

%files
%defattr(-,root,wheel,-)
%{_libdir}/libgnutls.*.dylib
%{_libdir}/libgnutlsxx.*.dylib
%{_libdir}/libgnutls-dane.*.dylib
%{_datadir}/locale/*/LC_MESSAGES/gnutls.mo
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%doc %{_defaultdocdir}/packages/%{name}/html
%{_infodir}/gnutls.info*
%{_infodir}/gnutls-*.png
%{_infodir}/pkcs11-vision.png
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
%license %{_defaultlicensedir}/%{name}/COPYING.LESSERv2

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/gnutls/
%{_libdir}/libgnutls.dylib
%{_libdir}/libgnutlsxx.dylib
%{_libdir}/libgnutls-dane.dylib
%{_libdir}/libgnutls.a
%{_libdir}/libgnutlsxx.a
%{_libdir}/libgnutls-dane.a
%{_libdir}/pkgconfig/gnutls*.pc
%{_mandir}/man3/gnutls*.3*
%{_mandir}/man3/dane*.3*
%doc %{_defaultdocdir}/packages/%{name}/api

%files tools
%defattr(-,root,wheel,-)
%{_bindir}/gnutls-cli
%{_bindir}/gnutls-cli-debug
%{_bindir}/gnutls-serv
%{_bindir}/certtool
%{_bindir}/psktool
%{_bindir}/srptool
%{_bindir}/ocsptool
%{_bindir}/danetool
%{_bindir}/p11tool
%{_mandir}/man1/gnutls*.1*
%{_mandir}/man1/certtool.1*
%{_mandir}/man1/psktool.1*
%{_mandir}/man1/srptool.1*
%{_mandir}/man1/ocsptool.1*
%{_mandir}/man1/danetool.1*
%{_mandir}/man1/p11tool.1*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
