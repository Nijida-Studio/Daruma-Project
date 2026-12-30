# SPEC file for drm-libpng
# Daruma - a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #352
# https://github.com/Nijida-Studio/Daruma-Project/issues/352

Name:           drm-libpng
Version:        1.6.59
Release:        1
Summary:        Native Portable Network Graphics reference library
License:        libpng-2.0
URL:            https://www.libpng.org/pub/png/libpng.html
Source0:        https://downloads.sourceforge.net/project/libpng/libpng16/%{version}/libpng-%{version}.tar.xz
Source99:       daruma-dsym.sh
# Published SHA-256 from the libpng maintainer's 2026-09-30 release announcement:
# https://sourceforge.net/p/png-mng/mailman/png-mng-announce/
Requires:       daruma-skeleton
Requires:       drm-zlib >= 1.2.13
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-zlib-devel >= 1.2.13
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       libpng = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native PNG reference library supporting PNG read and write operations for
Daruma on Apple Silicon. Uses the independent native Daruma zlib provider.

%package devel
Summary:        Development libraries and headers for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-zlib-devel >= 1.2.13
%description devel
Native development headers, linker aliases, static archives, pkg-config
metadata and the upstream configuration scripts.

%package tools
Summary:        Upstream PNG command-line maintenance utilities
Requires:       %{name} = %{version}-%{release}
%description tools
The standard PNG maintenance utilities supplied by the libpng distribution.

%package debug
Summary:        Matching native debugging symbols and sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Mach-O dSYM bundles and matching sources for the native libraries and tools.

%prep
printf '%%s  %%s\n' d80dd2a38a37f803cb9b6ac7b14bd6e74ddc3b654780a8380bdf93523fdb4389 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libpng-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export CPPFLAGS="-I%{_includedir}"
export CFLAGS="-std=gnu17 -O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LDFLAGS="-arch arm64 -L%{_libdir}"
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" --mandir="%{_mandir}" --enable-shared --enable-static
%{__make} -j2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{__make} -j1 install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}"/libpng*.la
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README ANNOUNCE CHANGES "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
%{__make} -j1 check
for p in "%{buildroot}%{_libdir}"/libpng16.dylib "%{buildroot}%{_libdir}"/libpng16.a "%{buildroot}%{_bindir}/pngfix" "%{buildroot}%{_bindir}/png-fix-itxt"; do
  test "$(/usr/bin/lipo -archs "$p")" = arm64
done
p="%{buildroot}%{_libdir}/libpng16.dylib"
/usr/bin/otool -D "$p"
/usr/bin/otool -L "$p"
/usr/bin/otool -D "$p" | sed '1d' | grep -q '^/usr/local/lib/libpng16\.'
/usr/bin/otool -L "$p" | sed '1d' | grep -q '/usr/local/lib/libz\.1\.dylib'
if /usr/bin/otool -L "$p" | sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/|/usr/lib/libz'; then exit 1; fi
cat > daruma-png-check.c <<'C'
#include <png.h>
#include <string.h>
int main(void) {
  png_image image;
  unsigned char data[3] = {23, 80, 146}, out[3] = {0, 0, 0};
  memset(&image, 0, sizeof(image));
  image.version = PNG_IMAGE_VERSION;
  image.width = image.height = 1;
  image.format = PNG_FORMAT_RGB;
  if (!png_image_write_to_file(&image, "daruma-png-check.png", 0, data, 0, NULL)) return 1;
  png_image_free(&image);
  memset(&image, 0, sizeof(image));
  image.version = PNG_IMAGE_VERSION;
  if (!png_image_begin_read_from_file(&image,"daruma-png-check.png")) return 2;
  image.format = PNG_FORMAT_RGB;
  if (image.width != 1 || image.height != 1) return 3;
  if (!png_image_finish_read(&image, NULL, out, 0, NULL)) return 4;
  png_image_free(&image);
  return memcmp(data, out, sizeof(data)) != 0;
}
C
$CC -I"%{buildroot}%{_includedir}" daruma-png-check.c -L"%{buildroot}%{_libdir}" -lpng16 -o daruma-png-check
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-png-check

%files
%defattr(-,root,wheel,-)
%{_libdir}/libpng16.*.dylib
%{_defaultdocdir}/packages/%{name}/
%license %{_defaultlicensedir}/%{name}/LICENSE

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/libpng16/
%{_includedir}/png*.h
%{_libdir}/libpng16.dylib
%{_libdir}/libpng.dylib
%{_libdir}/libpng*.a
%{_libdir}/pkgconfig/libpng*.pc
%{_bindir}/libpng*-config
%{_mandir}/man3/libpng*.3*
%{_mandir}/man5/png.5*

%files tools
%defattr(-,root,wheel,-)
%{_bindir}/pngfix
%{_bindir}/png-fix-itxt

%files debug
%defattr(-,root,wheel,-)
%{debug_path}/
