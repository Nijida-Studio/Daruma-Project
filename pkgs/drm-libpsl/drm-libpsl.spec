# SPEC file for drm-libpsl
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #268
# https://github.com/Nijida-Studio/Daruma-Project/issues/268

Name:           drm-libpsl
Version:        0.23.3
Release:        1
Summary:        Native public suffix list library and data
License:        MIT AND BSD-3-Clause AND MPL-2.0
URL:            https://github.com/rockdaboot/libpsl
Source0:        https://github.com/rockdaboot/libpsl/releases/download/%{version}/libpsl-%{version}.tar.gz
Source1:        https://github.com/rockdaboot/libpsl/releases/download/%{version}/libpsl-%{version}.tar.gz.sig
# Renewed maintainer public key from official GitHub profile; fingerprint
# 1CB27DBC98614B2D5841646D08302DB6A2670428 also pinned by GNU keyring.
Source2:        libpsl-%{version}-release-key.asc
# Exact MPL license of the signed release's pinned publicsuffix/list revision.
Source3:        https://raw.githubusercontent.com/publicsuffix/list/e1b8015c3b2f0f4f8c18659c2480fc1a22c07b20/LICENSE#/libpsl-%{version}-psl-LICENSE
Source99:       daruma-dsym.sh

Requires:       daruma-skeleton
Requires:       drm-libidn2 >= 2.3.8
Requires:       drm-libunistring
Requires:       drm-libiconv
Requires:       drm-gettext
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libidn2-devel >= 2.3.8
BuildRequires:  drm-libunistring-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-gawk
BuildRequires:  drm-libtool
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       libpsl = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Public Suffix List C library with built-in public suffix data, native IDNA
conversion using Daruma Libidn2 and Libunistring, a local command-line utility,
and the signed upstream release's matching text and DAFSA data snapshots.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-libidn2-devel >= 2.3.8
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
printf '%%s  %%s\n' 93941f85a1e7bd593fa94f299233cb5dfc91cd144fd9a78a6ceb75001c5b03be '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' d5c096dc9e580f2bac1394fa4f6ce4bd18762e1ca9e60cb0f074f9c1a907ab8d '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 11cf514b05d957c2439af6deab3255066560a2ce690ee854b9b96053d88367ad '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 66a3107d5ad6a058aab753eaac2047ccb2ed0e39465dd0fe5844da3e300d5172 '%{SOURCE3}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libpsl-%{version}
# Signed release pins publicsuffix/list e1b8015c3b2f0f4f8c18659c2480fc1a22c07b20.
# Text, tests and derived artifacts are verified separately.
printf '%%s  %%s\n' fe6adc7fb8014f57d28d69b18d0aa3e581efb432544922e12131a5d4a87bd954 list/public_suffix_list.dat | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 61a3a502cf471d1a919d5e43c10e910023b0c4230e1db506f8e2ff0b47d2234e list/tests/tests.txt | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 785da667aa0f0f859b6ca3f10466884e0060ebfd1a1e84d1ea1cd966c6aeca93 src/suffixes_dafsa.h | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 6b1a4c4997453e0a7f28d32d7e6a170cd5f17304a6951e23f1b29e80bfa7f467 tests/psl.dafsa | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' afe6a4c11d141a68c46194fcbfc5da1ecba7954060843654846f585d622d2a04 tests/psl_ascii.dafsa | /usr/bin/shasum -a 256 -c -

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
# The signed tarball has generated PSL data; prohibit unmanaged Python builds.
export PYTHON=/usr/bin/false
./configure --prefix="%{_prefix}" --bindir="%{_bindir}" --libdir="%{_libdir}" \
    --includedir="%{_includedir}" --datadir="%{_datadir}" --mandir="%{_mandir}" \
    --sysconfdir="%{_sysconfdir}" --enable-shared --enable-static --disable-rpath \
    --enable-runtime=libidn2 --enable-builtin --enable-nls \
    --with-libunistring-prefix="%{_prefix}" --with-libiconv-prefix="%{_prefix}" \
    --with-libintl-prefix="%{_prefix}" \
    --with-psl-distfile="%{_datadir}/publicsuffix/public_suffix_list.dat"
%{__make} -j1 PYTHON=/usr/bin/false

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 install DESTDIR="%{buildroot}" PYTHON=/usr/bin/false
rm -f "%{buildroot}%{_libdir}/libpsl.la"
# Optional Python generator and its manual are deferred until native Python.
rm -f "%{buildroot}%{_bindir}/psl-make-dafsa" "%{buildroot}%{_mandir}/man1/psl-make-dafsa.1"
/usr/bin/install -d "%{buildroot}%{_datadir}/publicsuffix" "%{buildroot}%{_mandir}/man3" \
    "%{buildroot}%{_datadir}/gtk-doc/html/libpsl" "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 list/public_suffix_list.dat "%{buildroot}%{_datadir}/publicsuffix/"
