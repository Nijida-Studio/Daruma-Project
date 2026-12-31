# Daruma — a Nijida Studio project
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #377
Name:           drm-boost-python
Version:        1.93.0
Release:        1
Summary:        Native Boost.Python bindings for Daruma Python 3.15
License:        BSL-1.0
URL:            https://www.boost.org/libs/python/
%global boost_uv 1_93_0
%global py_home /opt/daruma.opt/python
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}
Source0:        https://archives.boost.io/release/%{version}/source/boost_%{boost_uv}.tar.bz2
Source1:        https://archives.boost.io/release/%{version}/source/boost_%{boost_uv}.tar.bz2.json
Source99:       daruma-dsym.sh
# Explicit test-module discovery when imported by polymorphism2_auto_ptr.py.
Patch0:         boost-1.93.0-python-polymorphism-test-discovery.patch
# Patch0 SHA256: bf6406b83b3b7f2f4a56e55b014628f36926e9ec705f9458c305cfc47c20f4f5
# Retain callback object rather than its base class in the legacy test fixture.
Patch1:         boost-1.93.0-python-polymorphism-callback-holders.patch
# Patch1 SHA256: 3f7a917d58464c6b607ae727d8f4d83bdeba6438dc79c44680ebaa53b2639714
Requires:       daruma-skeleton
Requires:       drm-boost = 1.93.0-1
Requires:       drm-python >= 3.15
Requires:       drm-python < 3.16
Requires:       drm-gcc >= 16.2.0
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-boost-devel = 1.93.0-1
BuildRequires:  drm-python-devel >= 3.15
BuildRequires:  drm-python-devel < 3.16
BuildRequires:  drm-patch
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__bzip2}
Provides:       boost-python = %{version}-%{release}

%description
Native Boost.Python libraries for the Daruma Python 3.15 runtime, using the
same native C++ ABI as Daruma Boost. Existing Boost headers and unrelated
libraries remain owned by the original Boost RPMs. Boost.NumPy is separate.

%package devel
Summary:        Boost.Python static library and CMake configuration
Requires:       %{name} = %{version}-%{release}
Requires:       drm-boost-devel = 1.93.0-1
Requires:       drm-python-devel >= 3.15
Requires:       drm-python-devel < 3.16
Provides:       boost-python-devel = %{version}-%{release}
%description devel
Static Boost.Python archive and component-specific CMake metadata.

%package debug
Summary:        Matching native Boost.Python debug symbols
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and sources for native Boost.Python.

