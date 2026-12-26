# Daruma — a Nijida Studio project
# ODTS Task: #234
# https://github.com/Nijida-Studio/Daruma-Project/issues/234
# Integration tests and original failure record: #241–249, #257, #277–280, #287–292, #301, #302, #307, #312
# SPDX-License-Identifier: Apache-2.0

%global _smp_build_ncpus 4
%global app /opt/daruma.opt/rust
%global llvm_commit 92e03afdfa564c44fe05fac9cc43180df9a9859d
%global tidy_version 5.8.0
%global yaml_version 6.0.5
%global triple aarch64-apple-darwin
%global core_tools rustc cargo rustdoc rust-lldb
%global dev_tools rustfmt cargo-fmt cargo-clippy clippy-driver rust-analyzer
Name:           drm-rust
Version:        1.101.0
Release:        1
ExclusiveArch:  aarch64
Summary:        Native Rust compiler, standard library and toolchain
License:        (MIT OR Apache-2.0) AND (Apache-2.0 WITH LLVM-exception) AND LicenseRef-Rust-Bundled-Libraries
URL:            https://www.rust-lang.org/
Source0:        https://static.rust-lang.org/dist/rustc-1.101.0-src.tar.xz
Source1:        https://static.rust-lang.org/dist/rustc-1.101.0-src.tar.xz.asc
Source2:        https://static.rust-lang.org/rust-key.gpg.ascii
Source3:        https://static.rust-lang.org/dist/channel-rust-1.101.0.toml
Source4:        https://static.rust-lang.org/dist/channel-rust-1.101.0.toml.asc
Source5:        https://static.rust-lang.org/dist/2026-11-12/rustc-1.100.0-aarch64-apple-darwin.tar.xz
Source6:        https://static.rust-lang.org/dist/2026-11-12/rust-std-1.100.0-aarch64-apple-darwin.tar.xz
Source7:        https://static.rust-lang.org/dist/2026-11-12/cargo-1.100.0-aarch64-apple-darwin.tar.xz
Source8:        https://static.rust-lang.org/dist/2026-11-12/rustc-1.100.0-aarch64-apple-darwin.tar.xz.asc
Source9:        https://static.rust-lang.org/dist/2026-11-12/rust-std-1.100.0-aarch64-apple-darwin.tar.xz.asc
Source10:        https://static.rust-lang.org/dist/2026-11-12/cargo-1.100.0-aarch64-apple-darwin.tar.xz.asc
Source11:        https://static.rust-lang.org/dist/2026-11-12/channel-rust-1.100.0.toml
Source12:        https://static.rust-lang.org/dist/2026-11-12/channel-rust-1.100.0.toml.asc
# Rust source archives omit third-party/unittest and LLVM .ll, .s and .td tests.
# Restore only missing files using the exact gitlink of the signed Rust release.
Source13:       https://codeload.github.com/rust-lang/llvm-project/tar.gz/%{llvm_commit}#/llvm-project-%{llvm_commit}.tar.gz
# Test-only tools. The preinstalled Tidy predates support for HTML5.
Source14:       https://codeload.github.com/htacg/tidy-html5/tar.gz/refs/tags/%{tidy_version}#/tidy-html5-%{tidy_version}.tar.gz
Source15:       https://files.pythonhosted.org/packages/e8/84/61687654a726c5a28b92f74c70745ee9bf769167e0222135399fe183abbe/pyyaml-%{yaml_version}.tar.gz
Source99:       daruma-rust.py
# The official release, both manifests and all stage0 archives were authenticated
# against Rust key 108F66205EAEB0AAA8DD5E1C85AB96E6FA1BE5FE before staging.
# Keep the signed originals with the exact input digests in the source RPM.
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-rpm
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-cmake
BuildRequires:  drm-coreutils
BuildRequires:  drm-findutils
BuildRequires:  drm-diffutils
BuildRequires:  drm-bash
BuildRequires:  drm-gawk
BuildRequires:  drm-sed
BuildRequires:  drm-grep
BuildRequires:  drm-perl
BuildRequires:  drm-python-pygments
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-zstd-devel
BuildRequires:  drm-openssl-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-sqlite
BuildRequires:  drm-curl-devel >= 8.24.0-3
BuildRequires:  drm-libssh2-devel >= 1.11.1
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__xz}
BuildRequires:  /usr/bin/clang
BuildRequires:  /usr/bin/clang++
BuildRequires:  /usr/bin/xcrun
BuildRequires:  /usr/bin/otool
BuildRequires:  /usr/bin/lipo
Requires:       daruma-skeleton
Requires(pre):  drm-rpm
Requires(pre):  drm-coreutils
Requires(preun): drm-coreutils
Requires:       daruma-base-system
Requires:       drm-zstd
Requires:       drm-zlib
Requires:       drm-openssl
Requires:       drm-libiconv
Requires:       drm-sqlite
Requires:       drm-curl >= 8.24.0-3
Requires:       drm-libssh2 >= 1.11.1
Provides:       rust = %{version}-%{release}
Provides:       rustc = %{version}-%{release}
Provides:       cargo = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native Rust compiler, standard library, Cargo and rustdoc for Daruma on
Apple Silicon. The source-built LLVM supports AArch64, WebAssembly and X86.
The installed standard library targets aarch64-apple-darwin. The verified
initial toolchain is used only for bootstrap.

