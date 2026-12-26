# SPEC file for drm-ngtcp2
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #282
# https://github.com/Nijida-Studio/Daruma-Project/issues/282

Name:           drm-ngtcp2
Version:        1.27.0
Release:        1
Summary:        Native QUIC transport and OpenSSL crypto libraries
License:        MIT
URL:            https://github.com/ngtcp2/ngtcp2
Source0:        https://github.com/ngtcp2/ngtcp2/releases/download/v%{version}/ngtcp2-%{version}.tar.xz
Source1:        https://github.com/ngtcp2/ngtcp2/releases/download/v%{version}/ngtcp2-%{version}.tar.xz.asc
Source2:        https://github.com/tatsuhiro-t.gpg#/ngtcp2-%{version}-release-key.asc
Source99:       daruma-dsym.sh
# The timebase declarations are already included from mach headers. Avoid
# importing unrelated XPC/Blocks headers via the CoreServices umbrella.
Patch0:         ngtcp2-%{version}-munit-darwin-headers.patch
# Official SHA-256 from the release checksums and API; detached release signature
# verified before source staging against publisher primary key
# F4F3B91474D1EB29889BD0EF7E8403D5D673C366 (signing subkey
# 516B622918D15C478AB1EA3A5339A2BE82E07DEC).
# Native OpenSSL backend; example applications additionally require libev.

Requires:       daruma-skeleton
Requires:       drm-openssl >= 3.5.0
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-openssl-devel >= 3.5.0
BuildRequires:  drm-libtool
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  drm-xz
BuildRequires:  drm-patch
BuildRequires:  %{__tar}
Provides:       libngtcp2 = %{version}-%{release}
Provides:       libngtcp2_crypto_ossl = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native QUIC transport library and native OpenSSL QUIC crypto adapter.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}

Requires:       drm-openssl-devel >= 3.5.0

%description devel
Public headers, shared-library link, static archive and pkg-config metadata.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' 47a45831928b84f6829834326820b25ecc5728a4971dd1b0cbd7dd4aed99c4d7 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 81d0772a2f332eb1b9a56a1e9ae9121b9b900e158c66cb47befeb5eed81c17cc '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 8ff5aa2b967a6414239e0f1b8cba531de18a3cb0c9250a60a2e1259b8221652d '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 140abe632965a0e7bce5ab6e127e1449078f1d2ea894f4b05085f9b7140b7f0d '%{PATCH0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n ngtcp2-%{version}
%patch -P0 -p1

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CXXFLAGS="$CFLAGS"
# GCC does not search the pkgconf default include directory automatically.
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" \
    --enable-shared --enable-static --enable-lib-only --with-openssl --enable-cryptotest --docdir="%{_defaultdocdir}/packages/%{name}"
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libngtcp2.la" "%{buildroot}%{_libdir}/libngtcp2_crypto_ossl.la"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README.rst NEWS AUTHORS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 check
test -x tests/main
test -x crypto/ossl/cryptotest
cat tests/main.log crypto/ossl/cryptotest.log
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libngtcp2.dylib")" = arm64
/usr/bin/otool -L "%{buildroot}%{_libdir}/libngtcp2.dylib"
if /usr/bin/otool -L "%{buildroot}%{_libdir}/libngtcp2.dylib" | /usr/bin/sed '1d' | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libngtcp2.a")" = arm64
export PKG_CONFIG_PATH="%{buildroot}%{_libdir}/pkgconfig"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
test "$(%{_bindir}/pkgconf --modversion libngtcp2)" = '%{version}'
test "$(%{_bindir}/pkgconf --modversion libngtcp2_crypto_ossl)" = '%{version}'
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libngtcp2_crypto_ossl.dylib")" = arm64
/usr/bin/otool -L "%{buildroot}%{_libdir}/libngtcp2_crypto_ossl.dylib"
cat > daruma-ngtcp2-check.c <<'C'
#include <assert.h>
#include <string.h>
#include <ngtcp2/ngtcp2.h>
#include <ngtcp2/version.h>
#include <ngtcp2/ngtcp2_crypto_ossl.h>
int main(void) {
  const ngtcp2_info *info = ngtcp2_version(0);
  assert(info && strcmp(info->version_str, NGTCP2_VERSION) == 0);
  assert(ngtcp2_version(NGTCP2_VERSION_NUM) == info);
  assert(ngtcp2_crypto_ossl_init() == 0);
  ngtcp2_crypto_ossl_free();
  return 0;
}
C
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-ngtcp2-check.c -L"%{buildroot}%{_libdir}" -lngtcp2_crypto_ossl -lngtcp2 -o daruma-ngtcp2-check
/usr/bin/otool -L daruma-ngtcp2-check | /usr/bin/grep -F '%{_libdir}/libngtcp2.'
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-ngtcp2-check
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-ngtcp2-check.c "%{buildroot}%{_libdir}/libngtcp2_crypto_ossl.a" "%{buildroot}%{_libdir}/libngtcp2.a" $(%{_bindir}/pkgconf --static --libs openssl) -o daruma-ngtcp2-check-static
./daruma-ngtcp2-check-static

%files
%defattr(-,root,wheel,-)
%{_libdir}/libngtcp2.*.dylib
%{_libdir}/libngtcp2_crypto_ossl.*.dylib
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.rst
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/ngtcp2/
%{_libdir}/libngtcp2.dylib
%{_libdir}/libngtcp2.a
%{_libdir}/pkgconfig/libngtcp2.pc
%{_libdir}/libngtcp2_crypto_ossl.dylib
%{_libdir}/libngtcp2_crypto_ossl.a
%{_libdir}/pkgconfig/libngtcp2_crypto_ossl.pc

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