%prep
printf '%%s  %%s\n' f398a9271c363c7a6bb51f57734db9226dd8a89be2bad6792ba906c9e5b0febb '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 7207dd2575b0459b3d25fbf02730dc678fbce78b87ae3c0de96955f9bfca476e '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' bf6406b83b3b7f2f4a56e55b014628f36926e9ec705f9458c305cfc47c20f4f5 '%{PATCH0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 3f7a917d58464c6b607ae727d8f4d83bdeba6438dc79c44680ebaa53b2639714 '%{PATCH1}' | /usr/bin/shasum -a 256 -c -
%setup -q -n boost_%{boost_uv}
%{__patch} --fuzz=0 -p1 < '%{PATCH0}'
%{__patch} --fuzz=0 -p1 < '%{PATCH1}'

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH PYTHONPATH PYTHONHOME PKG_CONFIG_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{py_home}/lib/pkgconfig:%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export PYTHONNOUSERSITE=1
%{py_home}/bin/python3.15 -c 'import sys; assert sys.version_info[:2] == (3,15)'
./bootstrap.sh --with-toolset=gcc --cxx="$CXX" --cxxflags="-O2 -arch arm64 -I%{_includedir} -L%{_libdir}" --prefix="%{_prefix}" --with-libraries=python --with-python=%{py_home}/bin/python3.15 --with-python-root=%{py_home}
cat > daruma-user-config.jam <<JAM
using gcc : 16 : ${CXX} ;
using python : 3.15 : %{py_home}/bin/python3.15 : %{py_home}/include/python3.15 : %{py_home}/lib ;
JAM
cat > daruma-b2 <<'B2'
#!/bin/sh
set -eu
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C PYTHONNOUSERSITE=1
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH PYTHONPATH PYTHONHOME PKG_CONFIG_PATH
export PKG_CONFIG_LIBDIR="%{py_home}/lib/pkgconfig:%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
exec ./b2 --ignore-site-config --user-config="$PWD/daruma-user-config.jam" -j1 --layout=system toolset=gcc-16 target-os=darwin architecture=arm address-model=64 threading=multi variant=release cxxstd=20 debug-symbols=on python=3.15 "cxxflags=-O2 -gdwarf-4 -g -I$PWD -I%{_includedir} -arch arm64 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source" "linkflags=-arch arm64 -L%{_libdir} -L%{py_home}/lib -Wl,-headerpad_max_install_names" --with-python "$@"
B2
chmod 0755 daruma-b2
./daruma-b2 link=shared,static runtime-link=shared stage

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
# B2's private install can include existing Boost headers and generic metadata.
# Only copy the separately scoped Python component to the RPM buildroot.
private="$PWD/daruma-python-install"
./daruma-b2 link=shared,static runtime-link=shared --prefix="$private" --libdir="$private/lib" --includedir="$private/include" install
install -d "%{buildroot}%{_libdir}/cmake" "%{buildroot}%{_defaultlicensedir}/%{name}"
find "$private/lib" -maxdepth 1 \( -type f -o -type l \) -name 'libboost_python*' -exec /bin/cp -pP {} "%{buildroot}%{_libdir}/" \;
find "$private/lib/cmake" -maxdepth 1 -type d -name 'boost_python*' -exec /bin/cp -R {} "%{buildroot}%{_libdir}/cmake/" \;
find "%{buildroot}%{_libdir}/cmake" -mindepth 1 -maxdepth 1 -type d -name 'boost_python*' | grep -q .
install -m 0644 LICENSE_1_0.txt "%{buildroot}%{_defaultlicensedir}/%{name}/"
find "%{buildroot}%{_libdir}" -maxdepth 1 -type f -name 'libboost_python*.dylib' | while IFS= read -r lib; do
  /usr/bin/install_name_tool -id "%{_libdir}/$(basename "$lib")" "$lib"
  /usr/bin/otool -L "$lib" | awk '$1 ~ /^@rpath\/libboost_/ { print $1 }' | while IFS= read -r dep; do
    /usr/bin/install_name_tool -change "$dep" "%{_libdir}/${dep#@rpath/}" "$lib"
  done
  /usr/bin/codesign --force --sign - "$lib"
done
find "%{buildroot}%{_libdir}" -maxdepth 1 -type f -name 'libboost_python*.dylib' | LC_ALL=C sort | sed 's|^%{buildroot}||' > boost-python-runtime.list
test -s boost-python-runtime.list
find "%{buildroot}%{_libdir}" -maxdepth 1 \( -type l -name 'libboost_python*.dylib' -o -type f -name 'libboost_python*.a' \) | LC_ALL=C sort | sed 's|^%{buildroot}||' > boost-python-devel.list
test -s boost-python-devel.list
find "%{buildroot}%{_libdir}/cmake" -mindepth 1 -maxdepth 1 -type d -name 'boost_python*' | sed 's|^%{buildroot}||' >> boost-python-devel.list
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"
find boost/python libs/python -type f \( -name '*.cpp' -o -name '*.hpp' -o -name '*.ipp' -o -name '*.cc' -o -name '*.h' \) -print > boost-python-sources.list
/usr/local/bin/bsdtar -cf boost-python-sources.tar -T boost-python-sources.list
/usr/local/bin/bsdtar -xf boost-python-sources.tar -C "%{buildroot}%{debug_path}/source"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C PYTHONNOUSERSITE=1
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
# Original Boost.Python suite includes ordinary extension, compile and embedding tests.
./daruma-b2 link=shared runtime-link=shared libs/python/test
for path in "%{buildroot}%{_libdir}"/libboost_python*.dylib "%{buildroot}%{_libdir}"/libboost_python*.a; do
  test "$(/usr/bin/lipo -archs "$path")" = arm64
  if [[ "$path" = *.dylib ]]; then
    /usr/bin/otool -L "$path"
    if /usr/bin/otool -L "$path" | sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/|@rpath/libboost_'; then exit 1; fi
  fi
done
# Native extension must import in the actual 3.15 interpreter, not a generic python3.
cat > daruma_boost_python.cpp <<'CPP'
#include <boost/python.hpp>
int add_two(int n) { return n + 2; }
BOOST_PYTHON_MODULE(daruma_boost_python) { boost::python::def("add_two", add_two); }
CPP
runtime="$(find "%{buildroot}%{_libdir}" -maxdepth 1 -type f -name 'libboost_python*.dylib' -print | head -1)"
test -n "$runtime"
"$CXX" -std=c++20 -arch arm64 -I%{_includedir} -I%{py_home}/include/python3.15 -bundle -Wl,-undefined,dynamic_lookup daruma_boost_python.cpp "$runtime" -o daruma_boost_python.so
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" %{py_home}/bin/python3.15 -c 'import sys, daruma_boost_python as m; assert sys.version_info[:2] == (3,15); assert m.add_two(40)==42; print("Daruma Boost.Python native import PASS")'

%files -f boost-python-runtime.list
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}

%files devel -f boost-python-devel.list
%defattr(-,root,wheel,-)

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