%package devel
Summary:        Rust development tools and standard library sources
Requires(pre):  drm-rpm
Requires(pre):  drm-coreutils
Requires(preun): drm-coreutils
Requires:       %{name} = %{version}-%{release}

%description devel
Rust Analyzer, Clippy, rustfmt, their Cargo subcommands, LLVM tools and
the matching standard library sources for editor integration and development.

%package doc
Summary:        Offline Rust documentation
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description doc
Local documentation, books and standard library reference for Rust.

%package debug
Summary:        Native Rust dSYM bundles and matching debug sources
Requires:       %{name} = %{version}-%{release}
Requires:       %{name}-devel = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching Mach-O symbols, UUID index, LLDB source mappings and the exact
compiled and generated sources used by this build.

%prep
set -eu
# These Apple developer tools are needed until native replacements are validated.
for tool in codesign dsymutil dwarfdump file install_name_tool lldb nm shasum strip; do
    test -x "/usr/bin/$tool"
done
printf '%%s  %%s\n' cbf1722005834f9a35d2154c8030a20a948da03c5299d6aa33dbca82ea43a04a '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' d3e33766c09fe5b7323940fb7b5821aba44e9103cd119341313c4f01c02f5bab '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' e54b09a439647e006b4831eec9785cbaaf3e07ab371c3a6ee6a68e1bdb9fbc6b '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' b750ac42a1da37e4f7cb272b27926dccfd7832a5c502ec5706a4bb9c6e1f441f '%{SOURCE3}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' a0635de7a23d71abe3b30412acaa44a56f0e36ee1444c15a0e110fbaa2ba1425 '%{SOURCE4}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 3fcd7f1709f62dda58bf4db2dcfd630a451e750aadaaa551a21cc4a627a37b4c '%{SOURCE5}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 9345645b6f56eea28bf8cc2c0f628a61d507a688f91c1bec5ae6bfad216a16c7 '%{SOURCE6}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 7e18265d2d2cda8dec6cac4d0faa3bbafe927b401e5185350abc7d669f9adafb '%{SOURCE7}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' ed866797942731bf2db897491bfd1176c7c5b6befa4367dd48a5bdb237fa125f '%{SOURCE8}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 76d047cbbee0a91dc6bacfa1577be2aad1326cbed8d71daaf88a475d363421ca '%{SOURCE9}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 55913b99fb43d6d4bc4a766480d16df2336cdc4c4f54332a77e612036af24b66 '%{SOURCE10}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 3051e859570f64a8c5acb9d09e87425db52c7d97287c67e8f6d57d7d34ef9258 '%{SOURCE11}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' d308a576b5a87e3b554f592264ae06effc8647b7d66c893363b3a664fc650df9 '%{SOURCE12}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 9ec56a14f2084a24b68467628e83637e13675c15bb67fa96f8dbdd294a41b7e0 '%{SOURCE13}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 59c86d5b2e452f63c5cdb29c866a12a4c55b1741d7025cf2f3ce0cde99b0660e '%{SOURCE14}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 0a4ff1cc504d5eb9d6b29df2b701379809d9a98a6d30c09a0ae135feb9b3b5f4 '%{SOURCE15}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' e601909bc656d784e3aa6e77e9facb3f993b6f1c9008dfc59e4cbb8ae0e9921d '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
# Cargo compiles its test root into the integration suite. A long path
# truncates libcurl's missing-file diagnostic in the DBS workspace (#312).
%setup -q -c -T -n rust
%{__tar} -xof '%{SOURCE0}' --strip-components=1
test -f .cargo/config.toml
test -d vendor
test -f src/llvm-project/llvm/CMakeLists.txt
test ! -e src/llvm-project/third-party/unittest
test "$(find src/llvm-project/llvm/test -type f | wc -l)" -eq 13312
llvm_root=llvm-project-%{llvm_commit}
%{__tar} -xkf '%{SOURCE13}' -C src/llvm-project --strip-components=1 \
    "$llvm_root/third-party/unittest" "$llvm_root/llvm/test/*.ll" \
    "$llvm_root/llvm/test/*.s" "$llvm_root/llvm/test/*.td"
