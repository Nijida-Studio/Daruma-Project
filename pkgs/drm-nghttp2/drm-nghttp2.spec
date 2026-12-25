# SPEC file for drm-nghttp2
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #259
# https://github.com/Nijida-Studio/Daruma-Project/issues/259

Name:           drm-nghttp2
Version:        1.72.0
Release:        1
Summary:        Native HTTP/2 C library
License:        MIT
URL:            https://nghttp2.org/
Source0:        https://github.com/nghttp2/nghttp2/releases/download/v%{version}/nghttp2-%{version}.tar.xz
Source1:        https://github.com/nghttp2/nghttp2/releases/download/v%{version}/nghttp2-%{version}.tar.xz.asc
Source2:        https://github.com/tatsuhiro-t.gpg#/nghttp2-%{version}-release-key.asc
Source99:       daruma-dsym.sh
# The timebase declarations are already included from mach headers. Avoid
# importing unrelated XPC/Blocks headers via the CoreServices umbrella.
Patch0:         nghttp2-%{version}-munit-darwin-headers.patch
# Official SHA-256 from the release checksums and API; detached release signature
# verified before source staging against publisher primary key
# F4F3B91474D1EB29889BD0EF7E8403D5D673C366 (signing subkey
# 516B622918D15C478AB1EA3A5339A2BE82E07DEC).
# Build only the library: application components need additional native providers.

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
Provides:       libnghttp2 = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native HTTP/2 framing, header compression and session management library.
The optional client and server applications are not included.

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
printf '%%s  %%s\n' 19c0d906518f5bdd83d15a682380c5feada51af719ba80060d0d8b770ee7ef6e '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' f3211cc1eb90e377609342b7d510b474f5010a6f72d9a04f9fa42d008cbf13b9 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 8ff5aa2b967a6414239e0f1b8cba531de18a3cb0c9250a60a2e1259b8221652d '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 140abe632965a0e7bce5ab6e127e1449078f1d2ea894f4b05085f9b7140b7f0d '%{PATCH0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n nghttp2-%{version}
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
export LDFLAGS="-arch arm64"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" \
    --enable-shared --enable-static --enable-lib-only --docdir="%{_defaultdocdir}/packages/%{name}"
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libnghttp2.la"
# Upstream installs app man pages even for --enable-lib-only. Their binaries
# are absent here; ship these pages with the future application packages.
for page in h2load nghttp nghttpd nghttpx; do
    rm -f "%{buildroot}%{_mandir}/man1/$page.1" "%{buildroot}%{_mandir}/man1/$page.1.gz"
done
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
# Both full upstream test executables must be present in the library-only build.
test -x tests/main
test -x tests/failmalloc
cat tests/main.log tests/failmalloc.log
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libnghttp2.dylib")" = arm64
/usr/bin/otool -L "%{buildroot}%{_libdir}/libnghttp2.dylib"
if /usr/bin/otool -L "%{buildroot}%{_libdir}/libnghttp2.dylib" | /usr/bin/sed '1d' | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libnghttp2.a")" = arm64
export PKG_CONFIG_PATH="%{buildroot}%{_libdir}/pkgconfig"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
test "$(%{_bindir}/pkgconf --modversion libnghttp2)" = '%{version}'
cat > daruma-nghttp2-check.c <<'C'
#include <assert.h>
#include <string.h>
#include <nghttp2/nghttp2.h>
int main(void) {
  const nghttp2_info *info = nghttp2_version(0);
  nghttp2_session_callbacks *cb = 0;
  nghttp2_session *session = 0;
  assert(info && strcmp(info->version_str, NGHTTP2_VERSION) == 0);
  assert(nghttp2_session_callbacks_new(&cb) == 0);
  assert(nghttp2_session_client_new(&session, cb, 0) == 0);
  assert(nghttp2_submit_settings(session, NGHTTP2_FLAG_NONE, 0, 0) == 0);
  nghttp2_session_del(session);
  nghttp2_session_callbacks_del(cb);
  return 0;
}
C
$CC -I"%{buildroot}%{_includedir}" daruma-nghttp2-check.c -L"%{buildroot}%{_libdir}" -lnghttp2 -o daruma-nghttp2-check
/usr/bin/otool -L daruma-nghttp2-check | /usr/bin/grep -F '%{_libdir}/libnghttp2.'
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-nghttp2-check
$CC -I"%{buildroot}%{_includedir}" daruma-nghttp2-check.c "%{buildroot}%{_libdir}/libnghttp2.a" -o daruma-nghttp2-check-static
./daruma-nghttp2-check-static

%files
%defattr(-,root,wheel,-)
%{_libdir}/libnghttp2.*.dylib
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.rst
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/nghttp2/
%{_libdir}/libnghttp2.dylib
%{_libdir}/libnghttp2.a
%{_libdir}/pkgconfig/libnghttp2.pc

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
