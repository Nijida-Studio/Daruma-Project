# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# ODTS Task: #269
#   https://github.com/Nijida-Studio/Daruma-Project/issues/269

Name:           drm-c-ares
Version:        1.34.9
Release:        1
Summary:        Native asynchronous DNS resolver library
License:        MIT
URL:            https://c-ares.org/
Source0:        https://github.com/c-ares/c-ares/releases/download/v%{version}/c-ares-%{version}.tar.gz
Source99:       daruma-dsym.sh
# Offline-only fixture changes: keep every original assertion; local sockets.
Patch0:         c-ares-1.34.9-local-test-fixtures.patch
# Use the precise public SDK header defining the two reachability flags.
# Avoid unrelated XPC header attributes unsupported by GCC.
Patch1:         c-ares-1.34.9-darwin-sdk-header.patch
# Source0 SHA256: 9364b70a12eb59a06830fb488d9357f90100dff0d98b23ea3593a183d43e6f2f
# Detached release signature verified against official Brad House primary key
# DA7D64E4C82C6294CB73A20E22E3D13B5411B7CA.

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-cmake
BuildRequires:  drm-googletest-devel
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__patch}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}
Provides:       c-ares = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native c-ares asynchronous DNS library and command-line clients for
Apple Silicon macOS.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Provides:       c-ares-devel = %{version}-%{release}

%description devel
Public headers, static library, shared-library links, CMake and pkg-config
metadata and API documentation for c-ares.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' 9364b70a12eb59a06830fb488d9357f90100dff0d98b23ea3593a183d43e6f2f '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n c-ares-%{version}
%patch -P 0 -p1
%patch -P 1 -p1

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
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source"
export CXXFLAGS="$CFLAGS"
%{_bindir}/cmake -S . -B build -G 'Unix Makefiles' \
    -DCMAKE_C_COMPILER="$CC" -DCMAKE_CXX_COMPILER="$CXX" \
    -DCMAKE_CXX_STANDARD=17 \
    -DCMAKE_MAKE_PROGRAM="%{__make}" \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DCMAKE_C_FLAGS_RELWITHDEBINFO='-O2 -g -DNDEBUG' \
    -DCMAKE_CXX_FLAGS_RELWITHDEBINFO='-O2 -g -DNDEBUG' \
    -DCMAKE_OSX_ARCHITECTURES=arm64 \
    -DCMAKE_OSX_SYSROOT="$SDKROOT" \
    -DCMAKE_INSTALL_PREFIX="%{_prefix}" \
    -DCMAKE_INSTALL_LIBDIR=lib -DCMAKE_INSTALL_MANDIR=share/man \
    -DCMAKE_INSTALL_NAME_DIR="%{_libdir}" \
    -DCMAKE_INSTALL_RPATH_USE_LINK_PATH=OFF \
    -DCMAKE_IGNORE_PREFIX_PATH=/opt/homebrew \
    -DCARES_STATIC=ON -DCARES_STATIC_PIC=ON -DCARES_SHARED=ON \
    -DCARES_SYMBOL_HIDING=ON -DCARES_THREADS=ON \
    -DCARES_BUILD_TOOLS=ON -DCARES_BUILD_TESTS=ON \
    -DCARES_BUILD_CONTAINER_TESTS=OFF
%{_bindir}/cmake --build build --parallel 1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
DESTDIR="%{buildroot}" %{_bindir}/cmake --install build
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README.md RELEASE-NOTES.md AUTHORS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 LICENSE.md "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
# Use the upstream-documented offline filter. Restrict outbound IP to
# localhost additionally for accidental external DNS. Never modify system DNS.
cat > daruma-loopback.sb <<'SB'
(version 1)
(allow default)
(deny network-outbound (remote ip))
(allow network-outbound (remote ip "localhost:*"))
SB
/usr/bin/sandbox-exec -f daruma-loopback.sb build/bin/arestest --gtest_list_tests > all-tests.txt
/usr/bin/sandbox-exec -f daruma-loopback.sb build/bin/arestest --gtest_filter=-'*.Live*' --gtest_list_tests > offline-tests.txt
# Report exactly how many GoogleTest registrations are deliberately offline.
test "$(find test/fuzzinput -type f | wc -l | tr -d ' ')" = 74
test "$(find test/fuzznames -type f | wc -l | tr -d ' ')" = 45
printf 'All registered tests: '
grep -c '^  [^ ]' all-tests.txt
printf 'Offline tests: '
grep -c '^  [^ ]' offline-tests.txt
export GTEST_FILTER='-*.Live*'
/usr/bin/sandbox-exec -f daruma-loopback.sb %{_bindir}/ctest --test-dir build -j1 -V --output-on-failure --no-tests=error
unset GTEST_FILTER
test -s all-tests.txt
test -s offline-tests.txt
test -s build/Testing/Temporary/LastTest.log

