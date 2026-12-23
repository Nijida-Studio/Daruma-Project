# SPEC file for drm-popt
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
# ODTS Task: #15
#   https://github.com/Nijida-Studio/Daruma-Project/issues/15

Name:           drm-popt
Version:        1.19
Release:        3
Summary:        Command-line option parsing library
License:        MIT
URL:            https://github.com/rpm-software-management/popt
Source0:        https://ftp.osuosl.org/pub/rpm/popt/releases/popt-1.x/popt-%{version}.tar.gz
# Source0 SHA256: c25a4838fc8e4c1c8aacb8bd620edb3084a3d63bf8987fdad3ca2758c63240f9

Requires:       daruma-skeleton
Requires:       drm-libiconv
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-libiconv
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}

Provides:       popt = %{version}-%{release}
Provides:       libpopt = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%description
Popt is a library for parsing command-line options. This package provides
the shared library, development header, manual and pkg-config metadata
for Apple Silicon macOS. It uses Daruma's GNU libiconv.

%prep
%setup -q -n popt-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -arch arm64"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir}"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"

./configure \
    --prefix="%{_prefix}" \
    --bindir="%{_bindir}" \
    --libdir="%{_libdir}" \
    --includedir="%{_includedir}" \
    --datadir="%{_datadir}" \
    --mandir="%{_mandir}" \
    --sysconfdir="%{_sysconfdir}" \
    --with-libiconv-prefix="%{_prefix}" \
    --enable-shared --disable-static \
    --disable-nls \
    --disable-ld-version-script

%{__make} -j"$(/usr/sbin/sysctl -n hw.logicalcpu)"

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libpopt.la"

/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README CREDITS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} check

library="%{buildroot}%{_libdir}/libpopt.dylib"
test "$(/usr/bin/lipo -archs "$library")" = arm64
linked_libraries="$(/usr/bin/otool -L "$library" | /usr/bin/sed '1d')"
printf '%%s\n' "$linked_libraries"
printf '%%s\n' "$linked_libraries" | /usr/bin/grep -F '%{_libdir}/libiconv.'
if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/'; then
    echo "Unexpected bootstrap or build directory dependency" >&2
    exit 1
fi

%files
%defattr(-,root,wheel,-)
%{_libdir}/libpopt*.dylib
%{_libdir}/pkgconfig/popt.pc
%{_includedir}/popt.h
%{_mandir}/man3/popt.3*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/CREDITS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
