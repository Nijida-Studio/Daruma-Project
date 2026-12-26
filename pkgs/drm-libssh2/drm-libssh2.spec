# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #285
Name:           drm-libssh2
Version:        1.11.1
Release:        1
Summary:        Native SSH2 client library
License:        BSD-3-Clause
URL:            https://libssh2.org/
Source0:        https://libssh2.org/download/libssh2-%{version}.tar.xz
Source1:        https://libssh2.org/download/libssh2-%{version}.tar.xz.asc
Source2:        libssh2-%{version}-release-key.asc
Source99:       daruma-dsym.sh
# Archive and signature match the official website and GitHub release.
# Pinned Daniel Stenberg fingerprint 27EDEAF22F3ABCEB50DB9A125CC908FDB71E12C2.
Requires:       daruma-skeleton
Requires:       drm-openssl >= 3.5.0
Requires:       drm-zlib
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-openssl-devel >= 3.5.0
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-pkgconf
BuildRequires:  drm-libtool
BuildRequires:  drm-xz
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       libssh2 = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native SSH2 client library with OpenSSL cryptography and zlib compression.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-openssl-devel >= 3.5.0
Requires:       drm-zlib-devel
%description devel
Public headers, shared-library link, static archive, documentation and pkg-config metadata.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' 9954cb54c4f548198a7cbebad248bdc87dd64bd26185708a294b2b50771e3769 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' d6a9bee57bc64ee0a1dc6156092072195264d936953b17454154e077c74934f7 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 455e3414d175f0c6efb425c4cd149ba767dedc49ec2e7385eb6f291e45f427b9 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libssh2-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir}"
test "$(/usr/bin/uname -m)" = arm64
# Integration requiring a server with upstream fixture credentials is deferred to an isolated test environment; no host sshd or Docker daemon.
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" \
    --enable-shared --enable-static --disable-rpath --with-crypto=openssl --with-libssl-prefix="%{_prefix}" --with-libz --with-libz-prefix="%{_prefix}" \
    --disable-docker-tests --disable-sshd-tests --docdir="%{_defaultdocdir}/packages/%{name}"
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libssh2.la"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README.md NEWS RELEASE-NOTES docs/AUTHORS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 check
cat tests/test_simple.log tests/mansyntax.sh.log
# Package-only local ABI smoke; no network or authentication attempted.
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libssh2.dylib")" = arm64
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libssh2.a")" = arm64
/usr/bin/otool -L "%{buildroot}%{_libdir}/libssh2.dylib"
/usr/bin/otool -L "%{buildroot}%{_libdir}/libssh2.dylib" | /usr/bin/grep -F '%{_libdir}/libcrypto.3.dylib'
/usr/bin/otool -L "%{buildroot}%{_libdir}/libssh2.dylib" | /usr/bin/grep -F '%{_libdir}/libz.1.dylib'
if /usr/bin/otool -L "%{buildroot}%{_libdir}/libssh2.dylib" | /usr/bin/sed '1d' | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
export PKG_CONFIG_PATH="%{buildroot}%{_libdir}/pkgconfig"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
test "$(%{_bindir}/pkgconf --modversion libssh2)" = '%{version}'
cat > daruma-libssh2-check.c <<'C'
#include <assert.h>
#include <string.h>
#include <libssh2.h>
int main(void) {
  assert(libssh2_init(0) == 0);
  assert(strcmp(libssh2_version(0), LIBSSH2_VERSION) == 0);
  libssh2_exit();
  return 0;
}
C
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-libssh2-check.c -L"%{buildroot}%{_libdir}" -lssh2 -o daruma-libssh2-check
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-libssh2-check
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-libssh2-check.c $(%{_bindir}/pkgconf --static --libs libssh2 | /usr/bin/sed "s|-lssh2|%{buildroot}%{_libdir}/libssh2.a|") -o daruma-libssh2-check-static
./daruma-libssh2-check-static

%files
%defattr(-,root,wheel,-)
%{_libdir}/libssh2.*.dylib
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/*
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/libssh2*.h
%{_libdir}/libssh2.dylib
%{_libdir}/libssh2.a
%{_libdir}/pkgconfig/libssh2.pc
%{_mandir}/man3/libssh2*.3*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
