# SPEC file for drm-graphviz
# Daruma — a Nijida Studio project
#
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
#
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
#
# -----------------------------------------------------------------------------
# ODTS Project Information:
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #86
#   https://github.com/Nijida-Studio/Daruma-Project/issues/86
# GCC validation: #76

Name:           drm-graphviz
Version:        16.1.2
Release:        3
Summary:        Graphviz command-line layout engines for Daruma
License:        EPL-2.0
URL:            https://graphviz.org/
Source0:        https://gitlab.com/api/v4/projects/4207231/packages/generic/graphviz-releases/%{version}/graphviz-%{version}.tar.xz
# Source0 SHA256: 9780938f03659e2effbbfbbaec94940108e794199b73196fa339ca911890e8c9

Requires:       daruma-skeleton
Requires:       drm-zlib
Requires:       drm-gcc >= 16.2.0
BuildRequires:  daruma-base-system
BuildRequires:  drm-zlib
BuildRequires:  drm-bison
BuildRequires:  drm-m4
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}

BuildRequires:  drm-gcc >= 16.2.0

%description
Graphviz renders DOT graphs, including GCC diagnostic control flow graphs.
This Stage 3 package links the layout engines, SVG and Quartz PNG renderers directly
into dot so that no external plugin cache is required.

%prep
echo '9780938f03659e2effbbfbbaec94940108e794199b73196fa339ca911890e8c9  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n graphviz-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
unset CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH PKG_CONFIG_PATH
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export CFLAGS="-O2" CXXFLAGS="-O2"
export CPPFLAGS="-I%{_includedir}" LDFLAGS="-L%{_libdir}"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
# The default sfdp overlap removal needs GTS, outside Stage 3.
OBJC=/usr/bin/clang ./configure --prefix="%{_prefix}" --libdir="%{_libdir}" \
    --enable-static --disable-shared --disable-ltdl --disable-swig \
    --disable-man-pdfs --with-quartz=yes --with-expat --without-x --without-qt \
    --without-libgd --without-pangocairo --without-smyrna --without-sfdp \
    --without-gdk --without-gdk-pixbuf --without-rsvg --without-webp
%{__make} -j4 -C lib
# ODTS #104: only Quartz needs Clang for Apple SDK blocks and XPC headers.
%{__make} -j4 -C plugin/quartz CC=/usr/bin/clang OBJC=/usr/bin/clang
%{__make} -j4 -C plugin
%{__make} -j4 -C cmd/dot dot_static

%install
%{daruma_compilers}
/usr/bin/install -d "%{buildroot}%{_bindir}" "%{buildroot}%{_mandir}/man1"
/usr/bin/install -m 0755 cmd/dot/dot_static "%{buildroot}%{_bindir}/dot"
/usr/bin/install -m 0644 cmd/dot/dot.1 cmd/dot/osage.1 cmd/dot/patchwork.1 "%{buildroot}%{_mandir}/man1/"

for engine in neato twopi fdp circo osage patchwork; do
    ln -s dot "%{buildroot}%{_bindir}/$engine"
done
for engine in neato twopi fdp circo; do
    ln -s dot.1 "%{buildroot}%{_mandir}/man1/$engine.1"
done

%check
%{daruma_compilers}
export PATH="%{buildroot}%{_bindir}:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH GVBINDIR
test "$(command -v dot)" = "%{buildroot}%{_bindir}/dot"
dot -V
echo 'digraph G { alpha [label=<<B>alpha</B>>]; alpha -> beta }' | dot -Tsvg > smoke.svg
grep -q '<svg' smoke.svg
echo 'digraph G { alpha -> beta }' > smoke.dot
dot -O -Tpng smoke.dot
test "$(/usr/bin/od -An -tx1 -N8 smoke.dot.png | tr -d '[:space:]')" = 89504e470d0a1a0a
/usr/bin/sips -g pixelWidth -g pixelHeight smoke.dot.png > dimensions.txt
grep -Eq 'pixelWidth: [1-9]' dimensions.txt
grep -Eq 'pixelHeight: [1-9]' dimensions.txt
grep -q 'alpha' smoke.svg
grep -q 'beta' smoke.svg
grep -q 'class="edge"' smoke.svg
for engine in neato twopi fdp circo osage patchwork; do
    echo 'graph G { one -- two }' | "%{buildroot}%{_bindir}/$engine" -Tsvg > "$engine.svg"
    grep -q '<svg' "$engine.svg"
done
test "$(/usr/bin/lipo -archs "$(command -v dot)")" = arm64
/usr/bin/otool -L "$(command -v dot)" > linkage.txt
# ODTS #104: verify the resolved GCC runtime before accepting its install name.
DYLD_PRINT_LIBRARIES=1 dot -V 2> loaded.txt
grep -F ' %{_libdir}/gcc/16/libstdc++.6.dylib' loaded.txt
if sed '1d' linkage.txt | grep -Ev '^[[:space:]]+(/usr/lib/|/System/Library/|%{_libdir}/libz[.]|@rpath/libstdc[+][+][.]6[.]dylib[[:space:]])'; then
    echo "Unexpected dependency in dot" >&2
    exit 1
fi

%files
%defattr(-,root,wheel,-)
%license COPYING
%doc README.md
%{_bindir}/dot
%{_mandir}/man1/dot.1*
%{_bindir}/neato
%{_mandir}/man1/neato.1*
%{_bindir}/twopi
%{_mandir}/man1/twopi.1*
%{_bindir}/fdp
%{_mandir}/man1/fdp.1*
%{_bindir}/circo
%{_mandir}/man1/circo.1*
%{_bindir}/osage
%{_mandir}/man1/osage.1*
%{_bindir}/patchwork
%{_mandir}/man1/patchwork.1*
