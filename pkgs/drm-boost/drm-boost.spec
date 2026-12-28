# SPEC file for drm-boost
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# ODTS Task: #346
# https://github.com/Nijida-Studio/Daruma-Project/issues/346
Name:           drm-boost
Version:        1.93.0
Release:        1
Summary:        Native Boost C++ libraries
License:        BSL-1.0
URL:            https://www.boost.org/
%global boost_uv 1_93_0
Source0:        https://archives.boost.io/release/%{version}/source/boost_%{boost_uv}.tar.bz2
Source1:        https://archives.boost.io/release/%{version}/source/boost_%{boost_uv}.tar.bz2.json
Source99:       daruma-dsym.sh
# Official release checksum JSON identifies commit 7b29ce9925907d4aa7c464f17207b49dd1c02d76.
Requires:       daruma-skeleton
Requires:       drm-gcc >= 16.2.0
Requires:       drm-zlib
Requires:       drm-bzip2
Requires:       drm-xz
Requires:       drm-zstd
Requires:       drm-libiconv
Requires:       drm-openssl
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-bzip2-devel
BuildRequires:  drm-xz-devel
BuildRequires:  drm-zstd-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-openssl-devel
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__bzip2}
Provides:       boost = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native shared Boost libraries for Apple Silicon Daruma. Optional Boost.Python,
MPI, parallel graph, and ICU integrations require their own native dependencies
and are not part of this initial package configuration.

%package devel
Summary:        Native Boost headers, static libraries and development metadata
Requires:       %{name} = %{version}-%{release}
Requires:       drm-gcc >= 16.2.0
Requires:       drm-zlib-devel
Requires:       drm-bzip2-devel
Requires:       drm-xz-devel
Requires:       drm-zstd-devel
Requires:       drm-libiconv-devel
Requires:       drm-openssl-devel
Provides:       boost-devel = %{version}-%{release}
%description devel
All upstream Boost headers, development links, native static archives and
CMake package configuration for the built library components.

%package doc
Summary:        Boost upstream documentation
BuildArch:      noarch
%description doc
The release's upstream HTML documentation and associated resources.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and C/C++ sources from the same package build.

%prep
printf '%%s  %%s\n' f398a9271c363c7a6bb51f57734db9226dd8a89be2bad6792ba906c9e5b0febb '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 7207dd2575b0459b3d25fbf02730dc678fbce78b87ae3c0de96955f9bfca476e '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n boost_%{boost_uv}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
# B2 bootstrapping consumes the native compiler and Daruma GCC include path.
./bootstrap.sh --with-toolset=gcc --cxx="$CXX" --cxxflags="-O2 -arch arm64 -I%{_includedir} -L%{_libdir}" --prefix="%{_prefix}" --without-libraries=python,mpi,graph_parallel --without-icu
cat > daruma-user-config.jam <<JAM
using gcc : 16 : ${CXX} ;
JAM
cat > daruma-b2 <<'B2'
#!/bin/sh
set -eu
exec ./b2 --ignore-site-config --user-config="$PWD/daruma-user-config.jam" -j2 --layout=system toolset=gcc-16 target-os=darwin architecture=arm address-model=64 threading=multi variant=release cxxstd=20 debug-symbols=on "cxxflags=-O2 -gdwarf-4 -g -I$PWD -I%{_includedir} -arch arm64 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source" "linkflags=-arch arm64 -L%{_libdir} -Wl,-headerpad_max_install_names" -sZLIB_INCLUDE="%{_includedir}" -sZLIB_LIBRARY_PATH="%{_libdir}" -sBZIP2_INCLUDE="%{_includedir}" -sBZIP2_LIBRARY_PATH="%{_libdir}" -sLZMA_INCLUDE="%{_includedir}" -sLZMA_LIBRARY_PATH="%{_libdir}" -sZSTD_INCLUDE="%{_includedir}" -sZSTD_LIBRARY_PATH="%{_libdir}" -sICONV_PATH="%{_prefix}" --disable-icu boost.locale.icu=off --without-python --without-mpi --without-graph_parallel "$@"
B2
# Use the same native configuration in stage, install and checks.
chmod 0755 daruma-b2
./daruma-b2 link=shared,static runtime-link=shared stage

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
./daruma-b2 link=shared,static runtime-link=shared --prefix="%{buildroot}%{_prefix}" --libdir="%{buildroot}%{_libdir}" --includedir="%{buildroot}%{_includedir}" install
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 LICENSE_1_0.txt "%{buildroot}%{_defaultlicensedir}/%{name}/"
/usr/bin/install -m 0644 README.md INSTALL index.htm index.html boost.css boost.png rst.css "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/bin/cp -R doc more "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
# Preserve relative references into each library's shipped documentation.
find libs -type d -name doc -prune | while IFS= read -r dir; do
  dest="%{buildroot}%{_defaultdocdir}/packages/%{name}/$dir"
  mkdir -p "$(dirname "$dest")"
  /bin/cp -R "$dir" "$dest"
