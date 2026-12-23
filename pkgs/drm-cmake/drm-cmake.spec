# SPEC file for drm-cmake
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
# ODTS Task: #15
#   https://github.com/Nijida-Studio/Daruma-Project/issues/15

%global cmake_series 4.5

Name:           drm-cmake
Version:        4.5.1
Release:        3
Summary:        Cross-platform build system generator and build tools
License:        BSD-3-Clause AND LicenseRef-CMake-Bundled-Libraries
URL:            https://cmake.org/
Source0:        https://github.com/Kitware/CMake/releases/download/v%{version}/cmake-%{version}.tar.gz
# Source0 SHA256: a79bf33cbe05686fdf79c2bbbcfe5e8e62ad16d3d540fa737cbedfeed41fb69e

Requires:       daruma-skeleton
Requires:       drm-libarchive
Requires:       drm-zlib
Requires:       drm-openssl
Requires:       drm-gcc >= 16.2.0
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-libarchive
BuildRequires:  drm-zlib
BuildRequires:  drm-openssl
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}

Provides:       cmake = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%description
CMake generates native build systems and includes the cmake, ctest and
cpack command-line tools. This bootstrap package uses Daruma's libarchive,
zlib and OpenSSL and builds the remaining utility libraries from the
upstream source bundle. No existing CMake installation, Qt or curses UI
is required. The package is intended for Stage 1 of the Daruma bootstrap.

%prep
%setup -q -n cmake-%{version}
# ODTS #104: use the upstream NXGetArchInfo fallback without the Clang builtin.
/usr/bin/sed -i '' 's/^#if __MAC_OS_X_VERSION_MIN_REQUIRED >= 130000$/#if __MAC_OS_X_VERSION_MIN_REQUIRED >= 130000 \&\& __has_builtin(__builtin_available)/' Source/cmMachO.cxx
test "$(/usr/bin/grep -c '__has_builtin(__builtin_available)' Source/cmMachO.cxx)" = 2

# ODTS #104: retain Apple SecTrust without pulling in unrelated XPC headers.
for file in Utilities/cmcurl/lib/vtls/apple.c Utilities/cmcurl/lib/vtls/vtls.c; do
    /usr/bin/sed -i '' '/^#include <Security\/Security.h>$/c\
#include <Security/SecCertificate.h>\
#include <Security/SecPolicy.h>\
#include <Security/SecTrust.h>
' "$file"
    grep -F '#include <Security/SecTrust.h>' "$file"
done

# ODTS #104: the Xcode generator only needs LSOpenCFURLRef from LaunchServices.
/usr/bin/sed -i '' 's|<ApplicationServices/ApplicationServices.h>|<CoreServices/../Frameworks/LaunchServices.framework/Headers/LSOpen.h>|' Source/cmGlobalXCodeGenerator.cxx
grep -F 'Headers/LSOpen.h' Source/cmGlobalXCodeGenerator.cxx

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
unset CMAKE_PREFIX_PATH CMAKE_MODULE_PATH CMAKE_TOOLCHAIN_FILE CMAKE_GENERATOR
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG="%{__pkg_config}"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"

# Limit parallelism to avoid memory exhaustion on Apple Silicon laptops.
# The built-in bootstrap compiler is used rather than any external CMake.
./bootstrap \
    --prefix="%{_prefix}" \
    --bindir=bin \
    --datadir=share/cmake-%{cmake_series} \
    --docdir=share/doc/packages/%{name} \
    --mandir=share/man \
    --parallel=4 \
    --no-qt-gui \
    --no-system-libs \
    --no-system-curl \
    --system-libarchive \
    --system-zlib \
    -- \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_OSX_ARCHITECTURES=arm64 \
    -DCMAKE_OSX_SYSROOT="$SDKROOT" \
    -DCMAKE_PREFIX_PATH="%{_prefix}" \
    -DCMAKE_IGNORE_PREFIX_PATH=/opt/homebrew \
    -DCMAKE_INSTALL_RPATH_USE_LINK_PATH=OFF \
    -DCMAKE_MAKE_PROGRAM=%{__make} \
    -DPKG_CONFIG_EXECUTABLE="%{__pkg_config}" \
    -DCMAKE_USE_OPENSSL=ON \
    -DOPENSSL_ROOT_DIR="%{_prefix}" \
    -DOPENSSL_USE_STATIC_LIBS=FALSE \
    -DOPENSSL_INCLUDE_DIR="%{_includedir}" \
    -DOPENSSL_SSL_LIBRARY="%{_libdir}/libssl.dylib" \
    -DOPENSSL_CRYPTO_LIBRARY="%{_libdir}/libcrypto.dylib" \
    -DZLIB_ROOT="%{_prefix}" \
    -DZLIB_INCLUDE_DIR="%{_includedir}" \
    -DZLIB_LIBRARY="%{_libdir}/libz.dylib" \
    -DLibArchive_INCLUDE_DIR="%{_includedir}" \
    -DLibArchive_LIBRARY="%{_libdir}/libarchive.dylib" \
    -DBUILD_TESTING=OFF \
    -DBUILD_CursesDialog=OFF \
    -DBUILD_QtDialog=OFF \
    -DSPHINX_MAN=OFF \
    -DSPHINX_HTML=OFF