/usr/bin/install -m 0644 tests/psl.dafsa "%{buildroot}%{_datadir}/publicsuffix/public_suffix_list.dafsa"
/usr/bin/install -m 0644 tests/psl_ascii.dafsa "%{buildroot}%{_datadir}/publicsuffix/public_suffix_list_ascii.dafsa"
# Retain the shipped API docs without requiring GTK-Doc or xsltproc.
/usr/bin/install -m 0644 docs/libpsl/libpsl.3 "%{buildroot}%{_mandir}/man3/"
/usr/bin/install -m 0644 docs/libpsl/html/* "%{buildroot}%{_datadir}/gtk-doc/html/libpsl/"
/usr/bin/install -m 0644 README.md NEWS AUTHORS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING LICENSE src/LICENSE.chromium "%{buildroot}%{_defaultlicensedir}/%{name}/"
/usr/bin/install -m 0644 '%{SOURCE3}' "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE.psl"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 check PYTHON=/usr/bin/false > daruma-upstream-check.log 2>&1 || { cat daruma-upstream-check.log; exit 1; }
cat daruma-upstream-check.log
for binary in "%{buildroot}%{_bindir}/psl" "%{buildroot}%{_libdir}/"libpsl*.dylib; do
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    /usr/bin/otool -L "$binary"
    if /usr/bin/otool -L "$binary" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
done
/usr/bin/otool -L "%{buildroot}%{_libdir}/libpsl.dylib" | grep -F '%{_libdir}/libidn2.'
/usr/bin/otool -L "%{buildroot}%{_libdir}/libpsl.dylib" | grep -F '%{_libdir}/libunistring.'
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libpsl.a")" = arm64
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig:%{_libdir}/pkgconfig"
test "$(pkgconf --modversion libpsl)" = '%{version}'
cat > daruma-check.c <<'C'
#include <assert.h>
#include <string.h>
#include <libpsl.h>
int main(int argc, char **argv) {
  assert(argc == 4);
  const psl_ctx_t *b = psl_builtin();
  assert(b);
  assert(!strcmp(psl_get_version(),"0.23.3 (+libidn2/2.3.8)"));
  assert(!strcmp(psl_builtin_sha1sum(),"ecd73e513368ee32a1d0c8b3efac6c838fa02540"));
  assert(!strcmp(psl_dist_filename(),"/usr/local/share/publicsuffix/public_suffix_list.dat"));
  assert(psl_is_public_suffix(b,"co.uk"));
  assert(!psl_is_public_suffix(b,"example.co.uk"));
  assert(!strcmp(psl_registrable_domain(b,"www.example.co.uk"),"example.co.uk"));
  assert(psl_is_public_suffix(b,"xn--p1ai"));
  for (int i=1;i<argc;i++) {
    psl_ctx_t *f = psl_load_file(argv[i]);
    assert(f && psl_is_public_suffix(f,"co.uk") && psl_is_public_suffix(f,"xn--p1ai"));
    psl_free(f);
  }
  return 0;
}
C
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-check.c -L"%{buildroot}%{_libdir}" -lpsl -o daruma-check
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-check "%{buildroot}%{_datadir}/publicsuffix/public_suffix_list.dat" "%{buildroot}%{_datadir}/publicsuffix/public_suffix_list.dafsa" "%{buildroot}%{_datadir}/publicsuffix/public_suffix_list_ascii.dafsa"
flags="$(pkgconf --static --libs libpsl)"
printf '%%s\n' "$flags"
if printf '%%s\n' "$flags" | grep -Eq '(^| )-R'; then exit 1; fi
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-check.c "%{buildroot}%{_libdir}/libpsl.a" $(printf '%%s\n' "$flags" | /usr/bin/sed 's/-lpsl//g') -o daruma-check-static
./daruma-check-static "%{buildroot}%{_datadir}/publicsuffix/public_suffix_list.dat" "%{buildroot}%{_datadir}/publicsuffix/public_suffix_list.dafsa" "%{buildroot}%{_datadir}/publicsuffix/public_suffix_list_ascii.dafsa"

%files
%defattr(-,root,wheel,-)
%{_bindir}/psl
%{_libdir}/libpsl.[0-9]*.dylib
%{_mandir}/man1/psl.1*
%{_datadir}/publicsuffix/
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
%license %{_defaultlicensedir}/%{name}/LICENSE
%license %{_defaultlicensedir}/%{name}/LICENSE.chromium
%license %{_defaultlicensedir}/%{name}/LICENSE.psl

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/libpsl.h
%{_libdir}/libpsl.dylib
%{_libdir}/libpsl.a
%{_libdir}/pkgconfig/libpsl.pc
%{_mandir}/man3/libpsl.3*
%{_datadir}/gtk-doc/html/libpsl/

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
