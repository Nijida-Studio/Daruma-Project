# SPEC file for drm-libjpeg-turbo
# Daruma - a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #350
Name:           drm-libjpeg-turbo
Version:        3.2.2
Release:        1
Summary:        Native SIMD-accelerated JPEG and TurboJPEG codec libraries
License:        IJG AND BSD-3-Clause AND BSD-2-Clause AND Zlib AND libpng-2.0
URL:            https://libjpeg-turbo.org/
Source0:        https://github.com/libjpeg-turbo/libjpeg-turbo/releases/download/%{version}/libjpeg-turbo-%{version}.tar.gz
Source1:        https://github.com/libjpeg-turbo/libjpeg-turbo/releases/download/%{version}/libjpeg-turbo-%{version}.tar.gz.sig
Source2:        https://raw.githubusercontent.com/libjpeg-turbo/repo/main/LJT-GPG-KEY#/libjpeg-turbo-LJT-GPG-KEY
# Source and signature checked against published GitHub release SHA256 values;
# detached GPG signature verified against official project fingerprint
# 0338C8D8D9FDA62CF9C421BD7EC2DBB6F4DBF434 (isolated keyring).
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-cmake
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Requires:       daruma-skeleton
Requires:       drm-zlib
Provides:       libjpeg-turbo = %{version}-%{release}
Provides:       libjpeg = %{version}-%{release}
Provides:       libturbojpeg = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native JPEG and TurboJPEG libraries for Darwin ARM64 with NEON SIMD,
upstream default libjpeg v6b ABI, and shared and static libraries.
Uses native Daruma zlib and the upstream-tested bundled libspng implementation.

%package devel
Summary:        JPEG and TurboJPEG development headers and libraries
Requires:       %{name} = %{version}-%{release}
Requires:       drm-zlib-devel
Provides:       libjpeg-devel = %{version}-%{release}
Provides:       libjpeg-turbo-devel = %{version}-%{release}
%description devel
Headers, development links, static libraries, pkg-config and CMake metadata.

%package tools
Summary:        Native JPEG command-line utilities
Requires:       %{name} = %{version}-%{release}
%description tools
JPEG encoder, decoder, transformer, comment readers/writers and benchmark.

%package debug
Summary:        Native JPEG library and tool debug symbols and matching sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching native Mach-O dSYM bundles and C/assembly sources.

%prep
printf '%%s  %%s\n' 6d47c2b56790451c118a7a5d6a905c7a0f0ca51ba7adeaf5321f576d95ed385a '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 5a2d8fc08104889786100f59d3e985c8f0ab5ace48da0447d988fdcb33f73efd '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 9a34027e528eea605be09ec3bf2a3cc3926f6c853e97b86914eb37f350691ca9 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libjpeg-turbo-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LDFLAGS="-arch arm64"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
%{__cmake} -S . -B native-build -G 'Unix Makefiles' \
 -DCMAKE_C_COMPILER="$CC" -DCMAKE_MAKE_PROGRAM="%{__make}" \
 -DCMAKE_BUILD_TYPE=RelWithDebInfo -DCMAKE_C_FLAGS_RELWITHDEBINFO="-O2 -g -gdwarf-4" \
 -DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_OSX_SYSROOT="$SDKROOT" \
 -DCMAKE_INSTALL_PREFIX="%{_prefix}" -DCMAKE_INSTALL_BINDIR="%{_bindir}" \
 -DCMAKE_INSTALL_LIBDIR="%{_libdir}" -DCMAKE_INSTALL_INCLUDEDIR="%{_includedir}" \
 -DCMAKE_INSTALL_MANDIR="%{_mandir}" -DCMAKE_INSTALL_DOCDIR="%{_defaultdocdir}/packages/%{name}" \
 -DCMAKE_INSTALL_NAME_DIR="%{_libdir}" -DCMAKE_INSTALL_RPATH="%{_libdir}" \
 -DENABLE_SHARED=ON -DENABLE_STATIC=ON -DWITH_SIMD=ON -DREQUIRE_SIMD=ON \
 -DWITH_TURBOJPEG=ON -DWITH_TOOLS=ON -DWITH_TESTS=ON \
 -DWITH_SYSTEM_SPNG=OFF -DWITH_SYSTEM_ZLIB=ON \
 -DZLIB_INCLUDE_DIR="%{_includedir}" -DZLIB_LIBRARY="%{_libdir}/libz.dylib"
%{__cmake} --build native-build --parallel 2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
DESTDIR="%{buildroot}" %{__cmake} --install native-build
install -d "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{debug_path}/symbols" "%{buildroot}%{debug_path}/source"
install -m 0644 LICENSE.md README.ijg "%{buildroot}%{_defaultlicensedir}/%{name}/"
find "%{buildroot}%{_bindir}" "%{buildroot}%{_libdir}" -type f > daruma-installed-files
while IFS= read -r p; do
  case "$(/usr/bin/file -b "$p")" in Mach-O*) ;; *) continue;; esac
  b="%{buildroot}%{debug_path}/symbols/${p##*/}.dSYM"
  /usr/bin/dsymutil "$p" -o "$b"
  test "$(/usr/bin/dwarfdump --uuid "$p" | awk '{print $2}')" = "$(/usr/bin/dwarfdump --uuid "$b" | awk '{print $2}')"
  /usr/bin/dwarfdump --debug-info "$b" | grep -q DW_TAG_compile_unit
