# SPEC file for drm-nettle
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #334
Name:           drm-nettle
Version:        4.0
Release:        1
Summary:        Native Nettle and Hogweed cryptographic libraries
License:        LGPL-3.0-or-later OR GPL-2.0-or-later
URL:            https://www.lysator.liu.se/~nisse/nettle/
Source0:        https://ftp.gnu.org/gnu/nettle/nettle-%{version}.tar.gz
Source1:        https://ftp.gnu.org/gnu/nettle/nettle-%{version}.tar.gz.sig
Source2:        https://www.lysator.liu.se/~nisse/archive/distribution-key.gpg#/nettle-%{version}-release-key.gpg
Source99:       daruma-dsym.sh
Patch0:         nettle-darwin-shell-library-path.patch
# Verified upstream signature: 343C2FF0FBEE5EC2EDBEF399F3599FF828C67298.
Requires:       daruma-skeleton
Requires:       drm-gmp
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-gmp-devel
BuildRequires:  drm-m4
BuildRequires:  drm-texinfo
BuildRequires:  drm-pkgconf
BuildRequires:  drm-openssl-devel
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}
Provides:       nettle = %{version}-%{release}
Provides:       hogweed = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}
%description
Nettle and Hogweed native shared libraries using Daruma GMP for public-key
arithmetic and the upstream arm64 assembly implementation.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-gmp-devel
%description devel
Public headers, static libraries, shared library links and pkg-config files.

%package tools
Summary:        Command-line utilities supplied by Nettle
Requires:       %{name} = %{version}-%{release}
%description tools
Upstream Nettle utilities.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       %{name}-tools = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and source files from the same build.

%prep
printf '%%s  %%s\n' 3addbc00da01846b232fb3bc453538ea5468da43033f21bb345cb1e9073f5094 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' b617851da180b7a7ee8cdb34e4a9269eaa9ba3c3cfc69a64d0cbcfd0ae42a4d5 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 1235812a12ce07515303f9ebb138225e4021342832c1465040fee2e849524888 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 27960eb0cf42ea0953b0372423484baea3fabdb865aefc8af2ba00d381bd2213 '%{PATCH0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n nettle-%{version}
%patch -P0 -p1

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
test "$(/usr/bin/uname -m)" = arm64
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" --infodir="%{_infodir}" \
    --enable-shared --enable-static --enable-fat
%{__make} -j2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_infodir}/dir"
mkdir -p "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS AUTHORS nettle.html nettle.pdf "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING.LESSERv3 COPYINGv2 COPYINGv3 "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} -j2 check
for l in nettle hogweed; do
  test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/lib$l.dylib")" = arm64
  test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/lib$l.a")" = arm64
  /usr/bin/otool -L "%{buildroot}%{_libdir}/lib$l.dylib"
  if /usr/bin/otool -L "%{buildroot}%{_libdir}/lib$l.dylib" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
done
/usr/bin/otool -L "%{buildroot}%{_libdir}/libhogweed.dylib" | grep -F "%{_libdir}/libgmp."
export PKG_CONFIG_PATH="%{buildroot}%{_libdir}/pkgconfig"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
test "$(%{_bindir}/pkgconf --modversion nettle)" = "%{version}"
test "$(%{_bindir}/pkgconf --modversion hogweed)" = "%{version}"

%files
%defattr(-,root,wheel,-)
%{_libdir}/libnettle.[0-9]*.dylib
%{_libdir}/libhogweed.[0-9]*.dylib
%{_infodir}/nettle.info*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/*
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING*

%files devel
%defattr(-,root,wheel,-)
%{_libdir}/libnettle.dylib
%{_libdir}/libhogweed.dylib
%{_libdir}/libnettle.a
%{_libdir}/libhogweed.a
%{_libdir}/pkgconfig/nettle.pc
%{_libdir}/pkgconfig/hogweed.pc
%{_includedir}/nettle/

%files tools
%defattr(-,root,wheel,-)
%{_bindir}/sexp-conv
%{_bindir}/nettle-hash
%{_bindir}/nettle-pbkdf2
%{_bindir}/nettle-lfib-stream
%{_bindir}/pkcs1-conv

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