mkdir -p build/daruma-tests
%{__tar} -xf '%{SOURCE14}' -C build/daruma-tests
%{__tar} -xf '%{SOURCE15}' -C build/daruma-tests
# Temporary python.org bootstrap pending native Python #171.
test -x %{_bindir}/python3
%{_bindir}/python3 -I -B '%{SOURCE99}' sources src/llvm-project build/daruma-tests/tidy-html5-%{tidy_version}
mkdir -p build/cache/2026-11-12
ln -s '%{SOURCE5}' build/cache/2026-11-12/rustc-1.100.0-aarch64-apple-darwin.tar.xz
ln -s '%{SOURCE6}' build/cache/2026-11-12/rust-std-1.100.0-aarch64-apple-darwin.tar.xz
ln -s '%{SOURCE7}' build/cache/2026-11-12/cargo-1.100.0-aarch64-apple-darwin.tar.xz

# The Makefile generator uses the four-job build limit. Ninja pools do not apply.
# Give LLVM objects distinct archive names before rustc merges static libraries.
# Keep the Darwin linker's deterministic timestamps and the original object bytes.
cat > daruma-llvm-libtool <<'LIBTOOL'
#!/bin/sh
exec %{_bindir}/python3 -I -B '%{SOURCE99}' archive "$@"
LIBTOOL
chmod 0755 daruma-llvm-libtool
cat > daruma-cmake-providers.cmake <<'CMAKE'
set(CMAKE_IGNORE_PREFIX_PATH "/opt/homebrew" CACHE STRING "Daruma provider policy" FORCE)
set(CMAKE_SYSTEM_IGNORE_PREFIX_PATH "/opt/homebrew" CACHE STRING "Daruma provider policy" FORCE)
set(CMAKE_PREFIX_PATH "%{_prefix}" CACHE STRING "Daruma provider policy" FORCE)
set(CMAKE_FIND_USE_PACKAGE_REGISTRY FALSE CACHE BOOL "Daruma provider policy" FORCE)
set(CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY FALSE CACHE BOOL "Daruma provider policy" FORCE)
set(Python3_EXECUTABLE "%{_bindir}/python3" CACHE FILEPATH "Temporary non-Homebrew Python bootstrap" FORCE)
set(ZLIB_INCLUDE_DIR "%{_includedir}" CACHE PATH "Daruma zlib" FORCE)
set(ZLIB_LIBRARY "%{_libdir}/libz.dylib" CACHE FILEPATH "Daruma zlib" FORCE)
set(zstd_INCLUDE_DIR "%{_includedir}" CACHE PATH "Daruma zstd" FORCE)
set(zstd_LIBRARY "%{_libdir}/libzstd.dylib" CACHE FILEPATH "Daruma zstd" FORCE)
set(LLVM_USE_STATIC_ZSTD FALSE CACHE BOOL "Daruma shared zstd" FORCE)
# All native CMake subprojects must use the SDK reported by xcrun --sdk macosx.
set(CMAKE_OSX_SYSROOT "$ENV{SDKROOT}" CACHE PATH "Native SDK" FORCE)
# Keep optimized LLVM and LLD line tables for native dSYMs.
foreach(lang C CXX ASM)
  set(CMAKE_${lang}_FLAGS_RELEASE "-O3 -DNDEBUG -gline-tables-only -ffile-prefix-map=${CMAKE_CURRENT_LIST_DIR}=/rustc/llvm" CACHE STRING "Release with line tables" FORCE)
