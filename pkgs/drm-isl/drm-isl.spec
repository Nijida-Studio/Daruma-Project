# SPEC file for drm-isl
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
# ODTS Task: #20
#   https://github.com/Nijida-Studio/Daruma-Project/issues/20

Name:           drm-isl
Version:        0.28
Release:        2
Summary:        Integer Set Library for polyhedral optimization
License:        MIT
URL:            https://libisl.sourceforge.io/
Source0:        https://libisl.sourceforge.io/isl-%{version}.tar.xz
# Source0 SHA256: 3dc31b8e1b18329e42d5dfbf84dd55e15c59b61569a2ab246f61497d9592f727

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-gmp >= 6.3.0
BuildRequires:  daruma-base-system
BuildRequires:  drm-gmp >= 6.3.0
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}

Provides:       isl = %{version}-%{release}
Provides:       isl-devel = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%description
The Integer Set Library manipulates sets and relations of integer points
bounded by linear constraints. It supports GCC's Graphite loop optimization
framework. Daruma uses its own GMP for arbitrary-precision arithmetic and
provides both shared and static libraries, C and C++ headers and pkg-config data.

%prep
%setup -q -n isl-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -arch arm64 -std=gnu17"
export CXXFLAGS="-O2 -arch arm64 -std=gnu++17"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-L%{_libdir} -arch arm64"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"

test "$(/usr/bin/uname -m)" = arm64

./configure \
    --prefix="%{_prefix}" \
    --libdir="%{_libdir}" \
    --includedir="%{_includedir}" \
    --datadir="%{_datadir}" \
    --docdir="%{_defaultdocdir}/packages/%{name}" \
    --with-gmp=system \
    --with-gmp-prefix="%{_prefix}" \
    --enable-shared \
    --enable-static \
    --with-pic

%{__make}

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"

rm -f "%{buildroot}%{_libdir}/libisl.la"

/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README AUTHORS ChangeLog \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 LICENSE \
    "%{buildroot}%{_defaultlicensedir}/%{name}/"
if [ -f doc/manual.pdf ]; then
    /usr/bin/install -m 0644 doc/manual.pdf "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
fi

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} check

library="%{buildroot}%{_libdir}/libisl.dylib"
test "$(/usr/bin/lipo -archs "$library")" = arm64
/usr/bin/otool -D "$library" | /usr/bin/grep -F "%{_libdir}/libisl."
linked_libraries="$(/usr/bin/otool -L "$library" | /usr/bin/sed '1d')"
printf '%%s\n' "$linked_libraries"
printf '%%s\n' "$linked_libraries" | /usr/bin/grep -F "%{_libdir}/libgmp."
if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/'; then
    echo "Unexpected bootstrap or build directory dependency" >&2
    exit 1
fi

%files
%defattr(-,root,wheel,-)
%{_includedir}/isl/
%{_libdir}/libisl*.dylib
%{_libdir}/libisl.a
%{_libdir}/libisl*-gdb.py
%{_libdir}/pkgconfig/isl.pc
%{_datadir}/aclocal/isl_detect_clang.m4
%doc %{_defaultdocdir}/packages/%{name}/
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE
