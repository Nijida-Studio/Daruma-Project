# SPEC file for drm-libxml2
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #174 (libxslt prerequisite)
Name:           drm-libxml2
Version:        2.15.4
Release:        1
Summary:        Native XML parsing library and command-line tools
License:        MIT
URL:            https://gitlab.gnome.org/GNOME/libxml2
Source0:        https://download.gnome.org/sources/libxml2/2.15/libxml2-%{version}.tar.xz
Source1:        https://download.gnome.org/sources/libxml2/2.15/libxml2-%{version}.sha256sum
# Upstream's runxmlconf.c names this exact official W3C archive.
Source2:        https://www.w3.org/XML/Test/xmlts20080827.tar.gz#/libxml2-%{version}-xmlts20080827.tar.gz
Source99:       daruma-dsym.sh
Requires:       daruma-skeleton
Requires:       drm-libiconv
Requires:       drm-zlib
Requires:       drm-readline
Requires:       drm-ncurses
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-readline-devel
BuildRequires:  drm-ncurses-devel
BuildRequires:  drm-gawk
BuildRequires:  drm-libtool
BuildRequires:  drm-pkgconf
BuildRequires:  drm-xz
BuildRequires:  drm-gzip
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       libxml2 = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native XML and HTML parsing, validation, XPath, catalogs, serialization and
command-line tools, using Daruma iconv, zlib, and readline.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-libiconv-devel
Requires:       drm-zlib-devel

%description devel
Public C headers, static library, shared-library development link, CMake and
pkg-config metadata and upstream generated API reference.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build.

%prep
printf '%%s  %%s\n' 98087fd181d9070724f3fbc65c7377db03038eb92bd882374daff44940138821 '%{SOURCE0}' | %{_bindir}/sha256sum -c -
grep -Fx '98087fd181d9070724f3fbc65c7377db03038eb92bd882374daff44940138821  libxml2-%{version}.tar.xz' '%{SOURCE1}'
printf '%%s  %%s\n' 96151685cec997e1f9f3387e3626d61e6284d4d6e66e0e440c209286c03e9cc7 '%{SOURCE2}' | %{_bindir}/sha256sum -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | %{_bindir}/sha256sum -c -
%setup -q -n libxml2-%{version}
%{__tar} -xf '%{SOURCE2}'
test -f xmlconf/xmlconf.xml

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
# Python bindings and rebuilt API docs need native Python/Doxygen/xsltproc.
# The release supplies generated documentation and all base C modules.
./configure --prefix="%{_prefix}" --bindir="%{_bindir}" --libdir="%{_libdir}" \
    --includedir="%{_includedir}" --datadir="%{_datadir}" --mandir="%{_mandir}" \
    --sysconfdir="%{_sysconfdir}" --enable-shared --enable-static \
    --without-python --without-docs --with-iconv="%{_prefix}" --with-zlib="%{_prefix}" \
    --with-readline="%{_prefix}" --with-history --with-legacy
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libxml2.la"
install -d "%{buildroot}%{_mandir}/man1" "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 doc/xml2-config.1 dist-doc/xmllint.1 dist-doc/xmlcatalog.1 "%{buildroot}%{_mandir}/man1/"
install -m 0644 README.md NEWS dist-doc/xmllint.html dist-doc/xmlcatalog.html "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
cp -R dist-doc/html "%{buildroot}%{_defaultdocdir}/packages/%{name}/api"
install -m 0644 Copyright "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 check > daruma-upstream-check.log 2>&1 || { cat daruma-upstream-check.log; exit 1; }
cat daruma-upstream-check.log
for b in "%{buildroot}%{_bindir}/xmllint" "%{buildroot}%{_bindir}/xmlcatalog" "%{buildroot}%{_libdir}/"libxml2*.dylib; do
    test "$(/usr/bin/lipo -archs "$b")" = arm64
    /usr/bin/otool -L "$b"
    if /usr/bin/otool -L "$b" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/|/usr/lib/libxml2'; then exit 1; fi
done
/usr/bin/otool -L "%{buildroot}%{_libdir}/libxml2.dylib" | grep -F '%{_libdir}/libz.'
/usr/bin/otool -L "%{buildroot}%{_libdir}/libxml2.dylib" | grep -F '%{_libdir}/libiconv.'
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libxml2.a")" = arm64
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig:%{_libdir}/pkgconfig"
test "$(pkgconf --modversion libxml-2.0)" = '%{version}'
cat > daruma-check.c <<'C'
#include <assert.h>
#include <string.h>
#include <libxml/parser.h>
#include <libxml/tree.h>
#include <libxml/xpath.h>
int main(void) {
    const char *input="<root><item>native</item></root>";
    xmlDocPtr d=xmlReadMemory(input,(int)strlen(input),0,0,XML_PARSE_NONET);
    assert(d);
    xmlXPathContextPtr c=xmlXPathNewContext(d);
    xmlXPathObjectPtr o=xmlXPathEvalExpression(BAD_CAST "string(/root/item)", c);
    assert(o && !strcmp((char *)o->stringval,"native"));
    xmlXPathFreeObject(o); xmlXPathFreeContext(c); xmlFreeDoc(d);
    return 0;
}
C
$CC -I"%{buildroot}%{_includedir}/libxml2" -I"%{_includedir}" daruma-check.c -L"%{buildroot}%{_libdir}" -lxml2 -o daruma-check
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-check
flags="$(pkgconf --static --libs libxml-2.0)"
printf '%%s\n' "$flags"
$CC -I"%{buildroot}%{_includedir}/libxml2" -I"%{_includedir}" daruma-check.c "%{buildroot}%{_libdir}/libxml2.a" $(printf '%%s\n' "$flags" | /usr/bin/sed 's/-lxml2//g') -o daruma-check-static
./daruma-check-static

%files
%defattr(-,root,wheel,-)
%{_bindir}/xmllint
%{_bindir}/xmlcatalog
%{_libdir}/libxml2.[0-9]*.dylib
%{_mandir}/man1/xmllint.1*
%{_mandir}/man1/xmlcatalog.1*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/xmllint.html
%doc %{_defaultdocdir}/packages/%{name}/xmlcatalog.html
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/Copyright

%files devel
%defattr(-,root,wheel,-)
%{_bindir}/xml2-config
%{_includedir}/libxml2/
%{_libdir}/libxml2.dylib
%{_libdir}/libxml2.a
%{_libdir}/pkgconfig/libxml-2.0.pc
%{_libdir}/cmake/libxml2/
%{_mandir}/man1/xml2-config.1*
%{_defaultdocdir}/packages/%{name}/api/

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