endforeach()
# compiler-rt probes all architectures accepted by ld, even for one Rust target.
set(DARWIN_osx_ARCHS "arm64" CACHE STRING "Daruma native compiler-rt target" FORCE)
# compiler-rt is linked into user programs. Keep the standard-library minimum
# independent of the host tool deployment target on the first CMake configure.
if(CMAKE_SOURCE_DIR MATCHES "/llvm-project/compiler-rt$")
  set(SANITIZER_MIN_OSX_VERSION "$ENV{MACOSX_STD_DEPLOYMENT_TARGET}" CACHE STRING "Daruma sanitizer minimum" FORCE)
endif()
if(CMAKE_SOURCE_DIR MATCHES "/llvm-project/llvm$")
  set(CMAKE_LIBTOOL "${CMAKE_CURRENT_LIST_DIR}/daruma-llvm-libtool" CACHE FILEPATH "LLVM archive names" FORCE)
endif()
# Standalone LLD otherwise appends LLVM_LIBRARY_DIR from its separate build tree.
if(CMAKE_SOURCE_DIR MATCHES "/llvm-project/lld$")
  set(CMAKE_INSTALL_RPATH "@loader_path/../lib" CACHE STRING "Private LLD search path" FORCE)
  set(CMAKE_BUILD_WITH_INSTALL_RPATH ON CACHE BOOL "Use the final LLD path" FORCE)
