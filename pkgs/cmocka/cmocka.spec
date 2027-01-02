# Daruma — a Nijida Studio project
# Package Epic #567: https://github.com/Nijida-Studio/Daruma-Project/issues/567
# Documentation Item #568: https://github.com/Nijida-Studio/Daruma-Project/issues/568
# SPEC Work #569: https://github.com/Nijida-Studio/Daruma-Project/issues/569
Name: cmocka
Version: 2.0.5
Release: 1
Summary: Unit testing and mocking framework for C
License: Apache-2.0
URL: https://cmocka.org/
Source0: https://cmocka.org/files/2.0/cmocka-%{version}.tar.xz
# SHA-256: 84303d93cff31654a52deb500b2593dac188abd4420bafa9cf7ed346670368c1
Requires: daruma-skeleton
BuildRequires: daruma-base-system
BuildRequires: daruma-rpm-config
BuildRequires: drm-cmake
BuildRequires: drm-ninja
BuildRequires: drm-llvm21
BuildRequires: drm-pkgconf
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native C unit testing library supporting mock objects, fixtures and assertions.

%package devel
Summary: CMocka development headers and linkage metadata
Requires: %{name} = %{version}-%{release}
%description devel
Headers, shared linker name and CMake and pkg-config metadata.

%package static-devel
Summary: Static CMocka archive
Requires: %{name}-devel = %{version}-%{release}
%description static-devel
CMocka static archive.

%package doc
Summary: CMocka documentation
%description doc
Upstream README, change history and contributors.

%package debug
Summary: Native CMocka dSYM
Requires: %{name} = %{version}-%{release}
AutoReqProv: no
%description debug
Matching native dynamic-library debug information.

%package debugsrc
Summary: CMocka debugging source files
Requires: %{name}-debug = %{version}-%{release}
AutoReqProv: no
%description debugsrc
Corresponding CMocka sources and generated headers.

%prep
printf '%%s  %%s\n' 84303d93cff31654a52deb500b2593dac188abd4420bafa9cf7ed346670368c1 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export CC=%{_bindir}/clang-21 CXX=%{_bindir}/clang++-21
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-g -gdwarf-4 -fdebug-prefix-map=$PWD=%{debug_path}/source"
for mode in shared static; do
 shared=ON; test "$mode" != static || shared=OFF
 cmake -S . -B "build-$mode" -G Ninja -DCMAKE_BUILD_TYPE=RelWithDebInfo -DCMAKE_INSTALL_PREFIX=%{_prefix} -DCMAKE_INSTALL_LIBDIR=lib -DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_INSTALL_NAME_DIR=%{_libdir} -DCMAKE_INTERPROCEDURAL_OPTIMIZATION=OFF -DBUILD_SHARED_LIBS="$shared" -DWITH_STACK_CLASH_PROTECTION=OFF -DUNIT_TESTING=ON -DWITH_EXAMPLES=ON -DCMAKE_DISABLE_FIND_PACKAGE_Doxygen=ON
 cmake --build "build-$mode" --parallel 2
done

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
DESTDIR="%{buildroot}" cmake --install build-shared
install -m0644 build-static/src/libcmocka.a "%{buildroot}%{_libdir}/"
install -d "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{_defaultdocdir}/packages/%{name}"
install -m0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/"
install -m0644 README.md CHANGELOG.md AUTHORS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
lib="%{buildroot}%{_libdir}/libcmocka.1.0.5.dylib"
sym="%{buildroot}%{debug_path}/symbols/libcmocka.1.0.5.dylib.dSYM"
src="%{buildroot}%{debug_path}/source"
mkdir -p "$src/src" "$src/include" "$src/build-shared/include" "%{buildroot}%{debug_path}/symbols"
/usr/bin/dsymutil "$lib" -o "$sym"
test "$(/usr/bin/dwarfdump --uuid "$lib" | awk '{print $2}')" = "$(/usr/bin/dwarfdump --uuid "$sym" | awk '{print $2}')"
install -m0644 src/cmocka.c "$src/src/"
install -m0644 include/cmocka.h include/cmocka_assert.h include/cmocka_pbc.h include/cmocka_private.h "$src/include/"
install -m0644 build-shared/config.h "$src/build-shared/"
install -m0644 build-shared/include/cmocka_version.h "$src/build-shared/include/"
/usr/bin/dwarfdump --debug-info "$sym" > daruma-debug-info.log
grep -F '%{debug_path}/source' daruma-debug-info.log

%check
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
ctest --test-dir build-shared --no-tests=error --output-on-failure
ctest --test-dir build-static --no-tests=error --output-on-failure
lib="%{buildroot}%{_libdir}/libcmocka.1.0.5.dylib"
test "$(/usr/bin/lipo -archs "$lib")" = arm64
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libcmocka.a")" = arm64
/usr/bin/otool -D "$lib" | grep -Fx '%{_libdir}/libcmocka.0.dylib'
cat > daruma-consumer.c <<'SRC'
#include <cmocka.h>
static void sample(void **state) { (void) state; assert_int_equal(42,42); }
int main(void) {
 const struct CMUnitTest tests[] = { cmocka_unit_test(sample) };
 return cmocka_run_group_tests(tests, NULL, NULL);
}
SRC
%{_bindir}/clang-21 -I"%{buildroot}%{_includedir}" daruma-consumer.c -L"%{buildroot}%{_libdir}" -lcmocka -o daruma-shared
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-shared
%{_bindir}/clang-21 -I"%{buildroot}%{_includedir}" daruma-consumer.c "%{buildroot}%{_libdir}/libcmocka.a" -o daruma-static
./daruma-static

%files
%defattr(-,root,wheel,-)
%{_libdir}/libcmocka.0.dylib
%{_libdir}/libcmocka.1.0.5.dylib
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/cmocka.h
%{_includedir}/cmocka_assert.h
%{_includedir}/cmocka_pbc.h
%{_includedir}/cmocka_version.h
%{_libdir}/libcmocka.dylib
%{_libdir}/pkgconfig/cmocka.pc
%dir %{_libdir}/cmake/cmocka
%{_libdir}/cmake/cmocka/cmocka-config.cmake
%{_libdir}/cmake/cmocka/cmocka-config-version.cmake
%{_libdir}/cmake/cmocka/cmocka-targets.cmake
%{_libdir}/cmake/cmocka/cmocka-targets-relwithdebinfo.cmake

%files static-devel
%defattr(-,root,wheel,-)
%{_libdir}/libcmocka.a

%files doc
%defattr(-,root,wheel,-)
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%doc %{_defaultdocdir}/packages/%{name}/CHANGELOG.md
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS

%files debug
%defattr(-,root,wheel,-)
%dir %{debug_path}
%{debug_path}/symbols/

%files debugsrc
%defattr(-,root,wheel,-)
%{debug_path}/source/
