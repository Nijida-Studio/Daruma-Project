# SPEC file for drm-libunistring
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
# ODTS Task: #110
#   https://github.com/Nijida-Studio/Daruma-Project/issues/110

Name:           drm-libunistring
Version:        1.5
Release:        1
Summary:        Unicode string processing library
License:        LGPL-3.0-or-later OR GPL-2.0-or-later
URL:            https://www.gnu.org/software/libunistring/
Source0:        https://ftp.gnu.org/gnu/libunistring/libunistring-%{version}.tar.xz
# Source0 SHA256: fe89007a8a414ae4790b816b86859e877d3ab135db3c37f06541ff7e85ac344b

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__xz}
Requires:       drm-libiconv
BuildRequires:  drm-libiconv

%description
GNU libunistring provides Unicode conversion and string handling for Guile.

%prep
%setup -q -n libunistring-%{version}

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
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --disable-static --with-libiconv-prefix="%{_prefix}"
%{__make} -j8

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}"/*.la "%{buildroot}%{_infodir}/dir"
/usr/bin/install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 COPYING COPYING.LIB "%{buildroot}%{_defaultlicensedir}/%{name}/"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} -j8 check
lib="%{buildroot}%{_libdir}/libunistring.dylib"
test "$(/usr/bin/lipo -archs "$lib")" = arm64
/usr/bin/otool -L "$lib" > linkage.raw
/usr/bin/sed '1d' linkage.raw > linkage.txt
test -s linkage.txt
cat linkage.txt
if grep -E "/opt/homebrew/|/rpm/build/" linkage.txt; then exit 1; fi
grep -F "%{_libdir}/libiconv." linkage.txt

%files
%defattr(-,root,wheel,-)
%{_libdir}/libunistring*.dylib
%{_includedir}/uni*.h
%{_includedir}/unistring/
%{_infodir}/libunistring.info*
%doc %{_datadir}/doc/libunistring/
%license %{_defaultlicensedir}/%{name}/