endif()
CMAKE
cat > daruma-env.sh <<'ENVIRONMENT'
set -eu
umask 022
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export CC=/usr/bin/clang CXX=/usr/bin/clang++
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH CMAKE_PREFIX_PATH CMAKE_GENERATOR
unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS CARGO_BUILD_TARGET RUSTUP_HOME RUSTC_WRAPPER RUSTC_WORKSPACE_WRAPPER
unset SDKROOT MACOSX_DEPLOYMENT_TARGET MACOSX_STD_DEPLOYMENT_TARGET UPDATE_EXPECT BLESS RUSTC RUSTDOC CARGO
unset RUSTUP_TOOLCHAIN RUSTC_BOOTSTRAP RUSTDOCFLAGS RUSTC_LOG RUST_TEST_THREADS LLVM_CONFIG
unset CMAKE_BUILD_TYPE CMAKE_OSX_ARCHITECTURES CMAKE_OSX_DEPLOYMENT_TARGET CMAKE_OSX_SYSROOT
unset LIT_FILTER LIT_FILTER_OUT LIT_OPTS LIT_XFAIL LIT_XFAIL_NOT LIT_NUM_SHARDS LIT_RUN_SHARD
unset LIT_UNSUPPORTED LIT_UNSUPPORTED_NOT GTEST_FILTER GTEST_TOTAL_SHARDS GTEST_SHARD_INDEX FILECHECK_OPTS
unset CARGO_PUBLIC_NETWORK_TESTS CARGO_TEST_PUBLIC_NETWORK CARGO_TEST_DISABLE_NIGHTLY CFG_DISABLE_CROSS_TESTS
unset RUSTC_BLESS TESTNAME SNAPSHOTS INSTA_UPDATE
unset PYTHONHOME PYTHONUSERBASE PYTHONSTARTUP VIRTUAL_ENV CONDA_PREFIX
unset CURL_STATIC LIBGIT2_NO_VENDOR LIBSSH2_SYS_USE_PKG_CONFIG ZLIB_STATIC OPENSSL_STATIC
unset DESTDIR MAKEFLAGS MFLAGS
export LIBRARY_PATH=%{_libdir} CMAKE_TOOLCHAIN_FILE="$PWD/daruma-cmake-providers.cmake"
SDKROOT=$(/usr/bin/xcrun --sdk macosx --show-sdk-path)
export SDKROOT
test -d "$SDKROOT"
export PKG_CONFIG="%{__pkg_config}" PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export OPENSSL_DIR="%{_prefix}" OPENSSL_NO_VENDOR=1
# Daruma host tools use the deployment baseline of the native provider RPMs.
# The standard library retains the upstream Apple Silicon minimum.
export MACOSX_DEPLOYMENT_TARGET=27.0 MACOSX_STD_DEPLOYMENT_TARGET=11.0
# Cargo and Daruma curl share one native SSH provider after #224 and #307.
# curl-sys selects the native library on Apple when curl-config reports HTTP2.
export LIBSQLITE3_SYS_USE_PKG_CONFIG=1 LIBSSH2_SYS_USE_PKG_CONFIG=1
%{_bindir}/curl-config --features | grep -Fx HTTP2
"$PKG_CONFIG" --atleast-version=1.11.1 libssh2
export CFLAGS_aarch64_apple_darwin="-ffile-prefix-map=$PWD=/rustc/4fe83d837d4fb63f0c49e9bf5c74ea07cb8ced25"
export CXXFLAGS_aarch64_apple_darwin="$CFLAGS_aarch64_apple_darwin"
export HOME="$PWD/daruma-home" CARGO_HOME="$PWD/daruma-cargo"
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$PWD/build/daruma-tests/pyyaml-%{yaml_version}/lib:%{_libdir}/daruma/python"
export CARGO_NET_OFFLINE=true CARGO_BUILD_JOBS=4 RAYON_NUM_THREADS=4 CMAKE_BUILD_PARALLEL_LEVEL=4
mkdir -p "$HOME" "$CARGO_HOME"
# Long socket paths fail SUN_LEN. An in-tree workspace also changes Cargo discovery.
# Cargo reads the path in failed-install diagnostics up to the first period.
daruma_tmp=$(mktemp -d /private/tmp/dr_XXXXXXXX)
test -d "$daruma_tmp"
readonly daruma_tmp
export TMPDIR="$daruma_tmp"
trap 'test -n "$daruma_tmp" && rm -rf -- "$daruma_tmp"' EXIT
# The release manifest strips lld-wrapper before a dSYM can be generated.
# Retain its line tables in the private build. Strip after UUID verification.
cat > "$TMPDIR/daruma-profile.toml" <<'WRAPPER'
[profile.release.package.lld-wrapper]
debug = 1
strip = false
WRAPPER
if test -e "$CARGO_HOME/config.toml"; then
    cmp "$TMPDIR/daruma-profile.toml" "$CARGO_HOME/config.toml"
else
    cp "$TMPDIR/daruma-profile.toml" "$CARGO_HOME/config.toml"
fi
mkdir -p "$TMPDIR/.cargo"
sed "s|^directory = \"vendor\"$|directory = \"$PWD/vendor\"|" .cargo/config.toml > "$TMPDIR/.cargo/config.toml"
grep -Fx "directory = \"$PWD/vendor\"" "$TMPDIR/.cargo/config.toml"
test -x %{_bindir}/python3
%{_bindir}/python3 -B -c 'import yaml, pygments.lexers.c_cpp, os, sys; print(sys.version, yaml.__version__, pygments.__version__, os.environ["SDKROOT"])'
ENVIRONMENT
cat > bootstrap.toml <<CONFIG
change-id = 163731
profile = "dist"
[build]
build = "aarch64-apple-darwin"
host = ["aarch64-apple-darwin"]
target = ["aarch64-apple-darwin"]
python = "%{_bindir}/python3"
submodules = false
vendor = true
locked-deps = true
jobs = 4
extended = true
tools = ["cargo", "clippy", "rustdoc", "rustfmt", "rust-analyzer", "rust-analyzer-proc-macro-srv", "rust-src"]
profiler = true
sanitizers = true
docs = true

