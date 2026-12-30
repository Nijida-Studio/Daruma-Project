# SPEC file for drm-doxygen
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #177
# Native build and test acceptance with Daruma Python and BibTeXu.
Name:           drm-doxygen
Version:        1.18.0
Release:        1
Summary:        Source code documentation generator
License:        GPL-2.0-or-later
URL:            https://www.doxygen.nl/
Source0:        https://www.doxygen.nl/files/doxygen-%{version}.src.tar.gz
Source99:       daruma-dsym.sh
Requires:       daruma-skeleton
Requires:       drm-llvm21
Requires:       drm-sqlite
Requires:       drm-libiconv
Requires:       drm-graphviz
Requires:       drm-perl
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-cmake
BuildRequires:  drm-llvm21-devel
BuildRequires:  drm-flex
BuildRequires:  drm-bison
BuildRequires:  drm-sqlite
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-graphviz
BuildRequires:  drm-libxml2
BuildRequires:  drm-perl
BuildRequires:  drm-python
# Upstream citation test requires a native BibTeX provider.
BuildRequires:  bibtex
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Provides:       doxygen = %{version}-%{release}
%global llvm /opt/daruma.opt/llvm21
%global python /opt/daruma.opt/python/bin/python3
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Doxygen generates HTML, XML and other documentation formats from annotated
source code. Native Darwin arm64 CLI with Clang parser support, native SQLite,
and Graphviz support. Optional GUI, external search and manual generation
are outside this package's current scope.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and source files from the same package build.

%prep
printf '%%s  %%s\n' a1deed70a6785bbec95a2b2a9e419dc7f7b223a9d74a8644ae611c8e2dcdd354 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n doxygen-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
test -x "%{python}"
# Upstream currently links SQLite by name, so the native library search
# directory is needed even when FindSQLite3 locates the Daruma library.
%{_bindir}/cmake -S . -B native-build -G 'Unix Makefiles' \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo -DCMAKE_INSTALL_PREFIX="%{_prefix}" \
    -DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_OSX_DEPLOYMENT_TARGET=13.0 \
    -DMACOS_VERSION_MIN=13.0 -DCMAKE_OSX_SYSROOT="$SDKROOT" \
    -DCMAKE_C_COMPILER="%{llvm}/bin/clang" -DCMAKE_CXX_COMPILER="%{llvm}/bin/clang++" \
    -DCMAKE_PREFIX_PATH="%{_prefix};%{llvm}" \
    -DCMAKE_EXE_LINKER_FLAGS="-L%{_libdir}" -DCMAKE_INSTALL_RPATH="%{llvm}/lib" \
    -DPython_EXECUTABLE="%{python}" -DFLEX_EXECUTABLE="%{_bindir}/flex" \
    -DBISON_EXECUTABLE="%{_bindir}/bison" -DDOT="%{_bindir}/dot" \
    -DIconv_INCLUDE_DIR="%{_includedir}" -DIconv_LIBRARY="%{_libdir}/libiconv.dylib" \
    -Duse_sys_sqlite3=ON -DSQLite3_INCLUDE_DIR="%{_includedir}" \
    -DSQLite3_LIBRARY="%{_libdir}/libsqlite3.dylib" \
    -Duse_libclang=ON -DLLVM_DIR="%{llvm}/lib/cmake/llvm" \
    -DClang_DIR="%{llvm}/lib/cmake/clang" \
    -Dbuild_wizard=OFF -Dbuild_search=OFF -Dbuild_doc=OFF
%{_bindir}/cmake --build native-build --parallel 2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
DESTDIR="%{buildroot}" %{_bindir}/cmake --install native-build
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README.md "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/"
# Review bundled fmt/spdlog and remaining third-party license inventory before release.
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"
# The common helper includes C sources. Include C++ and generated C++ too.
find . -type f \( -name '*.cpp' -o -name '*.cc' -o -name '*.cxx' -o -name '*.hpp' -o -name '*.hh' \) -print > .daruma-cxx-sources
%{_bindir}/bsdtar -cf .daruma-cxx.tar -T .daruma-cxx-sources
%{_bindir}/bsdtar -xf .daruma-cxx.tar -C "%{buildroot}%{debug_path}/source"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
test -x "%{_bindir}/bibtex"
test -x "%{python}"
%{_bindir}/ctest --test-dir native-build --output-on-failure -j 2
f="%{buildroot}%{_bindir}/doxygen"
test "$(/usr/bin/lipo -archs "$f")" = arm64
/usr/bin/otool -L "$f" | grep -F '%{_libdir}/libsqlite3.dylib'
/usr/bin/otool -L "$f" | grep -F '%{_libdir}/libiconv.2.dylib'
if /usr/bin/otool -L "$f" | sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/|/private/tmp/|/usr/lib/libsqlite3.dylib'; then exit 1; fi
test "$("$f" --version)" = "%{version}"

%files
%defattr(-,root,wheel,-)
%{_bindir}/doxygen
%{_mandir}/man1/doxygen.1*
%doc %{_defaultdocdir}/packages/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
