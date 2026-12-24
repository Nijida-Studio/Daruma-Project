# SPEC file for drm-pcre2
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
# ODTS Task: #143
#   https://github.com/Nijida-Studio/Daruma-Project/issues/143

Name:           drm-pcre2
Version:        10.50
Release:        1
Summary:        Perl-compatible regular expressions with JIT and Unicode support
License:        BSD-3-Clause
URL:            https://www.pcre.org/
Source0:        https://github.com/PCRE2Project/pcre2/releases/download/pcre2-%{version}/pcre2-%{version}.tar.bz2
# Source0 SHA256: 7fab184d17d8f24f52deb4eb3782af7484541913cbc75295c5d292b1cf9e1a1d
Source99:       daruma-dsym.sh

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-zlib
Requires:       drm-bzip2
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__bzip2}
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-bzip2-devel
Provides:       pcre2 = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Perl-compatible regular expressions with JIT and Unicode support for Apple Silicon macOS.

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
echo '7fab184d17d8f24f52deb4eb3782af7484541913cbc75295c5d292b1cf9e1a1d  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n pcre2-%{version}

%build
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CXXFLAGS="$CFLAGS"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir}"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"

./configure --prefix=%{_prefix} --libdir=%{_libdir} --mandir=%{_mandir} --infodir=%{_datadir}/info --enable-pcre2-16 --enable-pcre2-32 --enable-jit --enable-pcre2grep-libz --enable-pcre2grep-libbz2 --disable-static
%{__make} -j6

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_datadir}/info/dir"
install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 LICENCE.md "%{buildroot}%{_defaultlicensedir}/%{name}/"

rm -f "%{buildroot}%{_libdir}"/libpcre2-*.la
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}"
%{__make} -j4 check
"%{buildroot}%{_bindir}/pcre2test" -C
echo abc123 | "%{buildroot}%{_bindir}/pcre2grep" -o '[0-9]+' | grep -Fx 123

%files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/
%{_bindir}/pcre2grep
%{_bindir}/pcre2test
%{_libdir}/libpcre2-*.[0-9]*.dylib
%{_mandir}/man1/*
%{_mandir}/man3/*
%{_datadir}/doc/pcre2/

%files devel
%defattr(-,root,wheel,-)
%{_bindir}/pcre2-config
%{_includedir}/pcre2*.h
%{_libdir}/libpcre2-8.dylib
%{_libdir}/libpcre2-16.dylib
%{_libdir}/libpcre2-32.dylib
%{_libdir}/libpcre2-posix.dylib
%{_libdir}/pkgconfig/libpcre2*.pc

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