[llvm]
download-ci-llvm = false
ninja = false
# Keep a single native Rust target. The WebAssembly analyzer compares x86 DWARF.
targets = "AArch64;WebAssembly;X86"
experimental-targets = ""
libzstd = true
tests = true
# CMake's Darwin framework and library discovery can otherwise find Homebrew
# even with a restricted PATH. Select the verified native providers.
build-config = { LLVM_LIT_ARGS = "-sv -j 4", CMAKE_TOOLCHAIN_FILE = "$PWD/daruma-cmake-providers.cmake" }

[rust]
channel = "stable"
remap-debuginfo = true
download-rustc = false
incremental = false
debuginfo-level = 1
lld = true
llvm-tools = true

[target.aarch64-apple-darwin]
cc = "/usr/bin/clang"
cxx = "/usr/bin/clang++"
linker = "/usr/bin/clang"

[install]
prefix = "%{app}"
sysconfdir = "etc"
mandir = "man"
CONFIG

%build
. ./daruma-env.sh
# Temporary Apple Clang and libc++ bootstrap until Daruma LLVM/Clang #235.
/usr/bin/clang --version
/usr/bin/clang++ --version
%{_bindir}/python3 x.py build --stage 2 --jobs 4
%{_bindir}/python3 -B '%{SOURCE99}' configuration '%{_prefix}'

%install
. ./daruma-env.sh
test -n "%{buildroot}" && test "%{buildroot}" != /
mkdir -p "%{buildroot}"
DESTDIR="%{buildroot}" %{_bindir}/python3 x.py install --stage 2 --jobs 4
# Preserve the individual licenses in addition to the upstream Rust notices.
licenses="%{buildroot}%{app}/share/doc/rustc/native-licenses"
mkdir -p "$licenses"
install -m 0644 src/llvm-project/llvm/LICENSE.TXT "$licenses/LLVM"
install -m 0644 vendor/libgit2-sys-0.18.7+1.9.6/libgit2/COPYING "$licenses/libgit2"
install -m 0644 vendor/curl-sys-0.4.90+curl-8.21.0/curl/COPYING "$licenses/curl"
install -m 0644 vendor/libnghttp2-sys-0.1.13+1.68.1/nghttp2/COPYING "$licenses/nghttp2"
install -m 0644 vendor/libssh2-sys-0.3.4/libssh2/COPYING "$licenses/libssh2"
# Generate symbols before testing can replace any compiler object files.
# The same staging step regenerates both reports from the offline Cargo metadata.
%{_bindir}/python3 -B '%{SOURCE99}' stage '%{buildroot}' '%{app}' '%{_prefix}' '%{debug_path}'

%check
. ./daruma-env.sh
tidy_src="$PWD/build/daruma-tests/tidy-html5-%{tidy_version}"
tidy_build="$PWD/build/daruma-tests/tidy-build"
env -u CMAKE_TOOLCHAIN_FILE CC=%{_bindir}/gcc-16 CXX=%{_bindir}/g++-16 \
    %{_bindir}/cmake -S "$tidy_src" -B "$tidy_build" \
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5 -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_COMPILER=%{_bindir}/gcc-16 -DCMAKE_CXX_COMPILER=%{_bindir}/g++-16 \
    -DCMAKE_C_STANDARD=11 -DBUILD_SHARED_LIB=OFF -DCMAKE_MAKE_PROGRAM=%{_bindir}/make \
    -DCMAKE_IGNORE_PREFIX_PATH=/opt/homebrew -DCMAKE_SYSTEM_IGNORE_PREFIX_PATH=/opt/homebrew
