# SPEC file for drm-libgcrypt
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #253
# https://github.com/Nijida-Studio/Daruma-Project/issues/253

Name:           drm-libgcrypt
Version:        1.12.5
Release:        1
Summary:        Native general purpose cryptographic library
License:        LGPL-2.1-or-later AND GPL-2.0-or-later
URL:            https://gnupg.org/related_software/libgcrypt/
Source0:        https://gnupg.org/ftp/gcrypt/libgcrypt/libgcrypt-%{version}.tar.bz2
Source1:        https://gnupg.org/ftp/gcrypt/libgcrypt/libgcrypt-%{version}.tar.bz2.sig
Source2:        https://gnupg.org/signature_key.asc#/libgcrypt-%{version}-gnupg-release-keys.asc
Source99:       daruma-dsym.sh

Requires:       daruma-skeleton
Requires:       drm-libgpg-error >= 1.62
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libgpg-error-devel >= 1.62
BuildRequires:  drm-gawk
BuildRequires:  drm-libtool
BuildRequires:  drm-texinfo
BuildRequires:  drm-pkgconf
BuildRequires:  drm-bzip2
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       libgcrypt = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
General purpose cryptographic library with native arm64 implementations and
runtime detection of available hardware acceleration.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-libgpg-error-devel >= 1.62

%description devel
Public C headers, static library, shared-library development link and build metadata.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' e44f3071bd66b6b06b7982af42bef28001984f7ea240f9fa74b575202686cbdd '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' f4f812b19e022222a5d79f26b9b81ca4a60de67d436d84a72b7f5154b27db022 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 6f57d0e17fefd2238bd037aebf03efa960641629dd61dd9d47f122a829f6e375 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libgcrypt-%{version}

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
export CCASFLAGS="-g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
./configure --prefix="%{_prefix}" --bindir="%{_bindir}" --libdir="%{_libdir}" \
    --includedir="%{_includedir}" --datadir="%{_datadir}" --mandir="%{_mandir}" \
    --infodir="%{_datadir}/info" --sysconfdir="%{_sysconfdir}" \
    --enable-shared --enable-static --with-libgpg-error-prefix="%{_prefix}"
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libgcrypt.la" "%{buildroot}%{_datadir}/info/dir"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS AUTHORS THANKS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING COPYING.LIB LICENSES "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"
# Configure uses symlinks for these compiled C sources; retain the exact
# mapped alias paths as regular files in the debug source package.
for alias in mpi/mpih-lshift.c mpi/mpih-rshift.c; do
    test -L "$alias"
    /usr/bin/install -m 0644 "$alias" "%{buildroot}%{debug_path}/source/$alias"
done

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export GNUPGHOME="$PWD/daruma-check-gpg"
mkdir -m 0700 "$GNUPGHOME"
%{__make} -j1 check > daruma-upstream-check.log 2>&1 || { cat daruma-upstream-check.log; exit 1; }
cat daruma-upstream-check.log
for binary in "%{buildroot}%{_bindir}/dumpsexp" "%{buildroot}%{_bindir}/hmac256" "%{buildroot}%{_bindir}/mpicalc" "%{buildroot}%{_libdir}/"libgcrypt*.dylib; do
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    /usr/bin/otool -L "$binary"
    if /usr/bin/otool -L "$binary" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
done
/usr/bin/otool -L "%{buildroot}%{_libdir}/libgcrypt.dylib" | grep -F '%{_libdir}/libgpg-error.'
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libgcrypt.a")" = arm64
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig:%{_libdir}/pkgconfig"
export PKG_CONFIG_SYSROOT_DIR="%{buildroot}"
test "$(pkgconf --modversion libgcrypt)" = '%{version}'
cat > daruma-check.c <<'C'
#include <assert.h>
#include <string.h>
#include <gcrypt.h>
int main(void) {
  unsigned char digest[32];
  static const unsigned char expected[32] = {0xba,0x78,0x16,0xbf,0x8f,0x01,0xcf,0xea,0x41,0x41,0x40,0xde,0x5d,0xae,0x22,0x23,0xb0,0x03,0x61,0xa3,0x96,0x17,0x7a,0x9c,0xb4,0x10,0xff,0x61,0xf2,0x00,0x15,0xad};
  assert(gcry_check_version("1.12.5"));
  gcry_md_hash_buffer(GCRY_MD_SHA256,digest,"abc",3);
  assert(!memcmp(digest,expected,32));
  return 0;
}
C
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-check.c -L"%{buildroot}%{_libdir}" -lgcrypt -o daruma-check
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-check
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-check.c "%{buildroot}%{_libdir}/libgcrypt.a" -L"%{_libdir}" -lgpg-error -o daruma-check-static
./daruma-check-static

%files
%defattr(-,root,wheel,-)
%{_bindir}/dumpsexp
%{_bindir}/hmac256
%{_bindir}/mpicalc
%{_libdir}/libgcrypt.[0-9]*.dylib
%{_mandir}/man1/hmac256.1*
%{_datadir}/info/gcrypt.info*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%doc %{_defaultdocdir}/packages/%{name}/THANKS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
%license %{_defaultlicensedir}/%{name}/COPYING.LIB
%license %{_defaultlicensedir}/%{name}/LICENSES

%files devel
%defattr(-,root,wheel,-)
%{_bindir}/libgcrypt-config
%{_includedir}/gcrypt.h
%{_libdir}/libgcrypt.dylib
%{_libdir}/libgcrypt.a
%{_libdir}/pkgconfig/libgcrypt.pc
%{_datadir}/aclocal/libgcrypt.m4

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
