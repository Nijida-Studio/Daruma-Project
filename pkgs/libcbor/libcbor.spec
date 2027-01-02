# Daruma — a Nijida Studio project
# Package Epic #541: https://github.com/Nijida-Studio/Daruma-Project/issues/541
# Documentation Item #555: https://github.com/Nijida-Studio/Daruma-Project/issues/555
# SPEC Work #556: https://github.com/Nijida-Studio/Daruma-Project/issues/556
Name: libcbor
Version: 0.15.2
Release: 1
Summary: C library for reading and writing CBOR data
License: MIT
URL: https://github.com/PJK/libcbor
Source0: https://codeload.github.com/PJK/libcbor/tar.gz/refs/tags/v%{version}#/libcbor-%{version}.tar.gz
# SHA-256 e11834e757f856d28a4a576611cf6fc3c8cdbcc8be0398900bebe700dbf17008
Requires: daruma-skeleton
BuildRequires: daruma-base-system
BuildRequires: daruma-rpm-config
BuildRequires: drm-cmake
BuildRequires: drm-ninja
BuildRequires: drm-llvm21
BuildRequires: drm-pkgconf
BuildRequires: cmocka-devel >= 2.0.5
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native C library for parsing, generating and streaming CBOR data.

%package devel
Summary: CBOR development headers and linkage metadata
Requires: %{name} = %{version}-%{release}
%description devel
Native headers, shared linker name and CMake and pkg-config metadata.

%package static-devel
Summary: Static CBOR library
Requires: %{name}-devel = %{version}-%{release}
%description static-devel
Native static CBOR archive.

%package doc
Summary: CBOR upstream documentation
%description doc
Original README and changelog.

%package debug
Summary: Native libcbor dSYM
Requires: %{name} = %{version}-%{release}
AutoReqProv: no
%description debug
Matching native dynamic-library debug information.

%package debugsrc
Summary: libcbor debug sources
Requires: %{name}-debug = %{version}-%{release}
AutoReqProv: no
%description debugsrc
Matching C sources, headers and generated configuration.

%prep
printf '%%s  %%s\n' e11834e757f856d28a4a576611cf6fc3c8cdbcc8be0398900bebe700dbf17008 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export CC=%{_bindir}/clang-21 CXX=%{_bindir}/clang++-21
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-g -gdwarf-4 -fdebug-prefix-map=$PWD=%{debug_path}/source"
export CXXFLAGS="$CFLAGS"
for mode in shared static; do
 shared=ON; test "$mode" != static || shared=OFF
 cmake -S . -B "build-$mode" -G Ninja -DCMAKE_POLICY_VERSION_MINIMUM=3.5 -DCMAKE_BUILD_TYPE=RelWithDebInfo -DCMAKE_INSTALL_PREFIX=%{_prefix} -DCMAKE_INSTALL_LIBDIR=lib -DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_INSTALL_NAME_DIR=%{_libdir} -DCMAKE_INTERPROCEDURAL_OPTIMIZATION=OFF -DBUILD_SHARED_LIBS="$shared" -DWITH_TESTS=ON -DWITH_EXAMPLES=ON -DSANITIZE=OFF -DCMOCKA_INCLUDE_DIR=%{_includedir} -DCMOCKA_LIBRARY=%{_libdir}/libcmocka.dylib
 cmake --build "build-$mode" --parallel 2