# Check true package artifacts with native compiler and pkgconf.
for binary in "%{buildroot}%{_bindir}/adig" "%{buildroot}%{_bindir}/ahost" "%{buildroot}%{_libdir}/libcares.dylib"; do
  test "$(/usr/bin/lipo -archs "$binary")" = arm64
  /usr/bin/otool -L "$binary"
  if /usr/bin/otool -L "$binary" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
done
/usr/bin/otool -D "%{buildroot}%{_libdir}/libcares.dylib" | grep -Fx '%{_libdir}/libcares.2.dylib'
test "$(/usr/bin/lipo -archs '%{buildroot}%{_libdir}/libcares.a')" = arm64
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig"
export PKG_CONFIG_SYSROOT_DIR="%{buildroot}"
test "$(%{_bindir}/pkgconf --modversion libcares)" = '%{version}'
cat > daruma-cares-check.c <<'C'
#include <ares.h>
#include <assert.h>
#include <string.h>
#include <netinet/in.h>
#include <arpa/inet.h>
static void checked(void *arg, int status, int timeouts, struct ares_addrinfo *res) {
  struct sockaddr_in *address;
  assert(status == ARES_SUCCESS && timeouts == 0);
  assert(res && res->nodes && res->nodes->ai_family == AF_INET);
  address = (struct sockaddr_in *)res->nodes->ai_addr;
  assert(address->sin_addr.s_addr == htonl(INADDR_LOOPBACK));
  assert(address->sin_port == htons(80));
  *(int *)arg = 1;
  ares_freeaddrinfo(res);
}
int main(void) {
  int done = 0;
  struct ares_addrinfo_hints hints = {0};
  ares_channel_t *channel = 0;
  assert(strcmp(ares_version(0), "1.34.9") == 0);
  assert(ares_threadsafety());
  assert(ares_library_init(ARES_LIB_INIT_ALL) == ARES_SUCCESS);
  assert(ares_init(&channel) == ARES_SUCCESS);
  assert(ares_set_servers_csv(channel, "127.0.0.1:53001") == ARES_SUCCESS);
  hints.ai_family = AF_INET;
  hints.ai_flags = ARES_AI_NUMERICHOST;
  ares_getaddrinfo(channel, "127.0.0.1", "80", &hints, checked, &done);
  assert(done);
  ares_destroy(channel);
  ares_library_cleanup();
  return 0;
}
C
"$CC" $(%{_bindir}/pkgconf --cflags libcares) daruma-cares-check.c $(%{_bindir}/pkgconf --libs libcares) -o daruma-cares-check
/usr/bin/otool -L daruma-cares-check | grep -F '%{_libdir}/libcares.2.dylib'
/usr/bin/sandbox-exec -f daruma-loopback.sb /bin/sh -c 'DYLD_LIBRARY_PATH="$1" exec ./daruma-cares-check' sh "%{buildroot}%{_libdir}"
static_flags=$(%{_bindir}/pkgconf --static --libs libcares | sed 's|-lcares|%{buildroot}%{_libdir}/libcares.a|')
"$CC" $(%{_bindir}/pkgconf --static --cflags libcares) daruma-cares-check.c $static_flags -o daruma-cares-check-static
if /usr/bin/otool -L daruma-cares-check-static | grep -F libcares; then exit 1; fi
/usr/bin/sandbox-exec -f daruma-loopback.sb ./daruma-cares-check-static

%files
%defattr(-,root,wheel,-)
%{_bindir}/adig
%{_bindir}/ahost
%{_libdir}/libcares.[0-9]*.dylib
%{_mandir}/man1/adig.1*
%{_mandir}/man1/ahost.1*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/*
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE.md

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/ares*.h
%{_libdir}/libcares.dylib
%{_libdir}/libcares.a
%{_libdir}/pkgconfig/libcares.pc
%{_libdir}/cmake/c-ares
%{_mandir}/man3/ares*.3*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
