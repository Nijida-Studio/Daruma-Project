# SPEC file for drm-icu
# Daruma - a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #348 (release 1); #396 (Clang libc++ ABI)
Name:           drm-icu
Version:        79.1
Release:        2
Summary:        Native International Components for Unicode (ICU4C)
License:        Unicode-3.0
URL:            https://unicode-org.github.io/icu/
Source0:        https://github.com/unicode-org/icu/releases/download/release-%{version}/icu4c-%{version}-sources.tgz
Source1:        https://github.com/unicode-org/icu/releases/download/release-%{version}/SHASUM512.txt#/icu4c-%{version}-SHASUM512.txt
Requires:       daruma-skeleton
# Native ICU C++ libraries use the macOS libc++ runtime supplied by Darwin.
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-llvm21 >= 21.1.8
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       icu = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native C and C++ libraries for Unicode text processing, internationalization,
locale-sensitive formatting, conversion, normalization, collation, and Unicode data.

%package devel
Summary:        ICU4C headers and development libraries
Requires:       %{name} = %{version}-%{release}
%description devel
Headers, static libraries, development links, pkg-config and ICU build metadata.

%package tools
Summary:        ICU4C command-line data and conversion tools
Requires:       %{name} = %{version}-%{release}
%description tools
Native ICU utilities for Unicode data, conversion, and resource preparation.

%package debug
Summary:        ICU4C native debug symbols and matching sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching Mach-O debug symbols and C/C++ sources.

%prep
printf '%%s  %%s\n' 06fa63ecb521048f8082f12ad988f6b678d90cbd88aafce24cbc94902b191d99 '%{SOURCE0}' | %{_bindir}/sha256sum -c -
printf '%%s  %%s\n' 8c7a56f1d0a77c2c18bd877d4f32acb33bcffdde9154b63156a80e9841eab565 '%{SOURCE1}' | %{_bindir}/sha256sum -c -
printf '%%s  %%s\n' 9098adf9ba7fbe11d92963415cc80bf09de39ce1372414dbc2561e5f8ef57479a9fe4b6f7abc61911e4659e5953be987c459297d29e61b064d1931a16195a973 '%{SOURCE0}' | /usr/bin/shasum -a 512 -c -
%setup -q -n icu

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export CC="/opt/daruma.opt/llvm21/bin/clang" CXX="/opt/daruma.opt/llvm21/bin/clang++"
export MACOSX_DEPLOYMENT_TARGET=13.5
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64 -mmacosx-version-min=13.5"
export CXXFLAGS="$CFLAGS -stdlib=libc++"
# ICU is self-contained; do not shadow its source headers with installed headers.
export CPPFLAGS=""
export LDFLAGS="-arch arm64 -mmacosx-version-min=13.5"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
cd source
./configure --prefix="%{_prefix}" --bindir="%{_bindir}" --sbindir="%{_sbindir}" \
  --libdir="%{_libdir}" --includedir="%{_includedir}" --datadir="%{_datadir}" \
  --mandir="%{_mandir}" --with-library-bits=64 --enable-rpath --enable-static \
  --with-data-packaging=library
%{__make} -j2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export CC="/opt/daruma.opt/llvm21/bin/clang" CXX="/opt/daruma.opt/llvm21/bin/clang++"
export MACOSX_DEPLOYMENT_TARGET=13.5
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -C source -j1 install DESTDIR="%{buildroot}"
install -d "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{debug_path}/symbols" "%{buildroot}%{debug_path}/source"
install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"
# Data library is generated binary data rather than source-level executable code.
find "%{buildroot}%{_bindir}" "%{buildroot}%{_sbindir}" "%{buildroot}%{_libdir}" -type f > daruma-installed-files
while IFS= read -r p; do
    case "$p" in */libicudata.*.dylib) continue;; esac
    case "$(/usr/bin/file -b "$p")" in Mach-O*) ;; *) continue;; esac
    b="%{buildroot}%{debug_path}/symbols/${p##*/}.dSYM"
    /usr/bin/dsymutil "$p" -o "$b"
    test "$(/usr/bin/dwarfdump --uuid "$p" | awk '{print $2}')" = "$(/usr/bin/dwarfdump --uuid "$b" | awk '{print $2}')"
    /usr/bin/dwarfdump --debug-info "$b" | grep -q DW_TAG_compile_unit
done < daruma-installed-files
find source -type f \( -name '*.c' -o -name '*.cpp' -o -name '*.h' -o -name '*.hpp' -o -name '*.inc' -o -name '*.S' \) > daruma-source-files
%{_bindir}/bsdtar -cf daruma-sources.tar -T daruma-source-files
%{_bindir}/bsdtar -xf daruma-sources.tar -C "%{buildroot}%{debug_path}/source"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH PKG_CONFIG_PATH
export CC="/opt/daruma.opt/llvm21/bin/clang" CXX="/opt/daruma.opt/llvm21/bin/clang++"
export MACOSX_DEPLOYMENT_TARGET=13.5
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -C source -j1 check > daruma-icu-check.log 2>&1 || { cat daruma-icu-check.log; exit 1; }
cat daruma-icu-check.log
while IFS= read -r p; do
    case "$(/usr/bin/file -b "$p")" in Mach-O*) ;; *) continue;; esac
    test "$(/usr/bin/lipo -archs "$p")" = arm64
    /usr/bin/otool -L "$p"
    if /usr/bin/otool -L "$p" | sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/|/usr/lib/libicucore|libstdc\+\+'; then exit 1; fi
done < daruma-installed-files
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig"
test "$(pkgconf --modversion icu-i18n)" = '%{version}'
cat > daruma-unicode-check.cpp <<'CPP'
#include <unicode/ucol.h>
#include <unicode/ustring.h>
#include <unicode/unistr.h>
#include <string_view>
#include <cassert>
int main() {
  UErrorCode status = U_ZERO_ERROR;
  UCollator *c = ucol_open("ja", &status);
  assert(U_SUCCESS(status) && c);
  const char *a="あ", *b="い";
  auto r=ucol_strcollUTF8(c,a,-1,b,-1,&status);
  assert(U_SUCCESS(status) && r==UCOL_LESS);
  ucol_close(c);
  icu::UnicodeString u;
  u = std::u16string_view(u"あ");
  u.append(std::u16string_view(u"い"));
  assert(u.length()==2 && u.charAt(0)==u'あ' && u.charAt(1)==u'い');
  return 0;
}
CPP
$CXX -std=c++17 -stdlib=libc++ -mmacosx-version-min=13.5 -I"%{buildroot}%{_includedir}" daruma-unicode-check.cpp -L"%{buildroot}%{_libdir}" -licui18n -licuuc -licudata -o daruma-unicode-check
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-unicode-check

%files
%defattr(-,root,wheel,-)
%{_libdir}/libicu*.[0-9]*.dylib
%license %{_defaultlicensedir}/%{name}/LICENSE

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/unicode/
%{_libdir}/libicu*.dylib
%exclude %{_libdir}/libicu*.[0-9]*.dylib
%{_libdir}/libicu*.a
%{_libdir}/icu/
%{_libdir}/pkgconfig/icu*.pc
%{_datadir}/icu/
%{_bindir}/icu-config
%{_mandir}/man1/icu-config.1*

%files tools
%defattr(-,root,wheel,-)
%{_bindir}/*
%exclude %{_bindir}/icu-config
%{_sbindir}/*
%{_mandir}/man1/*
%exclude %{_mandir}/man1/icu-config.1*
%{_mandir}/man8/*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
