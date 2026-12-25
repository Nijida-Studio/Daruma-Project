# SPEC file for drm-libidn2
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #260
# https://github.com/Nijida-Studio/Daruma-Project/issues/260

Name:           drm-libidn2
Version:        2.3.8
Release:        1
Summary:        Native IDNA2008 and TR46 internationalized domain library
License:        (LGPL-3.0-or-later OR GPL-2.0-or-later) AND GPL-3.0-or-later AND Unicode-DFS-2016
URL:            https://www.gnu.org/software/libidn/#libidn2
Source0:        https://ftp.gnu.org/gnu/libidn/libidn2-%{version}.tar.gz
Source1:        https://ftp.gnu.org/gnu/libidn/libidn2-%{version}.tar.gz.sig
# Release key exported from the official GNU keyring.
# Signature valid at publication date; signer expired after publication.
Source2:        libidn2-%{version}-gnu-release-key.asc
Source99:       daruma-dsym.sh

Requires:       daruma-skeleton
Requires:       drm-libunistring
Requires:       drm-gettext
Requires:       drm-libiconv
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libunistring-devel
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-gawk
BuildRequires:  drm-libtool
BuildRequires:  drm-texinfo
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       libidn2 = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
IDNA2008 and Unicode TR46 internationalized domain name conversion library
and command-line interface using the native Daruma Libunistring library.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-libunistring-devel
Requires:       drm-libiconv-devel
Requires:       drm-gettext-devel

%description devel
Public C headers, static library, shared-library development link, C API
documentation and pkg-config metadata.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' f557911bf6171621e1f72ff35f5b1825bb35b52ed45325dcdee931e5d3c0787a '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 268ad6787ed902fba2154bcd64347269af6c4298bdeed8d7db59df7b65fd31f2 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 28365b542516dd6c6cc6838b72ed04a4e111b40e02028eb3b34d920f9f70879c '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libidn2-%{version}
# Native gettext is linked by the library; export its configure-derived
# private flags as well, so static consumers do not rely on implicit linkage.
/usr/bin/sed -i '' 's/^Libs.private: @LTLIBICONV@ @LTLIBUNISTRING@$/Libs.private: @LTLIBICONV@ @LTLIBUNISTRING@ @LTLIBINTL@/' libidn2.pc.in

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
./configure --prefix="%{_prefix}" --bindir="%{_bindir}" --libdir="%{_libdir}" \
    --includedir="%{_includedir}" --datadir="%{_datadir}" --mandir="%{_mandir}" \
    --infodir="%{_datadir}/info" --sysconfdir="%{_sysconfdir}" \
    --enable-shared --enable-static --enable-nls --disable-rpath \
    --with-libunistring-prefix="%{_prefix}" --with-libiconv-prefix="%{_prefix}" \
    --with-libintl-prefix="%{_prefix}"
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libidn2.la" "%{buildroot}%{_datadir}/info/dir"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README README.md NEWS AUTHORS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING COPYINGv2 COPYING.LESSERv3 COPYING.unicode "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 check > daruma-upstream-check.log 2>&1 || { cat daruma-upstream-check.log; exit 1; }
cat daruma-upstream-check.log
for binary in "%{buildroot}%{_bindir}/idn2" "%{buildroot}%{_libdir}/"libidn2*.dylib; do
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    /usr/bin/otool -L "$binary"
    if /usr/bin/otool -L "$binary" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
done
/usr/bin/otool -L "%{buildroot}%{_libdir}/libidn2.dylib" | grep -F '%{_libdir}/libunistring.'
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libidn2.a")" = arm64
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig:%{_libdir}/pkgconfig"
export PKG_CONFIG_SYSROOT_DIR="%{buildroot}"
test "$(pkgconf --modversion libidn2)" = '%{version}'
cat > daruma-check.c <<'C'
#include <assert.h>
#include <string.h>
#include <idn2.h>
int main(void) {
  uint8_t *ascii = 0;
  char *unicode = 0;
  assert(idn2_check_version("2.3.8"));
  assert(idn2_lookup_u8((const uint8_t *)"bücher.example", &ascii, 0) == IDN2_OK);
  assert(!strcmp((char *)ascii, "xn--bcher-kva.example"));
  assert(idn2_to_unicode_8z8z((const char *)ascii, &unicode, 0) == IDN2_OK);
  assert(!strcmp(unicode, "bücher.example"));
  assert(idn2_strerror(IDN2_INVALID_FLAGS));
  idn2_free(ascii);
  idn2_free(unicode);
  return 0;
}
C
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-check.c -L"%{buildroot}%{_libdir}" -lidn2 -o daruma-check
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-check
unset PKG_CONFIG_SYSROOT_DIR
flags="$(pkgconf --static --libs libidn2)"
printf '%%s\n' "$flags"
if printf '%%s\n' "$flags" | grep -Eq '(^| )-R'; then exit 1; fi
printf '%%s\n' "$flags" | grep -F -- -lintl
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-check.c "%{buildroot}%{_libdir}/libidn2.a" $(printf '%%s\n' "$flags" | /usr/bin/sed 's/-lidn2//g') -o daruma-check-static
./daruma-check-static

%files
%defattr(-,root,wheel,-)
%{_bindir}/idn2
%{_libdir}/libidn2.[0-9]*.dylib
%{_mandir}/man1/idn2.1*
%{_datadir}/info/libidn2.info*
%{_datadir}/locale/*/LC_MESSAGES/libidn2.mo
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/README.md
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
%license %{_defaultlicensedir}/%{name}/COPYINGv2
%license %{_defaultlicensedir}/%{name}/COPYING.LESSERv3
%license %{_defaultlicensedir}/%{name}/COPYING.unicode

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/idn2.h
%{_libdir}/libidn2.dylib
%{_libdir}/libidn2.a
%{_libdir}/pkgconfig/libidn2.pc
%{_mandir}/man3/idn2*
%{_datadir}/gtk-doc/html/libidn2/

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
