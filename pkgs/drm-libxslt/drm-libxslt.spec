# SPEC file for drm-libxslt
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #174
Name:           drm-libxslt
Version:        1.1.45
Release:        1
Summary:        Native XSLT and EXSLT libraries and xsltproc
License:        MIT
URL:            https://gitlab.gnome.org/GNOME/libxslt
Source0:        https://download.gnome.org/sources/libxslt/1.1/libxslt-%{version}.tar.xz
Source1:        https://download.gnome.org/sources/libxslt/1.1/libxslt-%{version}.sha256sum
Source99:       daruma-dsym.sh
Requires:       daruma-skeleton
Requires:       drm-libxml2 >= 2.15.1
Requires:       drm-libgcrypt
Requires:       drm-libgpg-error
Requires:       drm-zlib
Requires:       drm-libiconv
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libxml2-devel >= 2.15.1
BuildRequires:  drm-libgcrypt-devel
BuildRequires:  drm-libgpg-error-devel
BuildRequires:  drm-gawk
BuildRequires:  drm-libtool
BuildRequires:  drm-pkgconf
BuildRequires:  drm-xz
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       libxslt = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native XSLT 1.0 and EXSLT libraries (including cryptographic extensions),
the xsltproc command-line tool, profiler, debugger and loadable plugin
support, using the Daruma libxml2 and libgcrypt providers.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-libxml2-devel >= 2.15.1
Requires:       drm-libgcrypt-devel
Requires:       drm-libgpg-error-devel

%description devel
Public C headers, static libraries, shared library development links,
pkg-config and CMake metadata and upstream generated API reference.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build.

%prep
printf '%%s  %%s\n' 9acfe68419c4d06a45c550321b3212762d92f41465062ca4ea19e632ee5d216e '%{SOURCE0}' | %{_bindir}/sha256sum -c -
grep -Fx '9acfe68419c4d06a45c550321b3212762d92f41465062ca4ea19e632ee5d216e  libxslt-%{version}.tar.xz' '%{SOURCE1}'
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | %{_bindir}/sha256sum -c -
%setup -q -n libxslt-%{version}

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
# Released generated documentation is bundled; never invoke host xsltproc.
# Python bindings are deferred pending the native Python #171 package.
XSLTPROC=false ./configure --prefix="%{_prefix}" --bindir="%{_bindir}" --libdir="%{_libdir}" \
    --includedir="%{_includedir}" --datadir="%{_datadir}" --mandir="%{_mandir}" \
    --docdir="%{_defaultdocdir}/packages/%{name}" --sysconfdir="%{_sysconfdir}" \
    --enable-shared --enable-static --without-python --with-crypto --with-debug \
    --with-debugger --with-profiler --with-plugins --with-libxml-prefix="%{_prefix}"
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libxslt.la" "%{buildroot}%{_libdir}/libexslt.la"
install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 README.md NEWS FEATURES "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
install -m 0644 Copyright "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 check > daruma-upstream-check.log 2>&1 || { cat daruma-upstream-check.log; exit 1; }
cat daruma-upstream-check.log
for f in "%{buildroot}%{_bindir}/xsltproc" "%{buildroot}%{_libdir}"/libxslt.*.dylib "%{buildroot}%{_libdir}"/libexslt.*.dylib; do
    test "$(/usr/bin/lipo -archs "$f")" = arm64
    /usr/bin/otool -L "$f"
    /usr/bin/codesign --verify --strict "$f"
    if /usr/bin/otool -L "$f" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/|/usr/lib/lib(xml2|xslt|exslt|gcrypt)'; then exit 1; fi
done
/usr/bin/otool -L "%{buildroot}%{_libdir}/libxslt.dylib" | grep -F '%{_libdir}/libxml2.'
/usr/bin/otool -L "%{buildroot}%{_libdir}/libexslt.dylib" | grep -F '%{_libdir}/libgcrypt.'
for f in "%{buildroot}%{_libdir}/libxslt.a" "%{buildroot}%{_libdir}/libexslt.a"; do
    test "$(/usr/bin/lipo -archs "$f")" = arm64
