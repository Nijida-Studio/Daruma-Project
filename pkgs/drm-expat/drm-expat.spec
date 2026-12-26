# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #322
Name:           drm-expat
Version:        2.11.0
Release:        1
Summary:        Native streaming XML library and well-formedness utility
License:        MIT
URL:            https://libexpat.github.io/
Source0:        https://github.com/libexpat/libexpat/releases/download/R_2_11_0/expat-%{version}.tar.xz
# SHA256 from official GitHub release asset digest
Source99:       daruma-dsym.sh
Requires:       daruma-skeleton
Requires:       daruma-base-system
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-pkgconf
BuildRequires:  drm-xz
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       expat = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native Expat streaming XML library and xmlwf utility for Apple Silicon.

%package devel
Summary:        Headers and native development libraries for %{name}
Requires:       %{name} = %{version}-%{release}
%description devel
Headers, static library and development metadata.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYMs and sources.

%prep
printf '%%s  %%s\n' 61e7614b602201c28a189dafee78f5bceaee192bbde46a930752ff09cf5542fa '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n expat-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CXXFLAGS="$CFLAGS"
# Link the small GCC runtime statically to avoid requiring the compiler merely
# to execute xmlwf. The Expat library itself needs only libSystem.
export LDFLAGS="-arch arm64 -static-libgcc"
./configure --prefix="%{_prefix}" --bindir="%{_bindir}" --libdir="%{_libdir}" --includedir="%{_includedir}" --mandir="%{_mandir}" --enable-shared --enable-static --with-arc4random-buf --without-docbook
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libexpat.la"
install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 README.md Changes doc/reference.html doc/style.css doc/ok.min.css "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
mv "%{buildroot}%{_defaultdocdir}/expat/AUTHORS" "%{buildroot}%{_defaultdocdir}/expat/changelog" "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
rmdir "%{buildroot}%{_defaultdocdir}/expat"
install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
# Run unchanged upstream functional examples (well-formed local fixture).
# The monolithic upstream runtests executable has no test-case selector; its
# broader regression coverage is not claimed here.
cat > daruma-example.xml <<'XML'
<catalog><item id="one">Daruma</item><item id="two"/></catalog>
XML
./examples/elements < daruma-example.xml > daruma-elements.out
./examples/outline < daruma-example.xml > daruma-outline.out
printf 'catalog\n\titem\n\titem\n' > daruma-elements.expected
cmp daruma-elements.expected daruma-elements.out
grep -Fx "  item id='one'" daruma-outline.out
grep -Fx "  item id='two'" daruma-outline.out
printf '<!DOCTYPE catalog [<!ELEMENT catalog (item*)><!ELEMENT item (#PCDATA)>]><catalog><item>Daruma</item></catalog>\n' > daruma-declarations.xml
./examples/element_declarations < daruma-declarations.xml > daruma-declarations.out
grep -Fx 'Element "catalog":' daruma-declarations.out
grep -Fx 'Element "item":' daruma-declarations.out
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" "%{buildroot}%{_bindir}/xmlwf" daruma-example.xml
cat > daruma-expat-check.c <<'C'
#include <assert.h>
#include <expat.h>
#include <string.h>
static unsigned count=0;
static void XMLCALL start(void *data, const XML_Char *name, const XML_Char **atts) {
  (void)data; (void)atts;
  if(count==0) assert(strcmp(name,"catalog")==0);
  else assert(strcmp(name,"item")==0);
  ++count;
}
int main(void) {
  static const char xml[]="<catalog><item id=\"one\">Daruma</item><item id=\"two\"/></catalog>";
  XML_Expat_Version v=XML_ExpatVersionInfo();
  assert(v.major==2 && v.minor==11 && v.micro==0);
  XML_Parser p=XML_ParserCreate(NULL); assert(p);
  XML_SetStartElementHandler(p,start);
  assert(XML_Parse(p,xml,sizeof(xml)-1,XML_TRUE)==XML_STATUS_OK);
  assert(count==3); XML_ParserFree(p); return 0;
}
C
$CC -I"%{buildroot}%{_includedir}" daruma-expat-check.c -L"%{buildroot}%{_libdir}" -lexpat -o daruma-expat-shared
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-expat-shared
$CC -I"%{buildroot}%{_includedir}" daruma-expat-check.c "%{buildroot}%{_libdir}/libexpat.a" -o daruma-expat-static
./daruma-expat-static
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig" PKG_CONFIG_SYSROOT_DIR="%{buildroot}"
test "$(%{_bindir}/pkgconf --modversion expat)" = '%{version}'
for f in "%{buildroot}%{_bindir}/xmlwf" "%{buildroot}%{_libdir}/"libexpat.*.*.dylib; do
 test "$(/usr/bin/lipo -archs "$f")" = arm64
 /usr/bin/otool -L "$f"
 if /usr/bin/otool -L "$f" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/|libgcc_s'; then exit 1; fi
 /usr/bin/codesign --verify --strict "$f"
done

%files
%defattr(-,root,wheel,-)
%{_bindir}/xmlwf
%{_libdir}/libexpat.*.dylib
%{_mandir}/man1/xmlwf.1*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/*
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/expat.h
%{_includedir}/expat_external.h
%{_includedir}/expat_config.h
%{_libdir}/libexpat.dylib
%{_libdir}/libexpat.a
%{_libdir}/pkgconfig/expat.pc
%{_libdir}/cmake/expat-%{version}/

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
