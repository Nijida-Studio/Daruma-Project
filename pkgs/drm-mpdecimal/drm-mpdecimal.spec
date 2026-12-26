# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# ODTS Task: #320
# https://github.com/Nijida-Studio/Daruma-Project/issues/320

Name:           drm-mpdecimal
Version:        4.0.1
Release:        1
Summary:        Native arbitrary precision decimal arithmetic libraries
License:        BSD-2-Clause
URL:            https://www.bytereef.org/mpdecimal/
Source0:        https://www.bytereef.org/software/mpdecimal/releases/mpdecimal-%{version}.tar.gz
# SHA256 published by https://www.bytereef.org/mpdecimal/download.html
Source1:        https://speleotrove.com/decimal/dectest.zip#/mpdecimal-dectest-2.62.zip
# SHA256 of upstream's separately distributed, ICU-licensed test vectors.
Source99:       daruma-dsym-gnu.sh

Requires:       daruma-skeleton
Requires:       drm-gcc >= 16.2.0
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Provides:       mpdecimal = %{version}-%{release}
Provides:       libmpdec = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native C and C++ correctly rounded decimal floating point arithmetic for
Daruma on Apple Silicon. The C library provides the native Python decimal
backend and is independently usable by other applications.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Provides:       mpdecimal-devel = %{version}-%{release}
Provides:       libmpdec-devel = %{version}-%{release}
%description devel
Headers, static libraries, shared library links, pkg-config metadata and
reference manual pages for the C and C++ decimal arithmetic interfaces.

%package debug
Summary:        Matching Mach-O symbols and sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Debug symbols and mapped C/C++ source files for the exact build.

%prep
printf '%%s  %%s\n' 96d33abb4bb0070c7be0fed4246cd38416188325f820468214471938545b1ac8 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' b70a224cd52e82b7a8150aedac5efa2d0cb3941696fd829bdbe674f9f65c3926 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
%setup -q -n mpdecimal-%{version}
# Supply the original official arithmetic cases to the upstream test harness
# before invocation, without its implicit network fetch or any test edits.
mkdir -p tests/testdata
/usr/local/bin/bsdtar -xf '%{SOURCE1}' -C tests/testdata
test -f tests/testdata/add.decTest

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LDXXFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CXXFLAGS="$CFLAGS"
export LDFLAGS="-arch arm64" LDXXFLAGS="-arch arm64"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" --mandir="%{_mandir}" --docdir="%{_defaultdocdir}/packages/%{name}" --enable-cxx --enable-static --enable-shared --enable-pc --enable-doc
# Upstream's native AArch64 choice is 64-bit limbs with __uint128_t.
grep -E '(^|[[:space:]])-DCONFIG_64([[:space:]]|$)' libmpdec/Makefile
grep -E '(^|[[:space:]])-DHAVE_UINT128_T([[:space:]]|$)' libmpdec/Makefile
%{__make} -j2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
/usr/bin/install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 doc/COPYRIGHT.txt "%{buildroot}%{_defaultlicensedir}/%{name}/COPYRIGHT.txt"
/usr/bin/install -m 0644 README.txt "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j2 check
%{__make} -j2 check_alloc

for name in mpdec mpdec++; do
  binary="%{buildroot}%{_libdir}/lib${name}.4.0.1.dylib"
  test "$(/usr/bin/lipo -archs "$binary")" = arm64
  /usr/bin/codesign --verify --strict "$binary"
  /usr/bin/otool -D "$binary" | grep -Fx "%{_libdir}/lib${name}.4.dylib"
  /usr/bin/otool -L "$binary"
  if /usr/bin/otool -L "$binary" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
  test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/lib${name}.a")" = arm64
done
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig"
export PKG_CONFIG_SYSROOT_DIR="%{buildroot}"
for name in libmpdec libmpdec++; do test "$(%{_bindir}/pkgconf --modversion "$name")" = '%{version}'; done
cat > daruma-mpdec-check.c <<'C'
#include <assert.h>
#include <string.h>
#include <mpdecimal.h>
int main(void) {
  mpd_context_t ctx;
  uint32_t status = 0;
  mpd_defaultcontext(&ctx);
  mpd_t *a = mpd_qnew(), *b = mpd_qnew(), *c = mpd_qnew();
  assert(a && b && c);
  mpd_qset_string(a, "0.1", &ctx, &status);
  mpd_qset_string(b, "0.2", &ctx, &status);
  mpd_qadd(c, a, b, &ctx, &status);
  char *result = mpd_to_sci(c, 1);
  assert(status == 0 && result && strcmp(result, "0.3") == 0);
  mpd_free(result);
  mpd_del(a); mpd_del(b); mpd_del(c);
  return 0;
}
C
cat > daruma-mpdec-check.cc <<'CXX'
#include <cassert>
#include <decimal.hh>
int main() {
  using decimal::Decimal;
  assert(Decimal("0.1") + Decimal("0.2") == Decimal("0.3"));
  assert(Decimal("12.5") * Decimal("8") == Decimal("100"));
  return 0;
}
CXX
$CC $(%{_bindir}/pkgconf --cflags libmpdec) daruma-mpdec-check.c $(%{_bindir}/pkgconf --libs libmpdec) -o daruma-c-shared
$CXX $(%{_bindir}/pkgconf --cflags libmpdec++) daruma-mpdec-check.cc $(%{_bindir}/pkgconf --libs libmpdec++) -o daruma-cxx-shared
/usr/bin/otool -L daruma-c-shared | grep -F '%{_libdir}/libmpdec.4.dylib'
/usr/bin/otool -L daruma-cxx-shared | grep -F '%{_libdir}/libmpdec++.4.dylib'
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-c-shared
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-cxx-shared
$CC $(%{_bindir}/pkgconf --cflags libmpdec) daruma-mpdec-check.c "%{buildroot}%{_libdir}/libmpdec.a" -lm -o daruma-c-static
$CXX $(%{_bindir}/pkgconf --cflags libmpdec++) daruma-mpdec-check.cc "%{buildroot}%{_libdir}/libmpdec++.a" "%{buildroot}%{_libdir}/libmpdec.a" -lm -pthread -o daruma-cxx-static
./daruma-c-static
./daruma-cxx-static

%files
%defattr(-,root,wheel,-)
%{_libdir}/libmpdec.4*.dylib
%{_libdir}/libmpdec++.4*.dylib
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/COPYRIGHT.txt
%doc %{_defaultdocdir}/packages/%{name}/README.txt
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYRIGHT.txt

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/mpdecimal.h
%{_includedir}/decimal.hh
%{_libdir}/libmpdec.dylib
%{_libdir}/libmpdec++.dylib
%{_libdir}/libmpdec.a
%{_libdir}/libmpdec++.a
%{_libdir}/pkgconfig/libmpdec.pc
%{_libdir}/pkgconfig/libmpdec++.pc
%{_mandir}/man3/mpdecimal.3*
%{_mandir}/man3/libmpdec.3*
%{_mandir}/man3/libmpdec++.3*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