env -u CMAKE_TOOLCHAIN_FILE %{_bindir}/cmake --build "$tidy_build" --parallel 4 --target tidy
test -x "$tidy_build/tidy"
"$tidy_build/tidy" -v
/usr/bin/file "$tidy_build/tidy"
/usr/bin/otool -L "$tidy_build/tidy"
test "$(/usr/bin/lipo -archs "$tidy_build/tidy")" = arm64
mkdir -p "$TMPDIR/bin"
ln -s "$tidy_build/tidy" "$TMPDIR/bin/tidy"
export PATH="$TMPDIR/bin:$PATH"
test "$(command -v tidy)" = "$TMPDIR/bin/tidy"
# Record all phase outcomes before failing the package on any unsuccessful suite.
# distcheck_plain_source_tarball uses unremapped test paths for file!() fixtures.
llvm_status=0
%{_bindir}/python3 -B '%{SOURCE99}' llvm || llvm_status=$?
# The production host deployment target would leak into both test clients
# and the two compiler libraries that ui-fulldeps adds to the stage2 sysroot.
test "$MACOSX_DEPLOYMENT_TARGET" = 27.0
test "$MACOSX_STD_DEPLOYMENT_TARGET" = 11.0
unset MACOSX_DEPLOYMENT_TARGET
rustfmt="%{buildroot}%{app}/bin/rustfmt"
test -x "$rustfmt"
daruma_rust_suite() {
    daruma_suite=$1
    shift
    echo "Daruma tests $daruma_suite start"
    daruma_result=0
    %{_bindir}/python3 x.py test --stage 2 --jobs 4 --no-fail-fast --force-rerun \
        --set rust.verbose-tests=true --set rust.remap-debuginfo=false \
        --set "build.rustfmt=\"$rustfmt\"" "$@" || daruma_result=$?
    echo "Daruma tests $daruma_suite end $daruma_result"
    return "$daruma_result"
}
rust_status=0
tools_status=0
stdarch_status=0
(
    # A standalone LLD build is outside the directory searched by the warning test.
    # Make the shipped executable available only inside the private LLVM tools directory.
    lld_src="%{buildroot}%{app}/lib/rustlib/%{triple}/bin/rust-lld"
    lld_alias="$PWD/build/%{triple}/llvm/bin/lld"
    test -x "$lld_src"
    test ! -e "$lld_alias"
    test ! -L "$lld_alias"
    test "$(/usr/bin/lipo -archs "$lld_src")" = arm64
    /usr/bin/shasum -a256 "$lld_src"
    ln -s "$lld_src" "$lld_alias"
    release_lld_alias() {
        if [ -L "$lld_alias" ] && [ "$(readlink "$lld_alias")" = "$lld_src" ]; then
            /bin/unlink "$lld_alias"
        else
            echo 'Unexpected LLVM lld alias state' >&2
            exit 86
        fi
    }
    trap release_lld_alias EXIT
    test -x "$lld_alias"
    printf 'Private lld for deployment warning test %%s\n' "$(readlink "$lld_alias")"
    daruma_rust_suite default || rust_status=$?
    if test "$rust_status" -eq 0; then
        %{_bindir}/python3 -B '%{SOURCE99}' deployment "%{buildroot}%{app}" || rust_status=$?
    fi
    echo "$rust_status" > "$TMPDIR/daruma-stage2-status"
)
rust_status=$(cat "$TMPDIR/daruma-stage2-status")
daruma_rust_suite tools src/tools/cargo src/tools/rustfmt src/tools/clippy || tools_status=$?
daruma_rust_suite stdarch stdarch-gen-check || stdarch_status=$?
echo "check-llvm exit $llvm_status, stage2 exit $rust_status, tools exit $tools_status, stdarch exit $stdarch_status"
%{_bindir}/python3 -I -B '%{SOURCE99}' verify-release '%{SOURCE0}' "$TMPDIR/verified-release.sha256"
%{_bindir}/python3 -B '%{SOURCE99}' check '%{buildroot}' '%{app}' '%{_prefix}' '%{debug_path}'
test "$llvm_status" -eq 0
test "$rust_status" -eq 0
test "$tools_status" -eq 0
test "$stdarch_status" -eq 0