done < daruma-installed-files
find src simd -type f \( -name '*.c' -o -name '*.h' -o -name '*.S' -o -name '*.asm' -o -name '*.inc' \) > daruma-source-files
find native-build -type f \( -name '*.c' -o -name '*.h' -o -name '*.S' \) >> daruma-source-files
%{_bindir}/bsdtar -cf daruma-sources.tar -T daruma-source-files
%{_bindir}/bsdtar -xf daruma-sources.tar -C "%{buildroot}%{debug_path}/source"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH PKG_CONFIG_PATH
%{daruma_compilers}
%{_bindir}/ctest --test-dir native-build --parallel 2 --output-on-failure --no-tests=error
while IFS= read -r p; do
  case "$(/usr/bin/file -b "$p")" in Mach-O*) ;; *) continue;; esac
  test "$(/usr/bin/lipo -archs "$p")" = arm64
  /usr/bin/otool -L "$p"
  if /usr/bin/otool -L "$p" | sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/|/usr/lib/libz[.]'; then exit 1; fi
done < daruma-installed-files
for p in "%{buildroot}%{_libdir}"/libjpeg.[0-9]*.dylib "%{buildroot}%{_libdir}"/libturbojpeg.[0-9]*.dylib; do
  test -L "$p" && continue
  /usr/bin/otool -D "$p" | sed '1d' | grep -Eq '^%{_libdir}/lib(turbo)?jpeg[.][0-9]+[.]dylib$'
done
/usr/bin/otool -L "%{buildroot}%{_libdir}/libturbojpeg.dylib" | grep -F '%{_libdir}/libz.1.dylib'
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig"
test "$(pkgconf --modversion libjpeg)" = '%{version}'
test "$(pkgconf --modversion libturbojpeg)" = '%{version}'
cat > daruma-jpeg-smoke.c <<'C'
#include <assert.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#include <turbojpeg.h>
int main(void) {
  unsigned char rgb[16*16*3], out[sizeof(rgb)], *jpeg = NULL;
  size_t size=0;
  memset(rgb, 100, sizeof(rgb));
  tjhandle c=tj3Init(TJINIT_COMPRESS), d=tj3Init(TJINIT_DECOMPRESS);
  assert(c && d);
  assert(!tj3Set(c,TJPARAM_QUALITY,90));
  assert(!tj3Set(c,TJPARAM_SUBSAMP,TJSAMP_444));
  assert(!tj3Compress8(c,rgb,16,0,16,TJPF_RGB,&jpeg,&size));
  assert(jpeg && size);
  assert(!tj3DecompressHeader(d,jpeg,size));
  assert(tj3Get(d,TJPARAM_JPEGWIDTH)==16 && tj3Get(d,TJPARAM_JPEGHEIGHT)==16);
  assert(!tj3Decompress8(d,jpeg,size,out,0,TJPF_RGB));
  for(size_t i=0;i<sizeof(out);i++) assert(abs((int)out[i]-100)<=2);
  tj3Free(jpeg); tj3Destroy(c); tj3Destroy(d);
  puts("Native TurboJPEG ordinary 16x16 RGB round-trip passed");
  return 0;
}
C
$CC -I"%{buildroot}%{_includedir}" daruma-jpeg-smoke.c -L"%{buildroot}%{_libdir}" -lturbojpeg -o daruma-jpeg-smoke
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-jpeg-smoke

%files
%defattr(-,root,wheel,-)
%{_libdir}/libjpeg.[0-9]*.dylib
%{_libdir}/libturbojpeg.[0-9]*.dylib
%license %{_defaultlicensedir}/%{name}/
%doc %{_defaultdocdir}/packages/%{name}/

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/jconfig.h
%{_includedir}/jerror.h
%{_includedir}/jmorecfg.h
%{_includedir}/jpeglib.h
%{_includedir}/turbojpeg.h
%{_libdir}/libjpeg.dylib
%{_libdir}/libturbojpeg.dylib
%{_libdir}/libjpeg.a
%{_libdir}/libturbojpeg.a
%{_libdir}/pkgconfig/libjpeg.pc
%{_libdir}/pkgconfig/libturbojpeg.pc
%{_libdir}/cmake/libjpeg-turbo/

%files tools
%defattr(-,root,wheel,-)
%{_bindir}/cjpeg
%{_bindir}/djpeg
%{_bindir}/jpegtran
%{_bindir}/rdjpgcom
%{_bindir}/wrjpgcom
%{_bindir}/tjbench
%{_mandir}/man1/cjpeg.1*
%{_mandir}/man1/djpeg.1*
%{_mandir}/man1/jpegtran.1*
%{_mandir}/man1/rdjpgcom.1*
%{_mandir}/man1/wrjpgcom.1*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}/
