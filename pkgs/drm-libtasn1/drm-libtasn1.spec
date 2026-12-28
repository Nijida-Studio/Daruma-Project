# SPEC file for drm-libtasn1
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #335
Name:           drm-libtasn1
Version:        4.21.0
Release:        1
Summary:        Native ASN.1 structure library
License:        LGPL-2.1-or-later AND GPL-3.0-or-later
URL:            https://www.gnu.org/software/libtasn1/
Source0:        https://ftp.gnu.org/gnu/libtasn1/libtasn1-%{version}.tar.gz
Source1:        https://ftp.gnu.org/gnu/libtasn1/libtasn1-%{version}.tar.gz.sig
Source2:        https://josefsson.org/key-20190320.txt#/libtasn1-%{version}-release-key.asc
Source99:       daruma-dsym.sh
# Verified detached signature: primary B1D2BD1375BECB784CF4F8C4D73CF638C53C06BE.
Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libtool
BuildRequires:  drm-texinfo
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}
Provides:       libtasn1 = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native ASN.1 library for parsing, encoding and decoding data structures.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
%description devel
Library headers, static archive, shared library link, development man pages
and pkg-config data.

%package tools
Summary:        ASN.1 command-line tools
Requires:       %{name} = %{version}-%{release}
%description tools
The upstream ASN.1 syntax parser, encoder and decoder.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       %{name}-tools = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and source files from the same build.

%prep
printf '%%s  %%s\n' 1d8a444a223cc5464240777346e125de51d8e6abf0b8bac742ac84609167dc87 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' a81037649b953c9ecb2e8f8fa24cb5c79456fd9af31499d6b753fa6569656807 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 5b709954ed0d1f2a34b020412b0c1537fc76ea84420017086f3d2c84aced4c8c '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libtasn1-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LDFLAGS="-arch arm64"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
test "$(/usr/bin/uname -m)" = arm64
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" \
    --mandir="%{_mandir}" --infodir="%{_infodir}" --enable-shared --enable-static
%{__make} -j2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libtasn1.la" "%{buildroot}%{_infodir}/dir"
mkdir -p "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS AUTHORS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING COPYING.LESSERv2 "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} -j2 check
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libtasn1.dylib")" = arm64
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libtasn1.a")" = arm64
/usr/bin/otool -L "%{buildroot}%{_libdir}/libtasn1.dylib"
if /usr/bin/otool -L "%{buildroot}%{_libdir}/libtasn1.dylib" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
export PKG_CONFIG_PATH="%{buildroot}%{_libdir}/pkgconfig"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
test "$(%{_bindir}/pkgconf --modversion libtasn1)" = "%{version}"

%files
%defattr(-,root,wheel,-)
%{_libdir}/libtasn1.[0-9]*.dylib
%{_infodir}/libtasn1.info*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/*
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING*

%files devel
%defattr(-,root,wheel,-)
%{_libdir}/libtasn1.dylib
%{_libdir}/libtasn1.a
%{_libdir}/pkgconfig/libtasn1.pc
%{_includedir}/libtasn1.h
%{_mandir}/man3/asn1*.3*

%files tools
%defattr(-,root,wheel,-)
%{_bindir}/asn1Parser
%{_bindir}/asn1Coding
%{_bindir}/asn1Decoding
%{_mandir}/man1/asn1*.1*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