%{__make} -j4

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
DESTDIR="%{buildroot}" ./bin/cmake --install .

# Preserve original notices for bundled dependencies with their paths.
licenses="%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -d "$licenses"
/usr/bin/install -m 0644 LICENSE.rst "$licenses/"
cp -R Licenses "$licenses/"
/usr/bin/find Utilities -type f \( -iname 'license*' -o -iname 'copying*' -o -iname 'copyright*' -o -iname 'notice*' \) -print |
while IFS= read -r notice; do
    dest="$licenses/$notice"
    /usr/bin/install -d "$(dirname "$dest")"
    /usr/bin/install -m 0644 "$notice" "$dest"
done

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
unset CMAKE_PREFIX_PATH CMAKE_MODULE_PATH CMAKE_TOOLCHAIN_FILE CMAKE_GENERATOR
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
cmake="%{buildroot}%{_bindir}/cmake"
ctest="%{buildroot}%{_bindir}/ctest"
cpack="%{buildroot}%{_bindir}/cpack"
"$cmake" --version | /usr/bin/grep -F "cmake version %{version}"
"$ctest" --version | /usr/bin/grep -F "ctest version %{version}"
"$cpack" --version | /usr/bin/grep -F "cpack version %{version}"

# Confirm the installed-layout binary and modules can generate and
# build a native Apple Silicon program and that CTest can run it.
mkdir -p daruma-cmake-test
cat > daruma-cmake-test/CMakeLists.txt <<'CMAKE'
cmake_minimum_required(VERSION 3.18)
project(daruma_test LANGUAGES C)
enable_testing()
add_executable(daruma-test main.c)
add_test(NAME daruma-test COMMAND daruma-test)
CMAKE
cat > daruma-cmake-test/main.c <<'C'
int main(void) { return 0; }
C
"$cmake" -S daruma-cmake-test -B daruma-cmake-test/build \
    -G "Unix Makefiles" \
    -DCMAKE_C_COMPILER=%{__cc} \
    -DCMAKE_MAKE_PROGRAM=%{__make} \
    -DCMAKE_OSX_ARCHITECTURES=arm64 \
    -DCMAKE_OSX_SYSROOT="$SDKROOT"
"$cmake" --build daruma-cmake-test/build
"$ctest" --test-dir daruma-cmake-test/build --output-on-failure
test "$(/usr/bin/lipo -archs daruma-cmake-test/build/daruma-test)" = arm64

for binary in "$cmake" "$ctest" "$cpack"; do
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    linked_libraries="$(/usr/bin/otool -L "$binary" | /usr/bin/sed '1d')"
    printf '%%s\n' "$linked_libraries"
    if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/'; then
        echo "Unexpected dependency: $binary" >&2
        exit 1
    fi
done
# CMake's archive support and bundled curl must use our external libraries.
/usr/bin/otool -L "$cmake" | /usr/bin/grep -F "%{_libdir}/libarchive."
/usr/bin/otool -L "$cmake" | /usr/bin/grep -F "%{_libdir}/libssl."
/usr/bin/otool -L "$cmake" | /usr/bin/grep -F "%{_libdir}/libcrypto."
/usr/bin/otool -L "$cmake" | /usr/bin/grep -F "%{_libdir}/libz."

%files
%defattr(-,root,wheel,-)
%{_bindir}/cmake
%{_bindir}/ctest
%{_bindir}/cpack
%{_datadir}/cmake-%{cmake_series}/
%{_datadir}/aclocal/cmake.m4
%{_datadir}/vim/vimfiles/indent/cmake.vim
%{_datadir}/vim/vimfiles/syntax/cmake.vim
%{_datadir}/emacs/site-lisp/cmake-mode.el
%{_datadir}/bash-completion/completions/cmake
%{_datadir}/bash-completion/completions/ctest
%{_datadir}/bash-completion/completions/cpack
%doc %{_defaultdocdir}/packages/%{name}/
%license %{_defaultlicensedir}/%{name}/
