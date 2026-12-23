# SPEC file for drm-guile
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
# ODTS Task: #109
#   https://github.com/Nijida-Studio/Daruma-Project/issues/109

Name:           drm-guile
Version:        2.2.7
Release:        1
Summary:        GNU Guile Scheme interpreter and embedding library
License:        LGPL-3.0-or-later
URL:            https://www.gnu.org/software/guile/
Source0:        https://ftp.gnu.org/gnu/guile/guile-%{version}.tar.gz
# Source0 SHA256: 44b4c5fbbe257ccdebea18420212c9b3e90c3c86a54920d8554039fc6769a007

# ODTS #109: Guile stores VM bytecode in ELF containers with no native
# machine type. Only the Scheme cache is outside ELF library discovery.
%global __elf_exclude_path ^%{_libdir}/guile/2[.]2/ccache/.*[.]go$

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Requires:       drm-bdw-gc
Requires:       drm-gmp
Requires:       drm-libiconv
Requires:       drm-libtool
Requires:       drm-libunistring
BuildRequires:  drm-bdw-gc
BuildRequires:  drm-gmp
BuildRequires:  drm-libiconv
BuildRequires:  drm-libtool
BuildRequires:  drm-libunistring
BuildRequires:  drm-pkgconf
BuildRequires:  drm-automake
BuildRequires:  drm-texinfo

%description
GNU Guile provides the Scheme interpreter and C API used by GNU AutoGen.

%prep
%setup -q -n guile-%{version}
# ODTS #109: Guile's bundled scripts identify Apple Silicon as 32-bit ARM.
aux="$(%{_bindir}/automake --print-libdir)"
for name in config.guess config.sub; do
    /usr/bin/install -m 0755 "$aux/$name" "build-aux/$name"
done
./build-aux/config.guess | grep '^aarch64-apple-darwin'
# ODTS #109: BSD sed requires an explicit suffix when installing the GDB helper.
/usr/bin/sed -i '' 's/$(SED) -i -e/$(SED) -i "" -e/' libguile/Makefile.in
grep -F '$(SED) -i "" -e' libguile/Makefile.in
%build
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-L%{_libdir}"
export CFLAGS="-O2 -std=gnu17"
# ODTS #109: use the SDK's libffi headers and native runtime.
export LIBFFI_CFLAGS="-I$SDKROOT/usr/include/ffi" LIBFFI_LIBS="-lffi"
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --disable-static \
    --with-libiconv-prefix="%{_prefix}" --with-libunistring-prefix="%{_prefix}" \
    --with-libgmp-prefix="%{_prefix}" --with-libltdl-prefix="%{_prefix}"
%{__make} -j6

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_infodir}/dir"
find "%{buildroot}%{_libdir}" -name '*.la' -delete
/usr/bin/install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 LICENSE COPYING COPYING.LESSER "%{buildroot}%{_defaultlicensedir}/%{name}/"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} -j4 check
./meta/uninstalled-env guile -c '(exit (= (+ 20 22) 42))'
lib="%{buildroot}%{_libdir}/libguile-2.2.dylib"
test "$(/usr/bin/lipo -archs "$lib")" = arm64
/usr/bin/otool -L "$lib" > linkage.raw
/usr/bin/sed '1d' linkage.raw > linkage.txt
test -s linkage.txt
cat linkage.txt
if grep -E "/opt/homebrew/|/rpm/build/" linkage.txt; then exit 1; fi

%files
%defattr(-,root,wheel,-)
%{_bindir}/guile*
%{_bindir}/guild
%{_includedir}/guile/
%{_libdir}/libguile*.dylib
%{_libdir}/libguile-2.2.*.dylib-gdb.scm
%{_libdir}/guile/
%{_libdir}/pkgconfig/guile-2.2.pc
%{_datadir}/guile/
%{_datadir}/aclocal/guile*.m4
%{_infodir}/guile*.info*
%{_infodir}/r5rs.info*
%{_mandir}/man1/guile*.1*
%license %{_defaultlicensedir}/%{name}/
