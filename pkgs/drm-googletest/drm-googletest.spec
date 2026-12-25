# SPEC file for drm-googletest
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #270
# https://github.com/Nijida-Studio/Daruma-Project/issues/270

Name:           drm-googletest
Version:        1.18.0
Release:        1
Summary:        Native GoogleTest and GoogleMock C++ testing libraries
License:        BSD-3-Clause
URL:            https://github.com/google/googletest
# Official release asset digest and verified release commit:
# 063de7e9578f82b369302001269680b4b1553359
Source0:        https://github.com/google/googletest/releases/download/v%{version}/googletest-%{version}.tar.gz
Source99:       daruma-dsym.sh

Requires:       daruma-skeleton
Requires:       drm-gcc >= 16.2.0
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-cmake
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       googletest = %{version}-%{release}
Provides:       gtest = %{version}-%{release}
Provides:       gmock = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native GoogleTest and GoogleMock C++ testing frameworks with shared libraries,
built using the Daruma GCC C++ ABI for Apple Silicon macOS.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}

%description devel
Public C++ headers, static libraries, shared library links, CMake targets
and pkg-config metadata for GoogleTest and GoogleMock.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' 6e3191c1455468b3fc35a417fb565c1c5071aee1b7e7f85e30cf48a98d37d8b5 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n googletest-%{version}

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
export CFLAGS="$CXXFLAGS"
# Both library forms are built with the same compiler, language standard and ABI.
# The Python interpreter is used only by the upstream regression harness.
test -x "%{_bindir}/python3"
for variant in shared static; do
  if test "$variant" = shared; then
    shared=ON; tests=ON
  else
    shared=OFF; tests=OFF
  fi
  %{_bindir}/cmake -S . -B "build-$variant" -G 'Unix Makefiles' \
    -DCMAKE_C_COMPILER="$CC" -DCMAKE_CXX_COMPILER="$CXX" \
    -DCMAKE_MAKE_PROGRAM="%{__make}" -DCMAKE_CXX_STANDARD=17 \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo -DCMAKE_CXX_FLAGS_RELWITHDEBINFO='-O2 -g -DNDEBUG' \
    -DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_OSX_SYSROOT="$SDKROOT" \
    -DCMAKE_INSTALL_PREFIX="%{_prefix}" -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_INSTALL_NAME_DIR="%{_libdir}" -DCMAKE_INSTALL_RPATH_USE_LINK_PATH=OFF \
    -DCMAKE_IGNORE_PREFIX_PATH=/opt/homebrew \
    -DBUILD_SHARED_LIBS="$shared" -DBUILD_GMOCK=ON -DINSTALL_GTEST=ON \
    -Dgtest_disable_pthreads=OFF -Dgtest_build_tests="$tests" -Dgmock_build_tests="$tests" \
    -Dgtest_build_samples=OFF -DGTEST_HAS_ABSL=OFF \
    -DPython3_EXECUTABLE="%{_bindir}/python3"
  %{_bindir}/cmake --build "build-$variant" --parallel 1
done

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
# Install static archives first and retain upstream shared CMake export targets.
DESTDIR="%{buildroot}" %{_bindir}/cmake --install build-static
DESTDIR="%{buildroot}" %{_bindir}/cmake --install build-shared
# GCC's Darwin driver retains the CMake build-library RPATH in a few
# shared-library dependents even after the install-name rewrite.
# Remove precisely that transient path; preserve native GCC and @loader_path.
for binary in "%{buildroot}%{_libdir}/"libg*.%{version}.dylib; do
  transient="$PWD/build-shared/lib"
  if /usr/bin/otool -l "$binary" | /usr/bin/grep -F "path $transient (offset"; then
    /usr/bin/install_name_tool -delete_rpath "$transient" "$binary"
    /usr/bin/codesign --force --sign - --timestamp=none "$binary"
  fi
  /usr/bin/codesign --verify "$binary"
  if /usr/bin/otool -l "$binary" | /usr/bin/grep -E 'path (/tmp/|/private/tmp/|/opt/daruma.org/rpm/build/|/opt/homebrew/)'; then exit 1; fi
