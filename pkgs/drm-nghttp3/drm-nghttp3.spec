# SPEC file for drm-nghttp3
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #281
# https://github.com/Nijida-Studio/Daruma-Project/issues/281

Name:           drm-nghttp3
Version:        1.20.0
Release:        1
Summary:        Native HTTP/3 C library
License:        MIT
URL:            https://github.com/ngtcp2/nghttp3
Source0:        https://github.com/ngtcp2/nghttp3/releases/download/v%{version}/nghttp3-%{version}.tar.xz
Source1:        https://github.com/ngtcp2/nghttp3/releases/download/v%{version}/nghttp3-%{version}.tar.xz.asc
Source2:        https://github.com/tatsuhiro-t.gpg#/nghttp3-%{version}-release-key.asc
Source99:       daruma-dsym.sh
# The timebase declarations are already included from mach headers. Avoid
# importing unrelated XPC/Blocks headers via the CoreServices umbrella.
Patch0:         nghttp3-%{version}-munit-darwin-headers.patch
# Official SHA-256 from the release checksums and API; detached release signature
# verified before source staging against publisher primary key
# F4F3B91474D1EB29889BD0EF7E8403D5D673C366 (signing subkey
# 516B622918D15C478AB1EA3A5339A2BE82E07DEC).
# Build upstream examples as well as the library and tests.

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libtool
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  drm-xz
BuildRequires:  drm-patch
BuildRequires:  %{__tar}
Provides:       libnghttp3 = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native HTTP/3 framing and QPACK header compression library.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}

%description devel
Public headers, shared-library link, static archive and pkg-config metadata.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' f1a1e398cf4351e9f9949165cb8e5051888762e1c69dc0b0d47deb348d1d7864 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 16fe676a5f674826280c89339a1e76a991a35b7972ded3d6a9c59dec1c52acb0 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 8ff5aa2b967a6414239e0f1b8cba531de18a3cb0c9250a60a2e1259b8221652d '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 140abe632965a0e7bce5ab6e127e1449078f1d2ea894f4b05085f9b7140b7f0d '%{PATCH0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n nghttp3-%{version}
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
export LDFLAGS="-arch arm64"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" \
    --enable-shared --enable-static --docdir="%{_defaultdocdir}/packages/%{name}"
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libnghttp3.la"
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
test -x examples/qpack
cat tests/main.log
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libnghttp3.dylib")" = arm64
/usr/bin/otool -L "%{buildroot}%{_libdir}/libnghttp3.dylib"
if /usr/bin/otool -L "%{buildroot}%{_libdir}/libnghttp3.dylib" | /usr/bin/sed '1d' | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libnghttp3.a")" = arm64
export PKG_CONFIG_PATH="%{buildroot}%{_libdir}/pkgconfig"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
test "$(%{_bindir}/pkgconf --modversion libnghttp3)" = '%{version}'
cat > daruma-nghttp3-check.c <<'C'
#include <assert.h>
#include <string.h>
#include <nghttp3/nghttp3.h>
#include <nghttp3/version.h>
int main(void) {
  const nghttp3_info *info = nghttp3_version(0);
  assert(info && strcmp(info->version_str, NGHTTP3_VERSION) == 0);
  assert(nghttp3_version(NGHTTP3_VERSION_NUM) == info);
  return 0;
}
C
$CC -I"%{buildroot}%{_includedir}" daruma-nghttp3-check.c -L"%{buildroot}%{_libdir}" -lnghttp3 -o daruma-nghttp3-check
/usr/bin/otool -L daruma-nghttp3-check | /usr/bin/grep -F '%{_libdir}/libnghttp3.'
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-nghttp3-check
$CC -I"%{buildroot}%{_includedir}" daruma-nghttp3-check.c "%{buildroot}%{_libdir}/libnghttp3.a" -o daruma-nghttp3-check-static
./daruma-nghttp3-check-static

%files
%defattr(-,root,wheel,-)
%{_libdir}/libnghttp3.*.dylib
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.rst
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/nghttp3/
%{_libdir}/libnghttp3.dylib
%{_libdir}/libnghttp3.a
%{_libdir}/pkgconfig/libnghttp3.pc

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