done
# B2's standard Darwin install names are @rpath; package them using the
# central Daruma library directory, with no build-tree paths in the payload.
find "%{buildroot}%{_libdir}" -type f -name 'libboost_*.dylib' | while IFS= read -r lib; do
  name="$(basename "$lib")"
  /usr/bin/install_name_tool -id "%{_libdir}/$name" "$lib"
  /usr/bin/otool -L "$lib" | awk '$1 ~ /^@rpath\/libboost_/ { print $1 }' | while IFS= read -r dependency; do
    /usr/bin/install_name_tool -change "$dependency" "%{_libdir}/${dependency#@rpath/}" "$lib"
  done
  /usr/bin/codesign --force --sign - "$lib"
done
# Stage shared files and development aliases separately, independent of B2's
# exact release-version symlink naming.
find "%{buildroot}%{_libdir}" -type f -name 'libboost_*.dylib' | LC_ALL=C sort | sed 's|^%{buildroot}||' > boost-runtime.list
find "%{buildroot}%{_libdir}" -type l -name 'libboost_*.dylib' | LC_ALL=C sort | sed 's|^%{buildroot}||' > boost-devel.list
test -s boost-runtime.list
# System layout has real unversioned dylibs and may have no symlinks.
printf '%%s\n' "%{_includedir}/boost/" >> boost-devel.list
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"
# Shared helper includes C headers/sources; Boost also consists of C++ sources
# and headers. Include matching files for the mapped source paths.
find boost libs -type f \( -name '*.cpp' -o -name '*.hpp' -o -name '*.ipp' -o -name '*.cc' -o -name '*.cxx' -o -name '*.hxx' \) -print > boost-cxx-sources.list
/usr/local/bin/bsdtar -cf boost-cxx-sources.tar -T boost-cxx-sources.list
/usr/local/bin/bsdtar -xf boost-cxx-sources.tar -C "%{buildroot}%{debug_path}/source"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
# Initial acceptance: original full SmartPtr suite, explicitly not the entire
# multi-library Boost regression matrix. Further suites are tracked under #346.
./daruma-b2 link=shared runtime-link=shared libs/smart_ptr/test
for path in "%{buildroot}%{_libdir}"/libboost_*.dylib "%{buildroot}%{_libdir}"/libboost_*.a; do
  test "$(/usr/bin/lipo -archs "$path")" = arm64
  case "$path" in
    *.dylib)
      /usr/bin/otool -L "$path"
      if /usr/bin/otool -L "$path" | sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/|@rpath/libboost_'; then exit 1; fi
      ;;
  esac
done
# Ordinary staged C++ consumer: exact dependency SWIG needs plus one compiled
# Boost library, both shared and static, before any installation.
cat > daruma-boost-probe.cpp <<'CPP'
#include <boost/shared_ptr.hpp>
#include <boost/filesystem.hpp>
#include <boost/version.hpp>
int main() {
    boost::shared_ptr<int> x(new int(42));
    return BOOST_VERSION == 109300 && *x == 42 && boost::filesystem::exists(".") ? 0 : 1;
}
CPP
"$CXX" -std=c++20 -arch arm64 -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-boost-probe.cpp -L"%{buildroot}%{_libdir}" -lboost_filesystem -o daruma-boost-shared
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-boost-shared
"$CXX" -std=c++20 -arch arm64 -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-boost-probe.cpp "%{buildroot}%{_libdir}/libboost_filesystem.a" -o daruma-boost-static
./daruma-boost-static

%files -f boost-runtime.list
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}

%files devel -f boost-devel.list
%defattr(-,root,wheel,-)
%{_libdir}/libboost_*.a
%{_libdir}/cmake/Boost-*
%{_libdir}/cmake/boost_*
%{_libdir}/cmake/BoostDetectToolset-%{version}.cmake
%{_datadir}/boost_predef/

%files doc
%defattr(-,root,wheel,-)
%doc %{_defaultdocdir}/packages/%{name}

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
