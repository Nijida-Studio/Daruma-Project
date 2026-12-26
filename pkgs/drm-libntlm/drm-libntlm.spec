# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #294
Name:           drm-libntlm
Version:        1.8
Release:        1
Summary:        Legacy NTLM interoperability library
License:        LGPL-2.1-or-later
URL:            https://www.nongnu.org/libntlm/
Source0:        https://download.savannah.nongnu.org/releases/libntlm/libntlm-%{version}.tar.gz
Source1:        https://download.savannah.nongnu.org/releases/libntlm/libntlm-%{version}.tar.gz.sig
Source2:        josefsson-gnu-release-key.asc
Source99:       daruma-dsym.sh
# Historical release signatures valid at publication; official GNU keyring.
# Primary B1D2BD1375BECB784CF4F8C4D73CF638C53C06BE.
Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-pkgconf
BuildRequires:  drm-libtool
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       libntlm = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Legacy NTLM interoperability library. Native arm64 macOS package.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
%description devel
Public headers, shared-library development link, static archive and pkg-config metadata.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and source files from the same build.

%prep
printf '%%s  %%s\n' ce6569a47a21173ba69c990965f73eb82d9a093eb871f935ab64ee13df47fda1 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 10fc60f4ca9e4c0aaa4d0ed97cc5afb14ac0af600ff768d86e8c89d09d30e3c6 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 28365b542516dd6c6cc6838b72ed04a4e111b40e02028eb3b34d920f9f70879c '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libntlm-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir}"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" --mandir="%{_mandir}" --enable-shared --enable-static 
%{__make} -j2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libntlm.la" "%{buildroot}%{_datadir}/info/dir"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS AUTHORS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j2 check > daruma-upstream-check.log 2>&1 || { cat daruma-upstream-check.log; exit 1; }
cat daruma-upstream-check.log
for f in "%{buildroot}%{_libdir}/"libntlm*.dylib; do
    test "$(/usr/bin/lipo -archs "$f")" = arm64
    /usr/bin/otool -L "$f"
    if /usr/bin/otool -L "$f" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
done
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libntlm.a")" = arm64
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig:%{_libdir}/pkgconfig"
test "$(pkgconf --modversion libntlm)" = '%{version}'

%files
%defattr(-,root,wheel,-)
%{_libdir}/libntlm.[0-9]*.dylib
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/ntlm.h
%{_libdir}/libntlm.dylib
%{_libdir}/libntlm.a
%{_libdir}/pkgconfig/libntlm.pc

%files debug
%defattr(-,root,wheel,-)
%{debug_path}

