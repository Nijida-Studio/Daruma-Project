# SPEC file for drm-mpc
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

Name:           drm-mpc
Version:        1.4.1
Release:        2
Summary:        GNU Multiple Precision Complex Arithmetic Library
License:        LGPL-3.0-or-later AND GFDL-1.3-no-invariants-or-later
URL:            https://www.multiprecision.org/mpc/
Source0:        https://ftp.gnu.org/gnu/mpc/mpc-%{version}.tar.xz
# Source0 SHA256: 91204cd32f164bd3b7c992d4a6a8ce6519511aadab30f78b6982d0bf8d73e931

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-gmp >= 6.3.0
Requires:       drm-mpfr >= 4.2.2
BuildRequires:  daruma-base-system
BuildRequires:  drm-gmp >= 6.3.0
BuildRequires:  drm-mpfr >= 4.2.2
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}

Provides:       mpc = %{version}-%{release}
Provides:       mpc-devel = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%description
GNU MPC provides arbitrary precision complex arithmetic with correctly
rounded results using Daruma's GMP and MPFR libraries. Both shared and
static libraries, the public header and pkg-config metadata are provided.

%prep
%setup -q -n mpc-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -arch arm64 -std=gnu17"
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
    --with-mpfr="%{_prefix}" \
    --enable-shared \
    --enable-static \
    --with-pic

%{__make}

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"

rm -f "%{buildroot}%{_datadir}/info/dir" \
      "%{buildroot}%{_libdir}/libmpc.la"

/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING.LESSER \
    "%{buildroot}%{_defaultlicensedir}/%{name}/"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} check

library="%{buildroot}%{_libdir}/libmpc.dylib"
test "$(/usr/bin/lipo -archs "$library")" = arm64
/usr/bin/otool -D "$library" | /usr/bin/grep -F "%{_libdir}/libmpc."
linked_libraries="$(/usr/bin/otool -L "$library" | /usr/bin/sed '1d')"
printf '%%s\n' "$linked_libraries"
printf '%%s\n' "$linked_libraries" | /usr/bin/grep -F "%{_libdir}/libgmp."
printf '%%s\n' "$linked_libraries" | /usr/bin/grep -F "%{_libdir}/libmpfr."
if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/'; then
    echo "Unexpected bootstrap or build directory dependency" >&2
    exit 1
fi

%files
%defattr(-,root,wheel,-)
%{_includedir}/mpc.h
%{_libdir}/libmpc*.dylib
%{_libdir}/libmpc.a
%{_libdir}/pkgconfig/mpc.pc
%{_datadir}/info/mpc.info*
%doc %{_defaultdocdir}/packages/%{name}/
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING.LESSER
