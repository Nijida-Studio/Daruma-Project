# SPEC file for drm-yaml-cpp
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #371
# https://github.com/Nijida-Studio/Daruma-Project/issues/371

Name:           drm-yaml-cpp
Version:        0.9.0
Release:        1
Summary:        Native YAML C++ parser and emitter library
License:        MIT
URL:            https://github.com/jbeder/yaml-cpp
# Official release asset digest checked against GitHub release API; all 394
# files and modes match the signed release commit 56e3bb550c91fd7005566f19c079cb7a503223cf.
Source0:        https://github.com/jbeder/yaml-cpp/releases/download/yaml-cpp-%{version}/yaml-cpp-yaml-cpp-%{version}.tar.gz
Source99:       daruma-dsym.sh

Requires:       daruma-skeleton
Requires:       drm-gcc >= 16.2.0
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-cmake
BuildRequires:  drm-googletest-devel
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       yaml-cpp = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native YAML parser and emitter implementing the C++ API used by libzypp,
built using the Daruma GCC C++ ABI for Apple Silicon macOS.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Provides:       yaml-cpp-devel = %{version}-%{release}

%description devel
Public C++ headers, static library, shared-library links, CMake targets
and pkg-config metadata for yaml-cpp.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundle and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' 298593d9c440fd9034b8b193d96318b76d49bc97c6ceadb7b0836edf0b6d7539 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
# The upstream official release asset is a flat archive.
%setup -q -c -n yaml-cpp-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
unset CMAKE_PREFIX_PATH CMAKE_MODULE_PATH CMAKE_TOOLCHAIN_FILE CMAKE_GENERATOR
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
export CXXFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source"
# Upstream test/CMakeLists uses bare gtest/gmock names in the system-GTest
# lane; specify the native library directory rather than changing the tests.
for variant in shared static; do
  if test "$variant" = shared; then shared=ON; else shared=OFF; fi
  %{_bindir}/cmake -S . -B "build-$variant" -G 'Unix Makefiles' \
    -DCMAKE_CXX_COMPILER="$CXX" -DCMAKE_MAKE_PROGRAM="%{__make}" \
    -DCMAKE_CXX_STANDARD=17 -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DCMAKE_CXX_FLAGS_RELWITHDEBINFO='-O2 -g -DNDEBUG' \
    -DCMAKE_EXE_LINKER_FLAGS="-L%{_libdir}" \
    -DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_OSX_SYSROOT="$SDKROOT" \
    -DCMAKE_INSTALL_PREFIX="%{_prefix}" -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_INSTALL_NAME_DIR="%{_libdir}" -DCMAKE_INSTALL_RPATH_USE_LINK_PATH=OFF \
    -DCMAKE_IGNORE_PREFIX_PATH=/opt/homebrew \
    -DYAML_BUILD_SHARED_LIBS="$shared" -DYAML_CPP_BUILD_TESTS=ON \
    -DYAML_CPP_BUILD_CONTRIB=ON -DYAML_CPP_BUILD_TOOLS=ON \
    -DYAML_CPP_INSTALL=ON -DYAML_USE_SYSTEM_GTEST=ON \
    -DGTest_DIR="%{_libdir}/cmake/GTest" -DYAML_CPP_FORMAT_SOURCE=OFF
  %{_bindir}/cmake --build "build-$variant" --parallel 1
done

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
# Static archive and final shared CMake export coexist.
DESTDIR="%{buildroot}" %{_bindir}/cmake --install build-static
DESTDIR="%{buildroot}" %{_bindir}/cmake --install build-shared
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README.md "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"
find src include -type f \( -name '*.cc' -o -name '*.cpp' -o -name '*.cxx' -o -name '*.hpp' \) -print > daruma-cxx-sources
%{__tar} -cf daruma-cxx-sources.tar -T daruma-cxx-sources
%{__tar} -xf daruma-cxx-sources.tar -C "%{buildroot}%{debug_path}/source"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
for variant in shared static; do
  %{_bindir}/ctest --test-dir "build-$variant" -N
  %{_bindir}/ctest --test-dir "build-$variant" --parallel 1 --verbose --no-tests=error
  for tool in sandbox parse read; do test -x "build-$variant/util/$tool"; done