done
cat > daruma-local.xml <<'XML'
<root><item>native</item></root>
XML
cat > daruma-local.xsl <<'XML'
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:math="http://exslt.org/math" xmlns:crypto="http://exslt.org/crypto">
<xsl:output method="text"/>
<xsl:template match="/"><xsl:value-of select="root/item"/>:<xsl:value-of select="math:sqrt(81)"/>:<xsl:value-of select="crypto:sha1('abc')"/></xsl:template>
</xsl:stylesheet>
XML
export DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}"
test "$("%{buildroot}%{_bindir}/xsltproc" --nonet daruma-local.xsl daruma-local.xml)" = "native:9:a9993e364706816aba3e25717850c26c9cd0d89d"
"%{buildroot}%{_bindir}/xsltproc" --version
unset DYLD_LIBRARY_PATH
cat > daruma-check.c <<'C'
#include <assert.h>
#include <string.h>
#include <libxml/parser.h>
#include <libxslt/xsltutils.h>
#include <libxslt/transform.h>
#include <libexslt/exslt.h>
int main(void) {
    const char *want="native:9:a9993e364706816aba3e25717850c26c9cd0d89d";
    exsltRegisterAll();
    xsltStylesheetPtr s=xsltParseStylesheetFile(BAD_CAST "daruma-local.xsl");
    assert(s);
    xmlDocPtr d=xmlReadFile("daruma-local.xml",0,XML_PARSE_NONET);
    assert(d);
    xmlDocPtr r=xsltApplyStylesheet(s,d,0);
    assert(r);
    xmlChar *out=0; int len=0;
    assert(xsltSaveResultToString(&out,&len,r,s)>=0);
    assert(len==(int)strlen(want) && !strcmp((char *)out,want));
    xmlFree(out); xmlFreeDoc(r); xmlFreeDoc(d); xsltFreeStylesheet(s); xsltCleanupGlobals(); xmlCleanupParser();
    return 0;
}
C
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig:%{_libdir}/pkgconfig"
test "$(pkgconf --modversion libxslt)" = '%{version}'
test "$(pkgconf --modversion libexslt)" = "0.8.25"
$CC -I"%{buildroot}%{_includedir}" $(pkgconf --cflags libexslt) daruma-check.c -L"%{buildroot}%{_libdir}" -lexslt -lxslt $(pkgconf --libs libxml-2.0) -o daruma-check
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-check
flags="$(pkgconf --static --libs libexslt libxslt)"
printf '%%s\n' "$flags"
$CC -I"%{buildroot}%{_includedir}" $(pkgconf --cflags libexslt) daruma-check.c "%{buildroot}%{_libdir}/libexslt.a" "%{buildroot}%{_libdir}/libxslt.a" $(printf '%%s\n' "$flags" | /usr/bin/sed 's/-lexslt//g;s/-lxslt//g') -o daruma-check-static
./daruma-check-static

%files
%defattr(-,root,wheel,-)
%{_bindir}/xsltproc
%{_libdir}/libxslt.[0-9]*.dylib
%{_libdir}/libexslt.[0-9]*.dylib
%dir %{_libdir}/libxslt-plugins
%{_mandir}/man1/xsltproc.1*
%{_mandir}/man3/libxslt.3*
%{_mandir}/man3/libexslt.3*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/FEATURES
%doc %{_defaultdocdir}/packages/%{name}/xsltproc.html
%doc %{_defaultdocdir}/packages/%{name}/tutorial/
%doc %{_defaultdocdir}/packages/%{name}/tutorial2/
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/Copyright

%files devel
%defattr(-,root,wheel,-)
%{_bindir}/xslt-config
%{_includedir}/libxslt/
%{_includedir}/libexslt/
%{_libdir}/libxslt.dylib
%{_libdir}/libexslt.dylib
%{_libdir}/libxslt.a
%{_libdir}/libexslt.a
%{_libdir}/xsltConf.sh
%{_libdir}/pkgconfig/libxslt.pc
%{_libdir}/pkgconfig/libexslt.pc
%{_libdir}/cmake/libxslt/
%{_datadir}/gtk-doc/html/libxslt/
%{_datadir}/gtk-doc/html/libexslt/

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
