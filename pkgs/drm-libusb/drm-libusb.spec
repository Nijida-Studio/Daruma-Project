# SPEC file for drm-libusb
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #328
# https://github.com/Nijida-Studio/Daruma-Project/issues/328

Name:           drm-libusb
Version:        1.0.30
Release:        1
Summary:        Native USB access library for Apple Silicon
License:        LGPL-2.1-or-later
URL:            https://libusb.info/
Source0:        https://github.com/libusb/libusb/releases/download/v%{version}/libusb-%{version}.tar.bz2
Source1:        https://github.com/libusb/libusb/releases/download/v%{version}/libusb-%{version}.tar.bz2.asc
Source2:        https://raw.githubusercontent.com/libusb/libusb/v%{version}/KEYS#/libusb-%{version}-release-keys.asc
Source99:       daruma-dsym.sh
# Verified detached signature: primary key C68187379B23DE9EFC46651E2C80FF56C6830A0E.

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
# Temporary Apple Clang bootstrap: current Apple SDK XPC headers require Clang.
# Rebuild with Daruma Clang after LLVM #235 is accepted.
BuildRequires:  drm-libtool
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__bzip2}
BuildRequires:  %{__tar}
Provides:       libusb1 = %{version}-%{release}
Provides:       libusb = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native libusb library providing portable USB device access using the
macOS Darwin backend and native IOKit and CoreFoundation frameworks.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
%description devel
Public header, shared-library link, static archive and pkg-config metadata.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and source files from the same build.

%prep
printf '%%s  %%s\n' fea36f34f9156400209595e300840767ab1a385ede1dc7ee893015aea9c6dbaf '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 7e8916e689a399b98df1087cfc48eab33a6bfd8027291c5af00c3fbba90a2cec '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 52b20b8f44c0912fdbd0c7f53c14629b9b72834118dd52ecff3fec671ba50ff3 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libusb-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export CC=/usr/bin/clang CXX=/usr/bin/clang++
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LDFLAGS="-arch arm64"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
test "$(/usr/bin/uname -m)" = arm64
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" \
    --enable-shared --enable-static --enable-examples-build --enable-tests-build
%{__make} -j2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export CC=/usr/bin/clang CXX=/usr/bin/clang++
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libusb-1.0.la"
mkdir -p "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS AUTHORS ChangeLog "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export CC=/usr/bin/clang CXX=/usr/bin/clang++
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} -j2 check
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libusb-1.0.dylib")" = arm64
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libusb-1.0.a")" = arm64
/usr/bin/otool -L "%{buildroot}%{_libdir}/libusb-1.0.dylib"
if /usr/bin/otool -L "%{buildroot}%{_libdir}/libusb-1.0.dylib" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
export PKG_CONFIG_PATH="%{buildroot}%{_libdir}/pkgconfig"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
test "$(%{_bindir}/pkgconf --modversion libusb-1.0)" = "%{version}"

%files
%defattr(-,root,wheel,-)
%{_libdir}/libusb-1.0.[0-9]*.dylib
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/*
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files devel
%defattr(-,root,wheel,-)
%{_libdir}/libusb-1.0.dylib
%{_libdir}/libusb-1.0.a
%{_libdir}/pkgconfig/libusb-1.0.pc
%{_includedir}/libusb-1.0/

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