done
for binary in "%{buildroot}%{_libdir}/"libyaml-cpp*.dylib; do
  test "$(/usr/bin/lipo -archs "$binary")" = arm64
  /usr/bin/codesign --verify "$binary"
  /usr/bin/otool -L "$binary"
  /usr/bin/otool -L "$binary" | grep -F 'libstdc++.6.dylib'
  if /usr/bin/otool -L "$binary" | /usr/bin/sed '1d' | grep -E '/opt/homebrew/|/rpm/build/'; then exit 1; fi
  if /usr/bin/otool -l "$binary" | grep -E 'path (/tmp/|/private/tmp/|/opt/daruma.org/rpm/build/|/opt/homebrew/)'; then exit 1; fi
done
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libyaml-cpp.a")" = arm64
mkdir daruma-consumer
cat > daruma-consumer/consumer.cc <<'CXX'
#include <yaml-cpp/yaml.h>
#include <string>
#include <iostream>
int main() {
  auto n=YAML::Load("label: Daruma\nitems: [1, 2]\n");
  if(n["label"].as<std::string>()!="Daruma" || n["items"].size()!=2 || n["items"][1].as<int>()!=2) return 1;
  YAML::Emitter out; out << n;
  auto m=YAML::Load(out.c_str());
  if(!out.good() || m["label"].as<std::string>()!="Daruma" || m["items"][0].as<int>()!=1) return 2;
  std::cout << "native yaml-cpp consumer passed\n";
  return 0;
}
CXX
cat > daruma-consumer/CMakeLists.txt <<'CMAKE'
cmake_minimum_required(VERSION 3.13)
project(DarumaConsumer LANGUAGES CXX)
find_package(yaml-cpp CONFIG REQUIRED)
add_executable(consumer consumer.cc)
target_link_libraries(consumer PRIVATE yaml-cpp::yaml-cpp)
CMAKE
%{_bindir}/cmake -S daruma-consumer -B daruma-consumer/build -G 'Unix Makefiles' \
  -DCMAKE_CXX_COMPILER="$CXX" -DCMAKE_MAKE_PROGRAM="%{__make}" \
  -DCMAKE_CXX_STANDARD=17 -DCMAKE_OSX_ARCHITECTURES=arm64 \
  -Dyaml-cpp_DIR="%{buildroot}%{_libdir}/cmake/yaml-cpp" -DCMAKE_IGNORE_PREFIX_PATH=/opt/homebrew
%{_bindir}/cmake --build daruma-consumer/build --parallel 1
/usr/bin/otool -L daruma-consumer/build/consumer | grep -F '%{_libdir}/libyaml-cpp.'
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" daruma-consumer/build/consumer
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig"
export PKG_CONFIG_SYSROOT_DIR="%{buildroot}"
test "$(%{_bindir}/pkgconf --modversion yaml-cpp)" = '%{version}'
$CXX -std=c++17 $(%{_bindir}/pkgconf --cflags yaml-cpp) daruma-consumer/consumer.cc $(%{_bindir}/pkgconf --libs yaml-cpp) -o daruma-consumer/pkgconf-consumer
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" daruma-consumer/pkgconf-consumer
$CXX -std=c++17 $(%{_bindir}/pkgconf --cflags yaml-cpp) daruma-consumer/consumer.cc "%{buildroot}%{_libdir}/libyaml-cpp.a" -o daruma-consumer/static-consumer
daruma-consumer/static-consumer

%files
%defattr(-,root,wheel,-)
%{_libdir}/libyaml-cpp.*.dylib
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/yaml-cpp/
%{_libdir}/libyaml-cpp.dylib
%{_libdir}/libyaml-cpp.a
%{_libdir}/cmake/yaml-cpp/
%{_libdir}/pkgconfig/yaml-cpp.pc

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
