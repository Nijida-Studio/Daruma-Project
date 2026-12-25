# SPEC file for drm-brotli
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #191
# https://github.com/Nijida-Studio/Daruma-Project/issues/191

Name:           drm-brotli
Version:        1.2.1
Release:        1
Summary:        Brotli lossless compression tools and libraries
License:        MIT
URL:            https://github.com/google/brotli
Source0:        https://github.com/google/brotli/archive/refs/tags/v%{version}.tar.gz#/brotli-%{version}.tar.gz
# Source0 SHA256: 98d35d11a78dc453aebb7d10c3748f3f73ff78c8267c0dc697b8631f67bf7e8f
Source1:        https://github.com/google/brotli/releases/download/v%{version}/testdata.txz#/brotli-%{version}-testdata.txz
# Source1 SHA256: 00a4375c03b7cf6bdb71ecb9ad6bec847f23affd52f27e75270efaf720219589
Source99:       daruma-dsym.sh
# Source99 SHA256: fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-cmake
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  drm-xz
Provides:       brotli = %{version}-%{release}
Provides:       libbrotli = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native Brotli command-line tool and shared encoder, decoder and common libraries.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}

%description devel
Headers, static libraries, unversioned shared-library links, pkg-config metadata
and API reference manuals for Brotli development.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
%setup -q -n brotli-%{version}
# Stage the version-matched upstream fixture archive before CMake configures.
# Missing files would otherwise silently reduce the test inventory.
%{__tar} -xf "%{SOURCE1}"

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
unset CMAKE_PREFIX_PATH CMAKE_MODULE_PATH CMAKE_TOOLCHAIN_FILE CMAKE_GENERATOR
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source"
%{_bindir}/cmake -S . -B build -G 'Unix Makefiles' \
    -DCMAKE_C_COMPILER="%{__cc}" \
    -DCMAKE_MAKE_PROGRAM="%{__make}" \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DCMAKE_C_FLAGS_RELWITHDEBINFO='-O2 -g -DNDEBUG' \
    -DCMAKE_OSX_ARCHITECTURES=arm64 \
    -DCMAKE_OSX_SYSROOT="$SDKROOT" \
    -DCMAKE_INSTALL_PREFIX="%{_prefix}" \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_INSTALL_MANDIR=share/man \
    -DCMAKE_INSTALL_NAME_DIR="%{_libdir}" \
    -DCMAKE_INSTALL_RPATH_USE_LINK_PATH=OFF \
    -DCMAKE_IGNORE_PREFIX_PATH=/opt/homebrew \
    -DBUILD_SHARED_LIBS=ON -DBROTLI_BUILD_FOR_PACKAGE=ON \
    -DBROTLI_BUILD_TOOLS=ON -DBROTLI_DISABLE_TESTS=OFF
%{_bindir}/cmake --build build --parallel 4

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
DESTDIR="%{buildroot}" %{_bindir}/cmake --install build
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README.md CHANGELOG.md "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# Check that the unmodified CMake suite schedules every expected input.
for input in tests/testdata/alice29.txt tests/testdata/asyoulik.txt tests/testdata/lcet10.txt tests/testdata/plrabn12.txt c/enc/encode.c c/common/dictionary.h c/dec/decode.c; do
  test -s "$input"
  for quality in 1 6 9 11; do echo "roundtrip/$input/$quality"; done
done > expected-tests.txt
find tests/testdata -type f -name '*.compressed*' | while IFS= read -r input; do
  plain=$(printf '%%s\n' "$input" | sed -E 's/([a-zA-Z0-9.]+)\.compressed(\.[0-9]+)?$/\1/')
  if test -f "$plain"; then echo "compatibility/$input"; fi
done >> expected-tests.txt
LC_ALL=C sort -o expected-tests.txt expected-tests.txt
test "$(grep -c '^roundtrip/' expected-tests.txt)" = 28
test "$(grep -c '^compatibility/' expected-tests.txt)" = 45
%{_bindir}/ctest --test-dir build -N | tee scheduled-tests.log
sed -nE 's/^[[:space:]]*Test +#[0-9]+: (.*)$/\1/p' scheduled-tests.log | LC_ALL=C sort > scheduled-tests.txt
cmp expected-tests.txt scheduled-tests.txt
%{_bindir}/ctest --test-dir build --output-on-failure --no-tests=error

# Confirm native architecture and intended installation linkage.
for binary in "%{buildroot}%{_bindir}/brotli" "%{buildroot}%{_libdir}/"libbrotli*.dylib; do
  test "$(/usr/bin/lipo -archs "$binary")" = arm64
  /usr/bin/otool -L "$binary"
  if /usr/bin/otool -L "$binary" | grep -q /opt/homebrew; then exit 1; fi
done
for library in common dec enc; do
  test -f "%{buildroot}%{_libdir}/libbrotli$library-static.a"
  test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libbrotli$library-static.a")" = arm64
done

%files
%defattr(-,root,wheel,-)
%{_bindir}/brotli
%{_libdir}/libbrotlicommon.[0-9]*.dylib
%{_libdir}/libbrotlidec.[0-9]*.dylib
%{_libdir}/libbrotlienc.[0-9]*.dylib
%{_mandir}/man1/brotli.1*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%doc %{_defaultdocdir}/packages/%{name}/CHANGELOG.md
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/brotli/
%{_libdir}/libbrotlicommon.dylib
%{_libdir}/libbrotlidec.dylib
%{_libdir}/libbrotlienc.dylib
%{_libdir}/libbrotli*-static.a
%{_libdir}/pkgconfig/libbrotli*.pc
%{_mandir}/man3/constants.h.3*
%{_mandir}/man3/decode.h.3*
%{_mandir}/man3/encode.h.3*
%{_mandir}/man3/types.h.3*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
