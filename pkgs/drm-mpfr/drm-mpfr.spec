# SPEC file for drm-mpfr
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
# ODTS Task: #147
#   https://github.com/Nijida-Studio/Daruma-Project/issues/147
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #20
#   https://github.com/Nijida-Studio/Daruma-Project/issues/20

Name:           drm-mpfr
Version:        4.2.2
Release:        3
Summary:        GNU Multiple Precision Floating-Point Reliable Library
License:        LGPL-3.0-or-later AND GFDL-1.3-no-invariants-or-later
URL:            https://www.mpfr.org/
Source99:       daruma-dsym.sh
Source0:        https://www.mpfr.org/mpfr-%{version}/mpfr-%{version}.tar.xz
# Source0 SHA256: b67ba0383ef7e8a8563734e2e889ef5ec3c3b898a01d00fa0a6869ad81c6ce01

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-gmp >= 6.3.0
BuildRequires:  daruma-base-system
BuildRequires:  drm-gmp-devel >= 6.3.0
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}

Provides:       mpfr = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
GNU MPFR provides arbitrary precision floating-point calculations with
correct rounding, using Daruma's GMP library. Both shared and static
libraries are provided, with thread-local storage support, public headers
and pkg-config metadata.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Provides:       mpfr-devel = %{version}-%{release}
Requires:       drm-gmp-devel
%description devel
Development interfaces for software using %{name}.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
%setup -q -n mpfr-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64 -std=gnu17"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-L%{_libdir} -arch arm64"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"

test "$(/usr/bin/uname -m)" = arm64

./configure \
    --prefix="%{_prefix}" \
    --libdir="%{_libdir}" \
    --includedir="%{_includedir}" \
    --datadir="%{_datadir}" \
    --infodir="%{_datadir}/info" \
    --docdir="%{_defaultdocdir}/packages/%{name}" \
    --with-gmp="%{_prefix}" \
    --enable-thread-safe \
    --enable-shared \
    --enable-static \
    --with-pic

%{__make} -j8

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"

rm -f "%{buildroot}%{_datadir}/info/dir" \
      "%{buildroot}%{_libdir}/libmpfr.la"

/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING COPYING.LESSER \
    "%{buildroot}%{_defaultlicensedir}/%{name}/"

/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} -j8 check

library="%{buildroot}%{_libdir}/libmpfr.dylib"
test "$(/usr/bin/lipo -archs "$library")" = arm64
/usr/bin/otool -D "$library" | /usr/bin/grep -F "%{_libdir}/libmpfr."
linked_libraries="$(/usr/bin/otool -L "$library" | /usr/bin/sed '1d')"
printf '%%s\n' "$linked_libraries"
printf '%%s\n' "$linked_libraries" | /usr/bin/grep -F "%{_libdir}/libgmp."
if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/'; then
    echo "Unexpected bootstrap or build directory dependency" >&2
    exit 1
fi

%files
%defattr(-,root,wheel,-)
%{_libdir}/libmpfr.[0-9]*.dylib
%{_datadir}/info/mpfr.info*
%doc %{_defaultdocdir}/packages/%{name}/
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
%license %{_defaultlicensedir}/%{name}/COPYING.LESSER

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/mpfr.h
%{_includedir}/mpf2mpfr.h
%{_libdir}/libmpfr.dylib
%{_libdir}/libmpfr.a
%{_libdir}/pkgconfig/mpfr.pc

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
