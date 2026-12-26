# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# ODTS Task: #321
# https://github.com/Nijida-Studio/Daruma-Project/issues/321

Name:           drm-gdbm
Version:        1.26
Release:        1
Summary:        Native GNU database manager library
License:        GPL-3.0-or-later
URL:            https://www.gnu.org/software/gdbm/
Source0:        https://ftp.gnu.org/gnu/gdbm/gdbm-%{version}.tar.gz
Source1:        https://ftp.gnu.org/gnu/gdbm/gdbm-%{version}.tar.gz.sig
# Release key exported from the official GNU keyring; detached signature verified.
Source2:        gdbm-%{version}-gnu-release-key.asc
Source99:       daruma-dsym-gnu.sh

Requires:       daruma-skeleton
Requires:       drm-gettext
Requires:       drm-libiconv
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-readline-devel
BuildRequires:  drm-ncurses-devel
BuildRequires:  drm-autoconf
BuildRequires:  drm-automake
BuildRequires:  drm-libtool
BuildRequires:  drm-flex
BuildRequires:  drm-bison
BuildRequires:  drm-texinfo
BuildRequires:  drm-pkgconf
BuildRequires:  drm-coreutils
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Provides:       gdbm = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native 64-bit ARM64 GNU database manager shared library for local key/value
storage, with configurable memory-mapped I/O and native localization.

%package compat
Summary: Historical DBM and NDBM compatibility library
Requires: %{name} = %{version}-%{release}
%description compat
Versioned GNU GDBM library implementing historical DBM and NDBM compatibility.

%package tools
Summary: GNU GDBM database management utilities
Requires: %{name} = %{version}-%{release}
Requires: drm-readline
Requires: drm-ncurses
%description tools
GNU GDBM command-line database inspection and import/export tools.

%package devel
Summary: C headers and native static and shared development links for GDBM
Requires: %{name} = %{version}-%{release}
Requires: %{name}-compat = %{version}-%{release}
Requires: drm-gettext-devel
Requires: drm-libiconv-devel
Provides: gdbm-devel = %{version}-%{release}
%description devel
GDBM and optional DBM compatibility headers, static archives, linker symlinks,
manual and local pkg-config metadata for native consumers.

%package debug
Summary: Matching native symbols and sources for GDBM
Requires: %{name} = %{version}-%{release}
AutoReqProv: no
%description debug
Exact matching dSYM bundles and C sources from the package build.

