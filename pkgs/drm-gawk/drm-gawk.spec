# SPEC file for drm-gawk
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
# ODTS Task: #142
#   https://github.com/Nijida-Studio/Daruma-Project/issues/142

Name:           drm-gawk
Version:        5.4.2
Release:        1
Summary:        GNU Awk with arbitrary precision arithmetic and loadable extensions
License:        GPL-3.0-or-later AND GFDL-1.3-or-later
URL:            https://www.gnu.org/software/gawk/
Source0:        https://ftp.gnu.org/gnu/gawk/gawk-%{version}.tar.xz
# Source0 SHA256: b95e4909533b5f988c6b5e5539b3b3ddf76e7d7df02ca2e5b5b7d6f62db78e6a
Source99:       daruma-dsym-gnu.sh

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-gettext
Requires:       drm-libiconv
Requires:       drm-mpfr
Requires:       drm-gmp
Requires:       drm-readline
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__xz}
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-pkgconf
BuildRequires:  drm-mpfr-devel
BuildRequires:  drm-gmp-devel
BuildRequires:  drm-readline-devel
BuildRequires:  drm-ncurses-devel
Provides:       gawk = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
GNU Awk with arbitrary precision arithmetic and loadable extensions for Apple Silicon macOS.

%package devel
Summary:        Development interfaces for %{name}
Requires:       %{name} = %{version}-%{release}

%description devel
Headers and development files for software that uses %{name}.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and sources from this build of %{name}.

%prep
echo 'b95e4909533b5f988c6b5e5539b3b3ddf76e7d7df02ca2e5b5b7d6f62db78e6a  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n gawk-%{version}
# assoc_length is an enum, but the variadic dump formatter reads a long.
# Match debug.c on arm64 Darwin. Covered by dumpvars and symtab8.
sed 's/, assoc_length(r));/, (long) assoc_length(r));/' symbol.c > symbol.c.fixed
grep -Fq ', (long) assoc_length(r));' symbol.c.fixed
mv symbol.c.fixed symbol.c

%build
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CXXFLAGS="$CFLAGS"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir} -Wl,-headerpad_max_install_names"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
./configure --prefix=%{_prefix} --libdir=%{_libdir} --mandir=%{_mandir} --infodir=%{_datadir}/info --enable-nls --with-libintl-prefix=%{_prefix} --with-libiconv-prefix=%{_prefix} --with-mpfr=%{_prefix} --with-readline=%{_prefix}
%{__make} -j6

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_datadir}/info/dir"
install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
find "%{buildroot}%{_libdir}" -name '*.la' -delete
if test ! -e "%{buildroot}%{_bindir}/awk"; then ln -s gawk "%{buildroot}%{_bindir}/awk"; fi
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"

%{__make} -j4 check
tool="%{buildroot}%{_bindir}/gawk"
"$tool" -M 'BEGIN { print 2^100 + 1 }' | grep -Fx 1267650600228229401496703205377
"$tool" 'BEGIN {print 3*7}' | grep -Fx 21
/usr/bin/otool -L "$tool" | grep -F "%{_libdir}/libreadline."

%files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/
%{_bindir}/*
%{_mandir}/man1/*
%{_datadir}/info/*
%{_datadir}/locale/
%{_libdir}/gawk/
%{_datadir}/awk/
%{_prefix}/libexec/awk/
%{_mandir}/man3/*

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/gawkapi.h

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
