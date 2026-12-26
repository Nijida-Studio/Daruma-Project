# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #293
Name:           drm-libidn
Version:        1.44
Release:        1
Summary:        GNU Stringprep, SASLprep and legacy IDNA2003 library
License:        (LGPL-3.0-or-later OR GPL-2.0-or-later) AND GPL-3.0-or-later AND GFDL-1.3-or-later
URL:            https://www.gnu.org/software/libidn/
Source0:        https://ftp.gnu.org/gnu/libidn/libidn-%{version}.tar.gz
Source1:        https://ftp.gnu.org/gnu/libidn/libidn-%{version}.tar.gz.sig
Source2:        josefsson-gnu-release-key.asc
Source99:       daruma-dsym.sh
# Historical release signatures valid at publication; official GNU keyring.
# Primary B1D2BD1375BECB784CF4F8C4D73CF638C53C06BE.
Requires:       daruma-skeleton
Requires:       drm-libiconv
Requires:       drm-gettext
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-pkgconf
BuildRequires:  drm-libtool
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-texinfo
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       libidn = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
GNU Stringprep, SASLprep and legacy IDNA2003 library. Native arm64 macOS package.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-gettext-devel
Requires:       drm-libiconv-devel
%description devel
Public headers, shared-library development link, static archive and pkg-config metadata.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and source files from the same build.

%prep
printf '%%s  %%s\n' 499608bab3a65650a0ea52888c13a8deebe3f71408e319acd9ec52e02eb13959 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 12229b5b010d74ec96b29f988ea1fc39baa0484f853356b105ed3e4794cdd286 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 28365b542516dd6c6cc6838b72ed04a4e111b40e02028eb3b34d920f9f70879c '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libidn-%{version}
/usr/bin/sed -i '' 's/^Libs.private: @LTLIBICONV@$/Libs.private: @LTLIBICONV@ @LTLIBINTL@/' lib/libidn.pc.in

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
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" --mandir="%{_mandir}" --enable-shared --enable-static --enable-nls --disable-rpath --with-libiconv-prefix="%{_prefix}" --with-libintl-prefix="%{_prefix}"
%{__make} -j2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libidn.la" "%{buildroot}%{_datadir}/info/dir"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS AUTHORS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING COPYINGv2 COPYING.LESSERv2 COPYING.LESSERv3 "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j2 check > daruma-upstream-check.log 2>&1 || { cat daruma-upstream-check.log; exit 1; }
cat daruma-upstream-check.log
for f in "%{buildroot}%{_libdir}/"libidn*.dylib; do
    test "$(/usr/bin/lipo -archs "$f")" = arm64
    /usr/bin/otool -L "$f"
    if /usr/bin/otool -L "$f" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
done
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libidn.a")" = arm64
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig:%{_libdir}/pkgconfig"
test "$(pkgconf --modversion libidn)" = '%{version}'
cat > daruma-check.c <<'C'
#include <assert.h>
#include <string.h>
#include <stringprep.h>
int main(void) {
  char text[64] = "test";
  assert(stringprep_check_version("1.44"));
  assert(stringprep(text, sizeof(text), 0, stringprep_saslprep) == STRINGPREP_OK);
  assert(!strcmp(text, "test"));
  return 0;
}
C
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-check.c -L"%{buildroot}%{_libdir}" -lidn -o daruma-check
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-check
flags="$(pkgconf --static --libs libidn)"
printf '%%s\n' "$flags"
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-check.c "%{buildroot}%{_libdir}/libidn.a" $(printf '%%s\n' "$flags" | /usr/bin/sed 's/-lidn//g') -o daruma-check-static
./daruma-check-static

%files
%defattr(-,root,wheel,-)
%{_libdir}/libidn.[0-9]*.dylib
%{_bindir}/idn
%{_mandir}/man1/idn.1*
%{_datadir}/info/libidn.info*
%{_datadir}/info/libidn-components.png*
%{_datadir}/locale/*/LC_MESSAGES/libidn.mo
%{_datadir}/emacs/site-lisp/idna.el
%{_datadir}/emacs/site-lisp/punycode.el
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
%license %{_defaultlicensedir}/%{name}/COPYINGv2
%license %{_defaultlicensedir}/%{name}/COPYING.LESSERv2
%license %{_defaultlicensedir}/%{name}/COPYING.LESSERv3

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/idn-free.h
%{_includedir}/idn-int.h
%{_includedir}/idna.h
%{_includedir}/pr29.h
%{_includedir}/punycode.h
%{_includedir}/stringprep.h
%{_includedir}/tld.h
%{_mandir}/man3/*.3*
%{_libdir}/libidn.dylib
%{_libdir}/libidn.a
%{_libdir}/pkgconfig/libidn.pc

%files debug
%defattr(-,root,wheel,-)
%{debug_path}