%pre
for prog in %{core_tools}; do
    link="%{_bindir}/$prog"
    if test -e "$link" || test -L "$link"; then
        owner=$(%{_bindir}/rpm -qf --qf '%%{NAME}' "$link") || exit 1
        if test "$owner" != "%{name}" || test ! -L "$link" || \
           test "$(%{_bindir}/readlink "$link")" != "../../..%{app}/bin/$prog"; then
            echo "Refusing to overwrite an unrelated command $link" >&2
            exit 1
        fi
    fi
done

%preun
if test "$1" -eq 0; then
    for prog in %{core_tools}; do
        link="%{_bindir}/$prog"
        if test -e "$link" || test -L "$link"; then
            test -L "$link" && test "$(%{_bindir}/readlink "$link")" = "../../..%{app}/bin/$prog" || exit 1
        fi
    done
fi

%pre devel
for prog in %{dev_tools}; do
    link="%{_bindir}/$prog"
    if test -e "$link" || test -L "$link"; then
        owner=$(%{_bindir}/rpm -qf --qf '%%{NAME}' "$link") || exit 1
        if test "$owner" != "%{name}-devel" || test ! -L "$link" || \
           test "$(%{_bindir}/readlink "$link")" != "../../..%{app}/bin/$prog"; then
            echo "Refusing to overwrite an unrelated command $link" >&2
            exit 1
        fi
    fi
done

%preun devel
if test "$1" -eq 0; then
    for prog in %{dev_tools}; do
        link="%{_bindir}/$prog"
        if test -e "$link" || test -L "$link"; then
            test -L "$link" && test "$(%{_bindir}/readlink "$link")" = "../../..%{app}/bin/$prog" || exit 1
        fi
    done
fi

%files
%defattr(-,root,wheel,-)
%{app}/
%exclude %{app}/bin/rustfmt
%exclude %{app}/bin/cargo-fmt
%exclude %{app}/bin/cargo-clippy
%exclude %{app}/bin/clippy-driver
%exclude %{app}/bin/rust-analyzer
%exclude %{app}/libexec/rust-analyzer-proc-macro-srv
%exclude %{app}/lib/rustlib/src
%exclude %{app}/share/doc/clippy
%exclude %{app}/share/doc/rustfmt
%exclude %{app}/share/doc/rust-analyzer
%exclude %{app}/lib/rustlib/%{triple}/bin/llc
%exclude %{app}/lib/rustlib/%{triple}/bin/llubi
%exclude %{app}/lib/rustlib/%{triple}/bin/llvm-*
%exclude %{app}/lib/rustlib/%{triple}/bin/opt
%exclude %{app}/share/doc/docs
%{_bindir}/rustc
%{_bindir}/cargo
%{_bindir}/rustdoc
%{_bindir}/rust-lldb

%files devel
%defattr(-,root,wheel,-)
%{app}/bin/rustfmt
%{app}/bin/cargo-fmt
%{app}/bin/cargo-clippy
%{app}/bin/clippy-driver
%{app}/bin/rust-analyzer
%{app}/libexec/rust-analyzer-proc-macro-srv
%{app}/lib/rustlib/src
%{app}/share/doc/clippy
%{app}/share/doc/rustfmt
%{app}/share/doc/rust-analyzer
%{app}/lib/rustlib/%{triple}/bin/llc
%{app}/lib/rustlib/%{triple}/bin/llubi
%{app}/lib/rustlib/%{triple}/bin/llvm-*
%{app}/lib/rustlib/%{triple}/bin/opt
%{_bindir}/rustfmt
%{_bindir}/cargo-fmt
%{_bindir}/cargo-clippy
%{_bindir}/clippy-driver
%{_bindir}/rust-analyzer

%files doc
%defattr(-,root,wheel,-)
%doc %{app}/share/doc/docs

%files debug
%defattr(-,root,wheel,-)
%{debug_path}/
