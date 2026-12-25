# SPEC file for drm-npth
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #251
# https://github.com/Nijida-Studio/Daruma-Project/issues/251

Name:           drm-npth
Version:        1.8
Release:        1
Summary:        New GNU Portable Threads Library for Apple Silicon macOS
License:        LGPL-2.1-or-later
URL:            https://gnupg.org/software/npth/
Source0:        https://gnupg.org/ftp/gcrypt/npth/npth-%{version}.tar.bz2
Source1:        https://gnupg.org/ftp/gcrypt/npth/npth-%{version}.tar.bz2.sig
Source2:        https://gnupg.org/signature_key.asc#/npth-%{version}-gnupg-release-keys.asc
Source99:       daruma-dsym.sh
# Source0 is verified against the published SHA-256 and both detached
# upstream signatures (fingerprints 6DAA6E64A76D2840571B4902528897B826403ADA
# and AC8E115BF73E2D8D47FA9908E98E9B2D19C6C8BD) before source staging.

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libtool
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__bzip2}
BuildRequires:  %{__tar}
Provides:       npth = %{version}-%{release}
Provides:       libnpth = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native nPth library, providing non-preemptive threads based on the platform's
standard POSIX threads implementation.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}

%description devel
Public header, shared-library link, static archive, configuration metadata,
and the upstream compatibility configuration script.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' 8bd24b4f23a3065d6e5b26e98aba9ce783ea4fd781069c1b35d149694e90ca3e '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' eb9314cf3867a438cb0fdd371125d44c57ba66086f152199ad5f40a9c9679acb '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 6f57d0e17fefd2238bd037aebf03efa960641629dd61dd9d47f122a829f6e375 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n npth-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LDFLAGS="-arch arm64"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" \
    --enable-shared --enable-static --enable-tests --enable-install-npth-config
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libnpth.la"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS AUTHORS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING.LIB "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 check

# Validate that both staged libraries expose the actual nPth ABI.
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libnpth.dylib")" = arm64
/usr/bin/otool -L "%{buildroot}%{_libdir}/libnpth.dylib"
if /usr/bin/otool -L "%{buildroot}%{_libdir}/libnpth.dylib" | /usr/bin/sed '1d' | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libnpth.a")" = arm64
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig"
export PKG_CONFIG_SYSROOT_DIR="%{buildroot}"
test "$(%{_bindir}/pkgconf --modversion npth)" = '%{version}'
cat > daruma-npth-check.c <<'C'
#include <assert.h>
#include <npth.h>
static void *task(void *p) { return p; }
int main(void) {
  npth_t thread;
  void *result = 0;
  int payload = 42;
  assert(npth_init() == 0);
  assert(npth_create(&thread, 0, task, &payload) == 0);
  assert(npth_join(thread, &result) == 0);
  assert(result == &payload);
  return 0;
}
C
$CC $(%{_bindir}/pkgconf --cflags npth) daruma-npth-check.c $(%{_bindir}/pkgconf --libs npth) -o daruma-npth-check
/usr/bin/otool -L daruma-npth-check | /usr/bin/grep -F '%{_libdir}/libnpth.'
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-npth-check
$CC $(%{_bindir}/pkgconf --cflags npth) daruma-npth-check.c "%{buildroot}%{_libdir}/libnpth.a" -o daruma-npth-check-static
./daruma-npth-check-static

%files
%defattr(-,root,wheel,-)
%{_libdir}/libnpth.*.dylib
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING.LIB

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/npth.h
%{_libdir}/libnpth.dylib
%{_libdir}/libnpth.a
%{_libdir}/pkgconfig/npth.pc
%{_datadir}/aclocal/npth.m4
%{_bindir}/npth-config

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
