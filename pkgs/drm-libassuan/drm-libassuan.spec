# SPEC file for drm-libassuan
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #254
# https://github.com/Nijida-Studio/Daruma-Project/issues/254

Name:           drm-libassuan
Version:        3.0.2
Release:        1
Summary:        Native Assuan IPC library for GnuPG components
License:        LGPL-2.1-or-later AND GPL-3.0-or-later
URL:            https://gnupg.org/software/libassuan/
Source0:        https://gnupg.org/ftp/gcrypt/libassuan/libassuan-%{version}.tar.bz2
Source1:        https://gnupg.org/ftp/gcrypt/libassuan/libassuan-%{version}.tar.bz2.sig
Source2:        https://gnupg.org/signature_key.asc#/libassuan-%{version}-gnupg-release-keys.asc
Source99:       daruma-dsym.sh
# Source0 is verified against the published SHA-256 and both detached
# upstream signatures (fingerprints 6DAA6E64A76D2840571B4902528897B826403ADA
# and AC8E115BF73E2D8D47FA9908E98E9B2D19C6C8BD) before source staging.

Requires:       daruma-skeleton
Requires:       drm-libgpg-error >= 1.17
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libgpg-error-devel >= 1.17
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-libtool
BuildRequires:  drm-texinfo
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__bzip2}
BuildRequires:  %{__tar}
Provides:       libassuan = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native library implementing the Assuan inter-process communication protocol
used by GnuPG components.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-libgpg-error-devel >= 1.17

%description devel
Public C header, static and shared-library link, build metadata and manual.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' d2931cdad266e633510f9970e1a2f346055e351bb19f9b78912475b8074c36f6 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 5aa3c5cea6f42bcb96be9e1dd922b33ccb05e2f0565e93674e85ddcf8cd78e86 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 6f57d0e17fefd2238bd037aebf03efa960641629dd61dd9d47f122a829f6e375 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libassuan-%{version}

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
export GPGRT_CONFIG="%{_bindir}/gpgrt-config"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
%{_bindir}/pkgconf --atleast-version=1.17 gpg-error
%{_bindir}/pkgconf --modversion gpg-error
./configure --prefix="%{_prefix}" --bindir="%{_bindir}" --libdir="%{_libdir}" \
    --includedir="%{_includedir}" --datadir="%{_datadir}" --infodir="%{_datadir}/info" \
    --enable-shared --enable-static --enable-doc
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libassuan.la" "%{buildroot}%{_datadir}/info/dir"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS AUTHORS THANKS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING COPYING.LIB "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
# Preserve upstream test semantics; isolate temporary IPC/socket data.
export TMPDIR="$(/usr/bin/mktemp -d /tmp/assuan-check.XXXXXX)"
trap 'rm -rf "$TMPDIR"' EXIT
export GNUPGHOME="$TMPDIR/gnupg"
mkdir -m 0700 "$GNUPGHOME"
%{__make} -j1 check > daruma-upstream-check.log 2>&1 || { cat daruma-upstream-check.log; exit 1; }
cat daruma-upstream-check.log
for test in version pipeconnect fdpassing fdpassing-socket.sh; do
    grep -Fx "PASS: $test" daruma-upstream-check.log
done
if grep -E '^FAIL:|^SKIP:|^ERROR:' daruma-upstream-check.log; then exit 1; fi
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libassuan.dylib")" = arm64
/usr/bin/otool -L "%{buildroot}%{_libdir}/libassuan.dylib"
/usr/bin/otool -L "%{buildroot}%{_libdir}/libassuan.dylib" | grep -F '%{_libdir}/libgpg-error.'
if /usr/bin/otool -L "%{buildroot}%{_libdir}/libassuan.dylib" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libassuan.a")" = arm64
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig:%{_libdir}/pkgconfig"
test "$(%{_bindir}/pkgconf --modversion libassuan)" = '%{version}'
cat > daruma-assuan-check.c <<'C'
#include <assert.h>
#include <assuan.h>
int main(void) {
  assuan_context_t ctx = 0;
  assert(assuan_check_version("3.0.2") != 0);
  assert(assuan_new(&ctx) == 0);
  assert(ctx != 0);
  assuan_release(ctx);
  return 0;
}
C
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-assuan-check.c -L"%{buildroot}%{_libdir}" $(%{_bindir}/pkgconf --libs libassuan) -o daruma-assuan-check
/usr/bin/otool -L daruma-assuan-check | grep -F '%{_libdir}/libassuan.'
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-assuan-check
# libgpg-error currently omits its static NLS dependencies from Libs.private;
# explicitly link the verified Daruma static library and its native dependencies.
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-assuan-check.c "%{buildroot}%{_libdir}/libassuan.a" "%{_libdir}/libgpg-error.a" -L"%{_libdir}" -lintl -liconv -o daruma-assuan-check-static
./daruma-assuan-check-static

%files
%defattr(-,root,wheel,-)
%{_libdir}/libassuan.*.dylib
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%doc %{_defaultdocdir}/packages/%{name}/THANKS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
%license %{_defaultlicensedir}/%{name}/COPYING.LIB

%files devel
%defattr(-,root,wheel,-)
%{_bindir}/libassuan-config
%{_includedir}/assuan.h
%{_libdir}/libassuan.dylib
%{_libdir}/libassuan.a
%{_libdir}/pkgconfig/libassuan.pc
%{_datadir}/aclocal/libassuan.m4
%{_datadir}/info/assuan.info*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
