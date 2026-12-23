# SPEC file for drm-bdw-gc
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
# ODTS Task: #111
#   https://github.com/Nijida-Studio/Daruma-Project/issues/111

Name:           drm-bdw-gc
Version:        8.2.12
Release:        1
Summary:        Boehm-Demers-Weiser conservative garbage collector
License:        LicenseRef-Boehm-GC
URL:            https://www.hboehm.info/gc/
Source0:        https://github.com/ivmai/bdwgc/releases/download/v%{version}/gc-%{version}.tar.gz
# Source0 SHA256: 42e5194ad06ab6ffb806c83eb99c03462b495d979cda782f3c72c08af833cd4e

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
BuildRequires:  drm-pkgconf

%description
Thread-aware garbage collection for C programs including GNU Guile.

%prep
%setup -q -n gc-%{version}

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
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --disable-static --enable-threads=posix --with-libatomic-ops=none
%{__make} -j4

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
/usr/bin/install -m 0644 README.QUICK "%{buildroot}%{_defaultlicensedir}/%{name}/"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} -j4 check
lib="%{buildroot}%{_libdir}/libgc.dylib"
test "$(/usr/bin/lipo -archs "$lib")" = arm64
/usr/bin/otool -L "$lib" > linkage.raw
/usr/bin/sed '1d' linkage.raw > linkage.txt
test -s linkage.txt
cat linkage.txt
if grep -E "/opt/homebrew/|/rpm/build/" linkage.txt; then exit 1; fi
PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig" %{__pkg_config} --atleast-version=7.2 bdw-gc

%files
%defattr(-,root,wheel,-)
%{_libdir}/libgc*.dylib
%{_libdir}/libcord*.dylib
%{_libdir}/pkgconfig/bdw-gc.pc
%{_includedir}/gc/
%{_includedir}/gc*.h
%doc %{_datadir}/doc/gc/
%{_mandir}/man3/gc*
%license %{_defaultlicensedir}/%{name}/
