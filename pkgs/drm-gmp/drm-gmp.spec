# SPEC file for drm-gmp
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

Name:           drm-gmp
Version:        6.3.0
Release:        2
Summary:        GNU Multiple Precision Arithmetic Library
License:        LGPL-3.0-or-later OR GPL-2.0-or-later
URL:            https://gmplib.org/
Source0:        https://ftp.gnu.org/gnu/gmp/gmp-%{version}.tar.xz
# Source0 SHA256: a3c2b80201b89e68616f4ad30bc66aee4927c3ce50e33929ca819d5c43538898

Requires:       daruma-skeleton
Requires:       daruma-base-system
BuildRequires:  daruma-base-system
BuildRequires:  drm-m4
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}

Provides:       gmp = %{version}-%{release}
Provides:       gmp-devel = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%description
GNU MP provides arbitrary precision integer, rational and floating-point
arithmetic. Daruma supplies both the C and C++ interfaces, with shared and
static libraries, headers and pkg-config metadata. GMP is a prerequisite for
MPFR, MPC and GCC.

%prep
%setup -q -n gmp-%{version}
# ODTS #104: match the unsigned long argument consumed by va_arg in rand/rand.c.
# Darwin arm64 stores variadic integers at their actual width.
/usr/bin/sed -i '' 's/GMP_RAND_ALG_LC, /GMP_RAND_ALG_LC, (unsigned long) /' tests/rand/t-rand.c
test "$(/usr/bin/grep -c 'GMP_RAND_ALG_LC, (unsigned long)' tests/rand/t-rand.c)" = 3

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
# GMP 6.3.0's release configure probes require pre-C23 C semantics.
export CFLAGS="-O2 -arch arm64 -std=gnu17"
export CXXFLAGS="-O2 -arch arm64 -std=gnu++17"
export LDFLAGS="-arch arm64"
export M4="%{_bindir}/m4"
export ABI=64

test "$(/usr/bin/uname -m)" = arm64

./configure \
    --build=aarch64-apple-darwin \
    --host=aarch64-apple-darwin \
    --prefix="%{_prefix}" \
    --libdir="%{_libdir}" \
    --includedir="%{_includedir}" \
    --datadir="%{_datadir}" \
    --infodir="%{_datadir}/info" \
    --docdir="%{_defaultdocdir}/packages/%{name}" \
    --enable-cxx \
    --enable-shared \
    --enable-static \
    --with-pic

%{__make}

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export M4="%{_bindir}/m4"
%{__make} install DESTDIR="%{buildroot}"

rm -f "%{buildroot}%{_datadir}/info/dir" \
      "%{buildroot}%{_libdir}/libgmp.la" \
      "%{buildroot}%{_libdir}/libgmpxx.la"

/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING.LESSERv3 COPYINGv2 COPYINGv3 \
    "%{buildroot}%{_defaultlicensedir}/%{name}/"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export M4="%{_bindir}/m4"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} check

for name in gmp gmpxx; do
    library="%{buildroot}%{_libdir}/lib${name}.dylib"
    test "$(/usr/bin/lipo -archs "$library")" = arm64
    /usr/bin/otool -D "$library" | /usr/bin/grep -F "%{_libdir}/lib${name}."
    linked_libraries="$(/usr/bin/otool -L "$library" | /usr/bin/sed '1d')"
    printf '%%s\n' "$linked_libraries"
    if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/'; then
        echo "Unexpected bootstrap or build directory dependency" >&2
        exit 1
    fi
done

test -f "%{buildroot}%{_includedir}/gmp.h"
test -f "%{buildroot}%{_includedir}/gmpxx.h"

%files
%defattr(-,root,wheel,-)
%{_includedir}/gmp.h
%{_includedir}/gmpxx.h
%{_libdir}/libgmp*.dylib
%{_libdir}/libgmp.a
%{_libdir}/libgmpxx.a
%{_libdir}/pkgconfig/gmp.pc
%{_libdir}/pkgconfig/gmpxx.pc
%{_datadir}/info/gmp.info*
%doc %{_defaultdocdir}/packages/%{name}/
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING.LESSERv3
%license %{_defaultlicensedir}/%{name}/COPYINGv2
%license %{_defaultlicensedir}/%{name}/COPYINGv3