done
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README.md CONTRIBUTORS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"
# The common dSYM helper collects C headers and sources; add the C++ units.
find googletest googlemock -type f \( -name '*.cc' -o -name '*.cpp' -o -name '*.cxx' -o -name '*.hpp' \) -print > daruma-cxx-sources
%{__tar} -cf daruma-cxx-sources.tar -T daruma-cxx-sources
%{__tar} -xf daruma-cxx-sources.tar -C "%{buildroot}%{debug_path}/source"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
%{_bindir}/ctest --test-dir build-shared -N
%{_bindir}/ctest --test-dir build-shared --parallel 1 --output-on-failure --no-tests=error
for lib in gtest gtest_main gmock gmock_main; do
  test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/lib$lib.dylib")" = arm64
  test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/lib$lib.a")" = arm64
  /usr/bin/otool -L "%{buildroot}%{_libdir}/lib$lib.dylib"
  if /usr/bin/otool -L "%{buildroot}%{_libdir}/lib$lib.dylib" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
done
mkdir daruma-consumer
cat > daruma-consumer/consumer.cc <<'CXX'
#include <gtest/gtest.h>
#include <gmock/gmock.h>
struct Interface { virtual ~Interface() = default; virtual int value() = 0; };
struct Mock : Interface { MOCK_METHOD(int, value, (), (override)); };
TEST(Daruma, NativeGoogleMock) {
  Mock mock;
  EXPECT_CALL(mock, value()).WillOnce(testing::Return(42));
  EXPECT_EQ(mock.value(), 42);
}
CXX
cat > daruma-consumer/CMakeLists.txt <<'CMAKE'
cmake_minimum_required(VERSION 3.13)
project(DarumaConsumer LANGUAGES CXX)
find_package(GTest CONFIG REQUIRED)
add_executable(consumer consumer.cc)
target_link_libraries(consumer PRIVATE GTest::gmock GTest::gtest_main)
CMAKE
%{_bindir}/cmake -S daruma-consumer -B daruma-consumer/build -G 'Unix Makefiles' \
  -DCMAKE_CXX_COMPILER="$CXX" -DCMAKE_MAKE_PROGRAM="%{__make}" \
  -DCMAKE_CXX_STANDARD=17 -DCMAKE_OSX_ARCHITECTURES=arm64 \
  -DGTest_DIR="%{buildroot}%{_libdir}/cmake/GTest" -DCMAKE_IGNORE_PREFIX_PATH=/opt/homebrew
%{_bindir}/cmake --build daruma-consumer/build --parallel 1
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" daruma-consumer/build/consumer
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig"
export PKG_CONFIG_SYSROOT_DIR="%{buildroot}"
test "$(%{_bindir}/pkgconf --modversion gmock)" = '%{version}'
test "$(%{_bindir}/pkgconf --modversion gtest)" = '%{version}'
# Resolve every pkgconf library token against its explicit static archive.
# Darwin's -l search otherwise prefers dylibs even under pkgconf --static.
static_libs=""
for token in $(%{_bindir}/pkgconf --static --libs gmock gtest_main); do
  case "$token" in
    -lgmock|-lgtest|-lgtest_main) static_libs="$static_libs %{buildroot}%{_libdir}/lib${token#-l}.a";;
    *) static_libs="$static_libs $token";;
  esac
done
$CXX -std=c++17 $(%{_bindir}/pkgconf --cflags gmock gtest_main) daruma-consumer/consumer.cc $static_libs -o daruma-consumer/static-consumer
daruma-consumer/static-consumer

%files
%defattr(-,root,wheel,-)
%{_libdir}/libgtest.*.dylib
%{_libdir}/libgtest_main.*.dylib
%{_libdir}/libgmock.*.dylib
%{_libdir}/libgmock_main.*.dylib
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%doc %{_defaultdocdir}/packages/%{name}/CONTRIBUTORS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/gtest
%{_includedir}/gmock
%{_libdir}/libgtest.dylib
%{_libdir}/libgtest_main.dylib
%{_libdir}/libgmock.dylib
%{_libdir}/libgmock_main.dylib
%{_libdir}/libgtest.a
%{_libdir}/libgtest_main.a
%{_libdir}/libgmock.a
%{_libdir}/libgmock_main.a
%{_libdir}/cmake/GTest
%{_libdir}/pkgconfig/gtest.pc
%{_libdir}/pkgconfig/gtest_main.pc
%{_libdir}/pkgconfig/gmock.pc
%{_libdir}/pkgconfig/gmock_main.pc

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