%prep
printf '%%s  %%s\n' 6a24504a14de4a744103dcb936be976df6fbe88ccff26065e54c1c47946f4a5e '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' a5660cca0b1d1947f99343e2c1f1efef8e9614f0aaa4da4245d4aedbe2f5496c '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 62a94a391c4940ef004c4b74394370ba5aa6ce31e6577356bf82b97d1c441d67 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 179e2cb0c89d83236011ae517abed524b1a43062fb3adabc01ab56fc2b95db4e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n gdbm-%{version}
# Prefer the native wide-character ncurses ABI used by Daruma Readline to
# the SDK ncurses/curses/termcap shims. Preserve the upstream fallback list.
# Use the shipped configure script; the release requires no regeneration.
/usr/bin/grep -F 'for lib in ncurses curses termcap' configure
/usr/bin/sed -i '' 's/for lib in ncurses curses termcap/for lib in ncursesw ncurses curses termcap/' configure

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -arch arm64 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source"
export CPPFLAGS='-I%{_includedir}'
export LDFLAGS='-arch arm64 -L%{_libdir}'
export PKG_CONFIG_LIBDIR='%{_libdir}/pkgconfig'
./configure --prefix='%{_prefix}' --bindir='%{_bindir}' --libdir='%{_libdir}' --includedir='%{_includedir}' \
 --mandir='%{_mandir}' --infodir='%{_infodir}' --datadir='%{_datadir}' --enable-shared --enable-static \
 --enable-libgdbm-compat --enable-memory-mapped-io --enable-nls --with-readline \
 --with-libintl-prefix='%{_prefix}' --with-libiconv-prefix='%{_prefix}'
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 install DESTDIR='%{buildroot}'
rm -f '%{buildroot}%{_libdir}/libgdbm.la' '%{buildroot}%{_libdir}/libgdbm_compat.la' '%{buildroot}%{_infodir}/dir'
/usr/bin/install -d '%{buildroot}%{_libdir}/pkgconfig' '%{buildroot}%{_defaultdocdir}/packages/%{name}' '%{buildroot}%{_defaultlicensedir}/%{name}'
/usr/bin/install -m 0644 README NEWS AUTHORS THANKS '%{buildroot}%{_defaultdocdir}/packages/%{name}/'
/usr/bin/install -m 0644 COPYING '%{buildroot}%{_defaultlicensedir}/%{name}/'
# Upstream does not install .pc files; supply package discovery for consumers.
cat > '%{buildroot}%{_libdir}/pkgconfig/gdbm.pc' <<'PC'
prefix=%{_prefix}
libdir=${prefix}/lib
includedir=${prefix}/include
Name: GDBM
Description: GNU database manager library
Version: %{version}
Libs: -L${libdir} -lgdbm
Libs.private: -lintl -liconv
Cflags: -I${includedir}
PC
cat > '%{buildroot}%{_libdir}/pkgconfig/gdbm_compat.pc' <<'PC'
prefix=%{_prefix}
libdir=${prefix}/lib
includedir=${prefix}/include
Name: GDBM compatibility
Description: GNU DBM and NDBM compatibility library
Version: %{version}
Requires.private: gdbm = %{version}
Libs: -L${libdir} -lgdbm_compat
Cflags: -I${includedir}
PC
/bin/sh '%{SOURCE99}' '%{buildroot}' '%{_prefix}' '%{debug_path}'

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 check > daruma-upstream-check.log 2>&1 || { cat daruma-upstream-check.log; exit 1; }
cat daruma-upstream-check.log
for f in '%{buildroot}%{_libdir}/libgdbm.6.dylib' '%{buildroot}%{_libdir}/libgdbm_compat.4.dylib' '%{buildroot}%{_bindir}/gdbmtool' '%{buildroot}%{_bindir}/gdbm_load' '%{buildroot}%{_bindir}/gdbm_dump'; do
  test "$(/usr/bin/lipo -archs "$f")" = arm64
  /usr/bin/codesign --verify --strict "$f"
  /usr/bin/otool -L "$f"
  if /usr/bin/otool -L "$f" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/|/usr/lib/lib(ncurses|readline|iconv|intl)'; then exit 1; fi
done
/usr/bin/otool -D '%{buildroot}%{_libdir}/libgdbm.6.dylib' | grep -Fx '%{_libdir}/libgdbm.6.dylib'
/usr/bin/otool -D '%{buildroot}%{_libdir}/libgdbm_compat.4.dylib' | grep -Fx '%{_libdir}/libgdbm_compat.4.dylib'
test "$(/usr/bin/lipo -archs '%{buildroot}%{_libdir}/libgdbm.a')" = arm64
test "$(/usr/bin/lipo -archs '%{buildroot}%{_libdir}/libgdbm_compat.a')" = arm64

%files
%defattr(-,root,wheel,-)
%{_libdir}/libgdbm.[0-9]*.dylib
%{_datadir}/locale/*/LC_MESSAGES/gdbm.mo
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/*
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files compat
%defattr(-,root,wheel,-)
%{_libdir}/libgdbm_compat.[0-9]*.dylib

%files tools
%defattr(-,root,wheel,-)
%{_bindir}/gdbmtool
%{_bindir}/gdbm_load
%{_bindir}/gdbm_dump
%{_mandir}/man1/gdbm*.1*

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/gdbm.h
%{_includedir}/dbm.h
%{_includedir}/ndbm.h
%{_libdir}/libgdbm.dylib
%{_libdir}/libgdbm.a
%{_libdir}/libgdbm_compat.dylib
%{_libdir}/libgdbm_compat.a
%{_libdir}/pkgconfig/gdbm.pc
%{_libdir}/pkgconfig/gdbm_compat.pc
%{_mandir}/man3/gdbm.3*
%{_infodir}/gdbm.info*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
