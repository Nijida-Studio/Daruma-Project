# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #173
Name:           drm-flex
Version:        2.7.26
Release:        1
Summary:        Native fast lexical analyzer generator
License:        BSD-3-Clause
URL:            https://flexlexer.org/
Source0:        https://github.com/westes/flex/releases/download/v%{version}/flex-%{version}.tar.gz
Source99:       daruma-dsym.sh
# Verified signed stable release SHA256: 418b74589bac73cfedf49730422a8ec6bc20f68ff564e9e65aa9a8873f18f0bc
Requires:       daruma-skeleton
Requires:       drm-m4
Requires:       drm-gettext
Requires:       drm-libiconv
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-bison
BuildRequires:  drm-m4
BuildRequires:  drm-libtool
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-texinfo
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}
Provides:       flex = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native lexical analyzer generator, including self-bootstrap, NLS and scanner runtime.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Provides:       flex-devel = %{version}-%{release}

%description devel
C++ scanner header, static runtime, development library link and pkg-config data.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build.

%prep
printf '%%s  %%s\n' 418b74589bac73cfedf49730422a8ec6bc20f68ff564e9e65aa9a8873f18f0bc "%{SOURCE0}" | /usr/bin/shasum -a 256 -c -
%setup -q -n flex-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export M4="%{_bindir}/m4" YACC="%{_bindir}/bison -y"
# Bootstrap from the authenticated release's generated scanner, not host Flex.
export LEX=:
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64 -std=gnu11"
export CXXFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CPPFLAGS="-I%{_includedir}" LDFLAGS="-arch arm64 -L%{_libdir}"
test "$(uname -m)" = arm64
test -s src/scan.c
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --mandir="%{_mandir}" --infodir="%{_infodir}" --docdir="%{_defaultdocdir}/packages/%{name}" --with-libiconv-prefix="%{_prefix}" --with-libintl-prefix="%{_prefix}" --enable-nls --enable-bootstrap --enable-libfl --enable-static --enable-shared
%{__make} -j1
test -s src/stage1scan.c
test -s src/stage2scan.c
cmp src/stage1scan.c src/stage2scan.c

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
%{__make} -j1 install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libfl.la" "%{buildroot}%{_infodir}/dir"
/usr/bin/install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"
# Generated scanner/parser line directives refer to the original grammar files.
/usr/bin/install -m 0644 src/scan.l src/parse.y "%{buildroot}%{debug_path}/source/src/"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
%{__make} -j1 check
cat tests/test-suite.log
for f in "%{buildroot}%{_bindir}/flex" "%{buildroot}%{_libdir}/libfl.dylib"; do
  test "$(/usr/bin/lipo -archs "$f")" = arm64
  /usr/bin/otool -L "$f"
  if /usr/bin/otool -L "$f" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
done
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libfl.a")" = arm64

%files
%defattr(-,root,wheel,-)
%{_bindir}/flex
%{_bindir}/flex++
%{_libdir}/libfl.[0-9]*.dylib
%{_mandir}/man1/flex.1*
%{_infodir}/flex.info*
%{_datadir}/locale/*/LC_MESSAGES/flex.mo
%doc %{_defaultdocdir}/packages/%{name}
%license %{_defaultlicensedir}/%{name}

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/FlexLexer.h
%{_libdir}/libfl.dylib
%{_libdir}/libfl.a
%{_libdir}/pkgconfig/libfl.pc

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