done

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
DESTDIR="%{buildroot}" cmake --install build-shared
install -m0644 build-static/src/libcbor.a "%{buildroot}%{_libdir}/"
install -d "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{_defaultdocdir}/packages/%{name}"
install -m0644 LICENSE.md "%{buildroot}%{_defaultlicensedir}/%{name}/"
install -m0644 README.md CHANGELOG.md "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
lib="%{buildroot}%{_libdir}/libcbor.0.15.2.dylib"
sym="%{buildroot}%{debug_path}/symbols/libcbor.0.15.2.dylib.dSYM"
src="%{buildroot}%{debug_path}/source"
mkdir -p "%{buildroot}%{debug_path}/symbols" "$src/src/cbor/internal" "$src/build-shared/cbor" "$src/build-shared/src/cbor"
/usr/bin/dsymutil "$lib" -o "$sym"
test "$(/usr/bin/dwarfdump --uuid "$lib" | awk '{print $2}')" = "$(/usr/bin/dwarfdump --uuid "$sym" | awk '{print $2}')"
install -m0644 src/cbor.c src/allocators.c src/cbor.h "$src/src/"
install -m0644 src/cbor/*.c src/cbor/*.h "$src/src/cbor/"
install -m0644 src/cbor/internal/*.c src/cbor/internal/*.h "$src/src/cbor/internal/"
install -m0644 build-shared/cbor/configuration.h "$src/build-shared/cbor/"
install -m0644 build-shared/src/cbor/cbor_export.h "$src/build-shared/src/cbor/"
/usr/bin/dwarfdump --debug-info "$sym" > daruma-debug-info.log
grep -F '%{debug_path}/source' daruma-debug-info.log

%check
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
ctest --test-dir build-shared --no-tests=error --output-on-failure
ctest --test-dir build-static --no-tests=error --output-on-failure
lib="%{buildroot}%{_libdir}/libcbor.0.15.2.dylib"
test "$(/usr/bin/lipo -archs "$lib")" = arm64
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libcbor.a")" = arm64
/usr/bin/otool -D "$lib" | grep -Fx '%{_libdir}/libcbor.0.15.dylib'
cat > daruma-consumer.c <<'SRC'
#include <cbor.h>
#include <assert.h>
#include <stdlib.h>
int main(void) {
 cbor_item_t *item=cbor_build_uint8(42);
 assert(item);
 unsigned char *buf=NULL; size_t cap=0;
 size_t len=cbor_serialize_alloc(item,&buf,&cap);
 assert(len==2 && buf[0]==0x18 && buf[1]==42);
 cbor_decref(&item); free(buf);
 return 0;
}
SRC
%{_bindir}/clang-21 -I"%{buildroot}%{_includedir}" daruma-consumer.c -L"%{buildroot}%{_libdir}" -lcbor -o daruma-shared
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-shared
%{_bindir}/clang-21 -I"%{buildroot}%{_includedir}" daruma-consumer.c "%{buildroot}%{_libdir}/libcbor.a" -o daruma-static
./daruma-static

%files
%defattr(-,root,wheel,-)
%{_libdir}/libcbor.0.15.dylib
%{_libdir}/libcbor.0.15.2.dylib
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE.md

%files devel
%defattr(-,root,wheel,-)
%dir %{_includedir}/cbor
%dir %{_includedir}/cbor/internal
%{_includedir}/cbor.h
%{_includedir}/cbor/arrays.h
%{_includedir}/cbor/bytestrings.h
%{_includedir}/cbor/callbacks.h
%{_includedir}/cbor/cbor_export.h
%{_includedir}/cbor/common.h
%{_includedir}/cbor/configuration.h
%{_includedir}/cbor/data.h
%{_includedir}/cbor/encoding.h
%{_includedir}/cbor/floats_ctrls.h
%{_includedir}/cbor/internal/array_utils.h
%{_includedir}/cbor/internal/builder_callbacks.h
%{_includedir}/cbor/internal/encoders.h
%{_includedir}/cbor/internal/loaders.h
%{_includedir}/cbor/internal/map_utils.h
%{_includedir}/cbor/internal/memory_utils.h
%{_includedir}/cbor/internal/stack.h
%{_includedir}/cbor/internal/unicode.h
%{_includedir}/cbor/ints.h
%{_includedir}/cbor/maps.h
%{_includedir}/cbor/serialization.h
%{_includedir}/cbor/streaming.h
%{_includedir}/cbor/strings.h
%{_includedir}/cbor/tags.h
%{_libdir}/libcbor.dylib
%{_libdir}/pkgconfig/libcbor.pc
%dir %{_libdir}/cmake/libcbor
%{_libdir}/cmake/libcbor/libcborConfig.cmake
%{_libdir}/cmake/libcbor/libcborConfigVersion.cmake
%{_libdir}/cmake/libcbor/libcborTargets-relwithdebinfo.cmake
%{_libdir}/cmake/libcbor/libcborTargets.cmake

%files static-devel
%defattr(-,root,wheel,-)
%{_libdir}/libcbor.a

%files doc
%defattr(-,root,wheel,-)
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%doc %{_defaultdocdir}/packages/%{name}/CHANGELOG.md

%files debug
%defattr(-,root,wheel,-)
%dir %{debug_path}
%{debug_path}/symbols/

%files debugsrc
%defattr(-,root,wheel,-)
%{debug_path}/source/
