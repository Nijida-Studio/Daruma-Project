# Daruma - a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #351
Name:           drm-tree-sitter
Version:        0.27.3
Release:        1
Summary:        Native incremental parsing library for programming tools
License:        MIT AND Unicode-DFS-2016
URL:            https://tree-sitter.github.io/tree-sitter/
Source0:        https://github.com/tree-sitter/tree-sitter/archive/refs/tags/v%{version}.tar.gz#/tree-sitter-%{version}.tar.gz
# Upstream Cargo.lock, vendored from crates.io with locked checksums; used only by native tests.
Source1:        tree-sitter-%{version}-vendor.tar.gz
# All 15 upstream test/fixtures/fixtures.json refs, snapshotted with exact commit IDs and archive hashes.
Source2:        tree-sitter-%{version}-fixtures.tar.gz
# Official GitHub API attested signed annotated tag: dab62361142cbfa333df926ca75950a29ac7d075,
# target commit a1e07467b9bcfffe154936c496450ef0f7c0e80a; signature verified by GitHub.
Source3:        tree-sitter-%{version}-signed-tag.json
# Temporary build-test-only bootstrap approved until native Node.js #261 is available.
# Tree-sitter's upstream native test helpers invoke `node`; no Node files ship
# in the library RPM. Official Node.js GPG signature verified from release keyring:
# 5BE8A3F6C8A5C01D106C0AD820B1A390B168D356 (Antoine du Hamel, 2026-12-09).
%global testnodever 24.24.0
Source4:        https://nodejs.org/dist/v%{testnodever}/node-v%{testnodever}-darwin-arm64.tar.xz
Source5:        https://nodejs.org/dist/v%{testnodever}/SHASUMS256.txt.asc#/node-v%{testnodever}-SHASUMS256.txt.asc
Source6:        nodejs-release-keys.kbx
Source7:        node-v%{testnodever}-SHASUMS256.txt
Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-rust >= 1.90
BuildRequires:  drm-llvm21-devel >= 21.1.8
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Provides:       tree-sitter = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native Apple Silicon incremental parsing C library for programming tools,
including GNU Emacs. Supports syntax trees and incremental parsing. The Rust
CLI is built only by the upstream native test procedure and is not included
in this library package. WebAssembly support is a distinct optional feature.

%package devel
Summary:        Tree-sitter headers and development libraries
Requires:       %{name} = %{version}-%{release}
Provides:       tree-sitter-devel = %{version}-%{release}
%description devel
Native C API header, static library, shared-library development link and
pkg-config metadata.

%package debug
Summary:        Tree-sitter native debug symbols and matching sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Native Mach-O symbol bundle and matching C sources.

%prep
printf '%%s  %%s\n' 4aa0c32f52ea3088a26e96caded6c663ff8f10069a0e11011f15f320c0e0e0d7 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 47c3f71ae43b00127b830730090631938c79a75400b1cdb3b8f3e4e2171d1794 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 26e7bcb29d3f86b520fb680bfee9b7edfa2f5636a59bcc73c7d5883ac1631780 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 7f33f8040373089ccbce20a52fbec867e3e6c35a76cd006589e69f70f9a87651 '%{SOURCE3}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' b44dda7ea8b483f634fc68905757ce3f75f20a52467d748a12dfc364eb605960 '%{SOURCE4}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' c72c1756262c6a8e044c73da5773727c8a693a5d30122216afd2e13ffee52e18 '%{SOURCE5}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 2d5a087531d38843270f5e42961fb930f67f577d9c99028c05afce1c4e2ffe21 '%{SOURCE6}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 5b485550a512821af1da4e760d58255198202efc1ec70975e7800bff4d0e8bd5 '%{SOURCE7}' | /usr/bin/shasum -a 256 -c -
%setup -q -n tree-sitter-%{version}
/usr/bin/tar -xf '%{SOURCE1}'
/usr/bin/tar -xf '%{SOURCE2}'
for fixture in fixture-pack/*; do
  if test -d "$fixture"; then mv "$fixture" test/fixtures/grammars/; fi
done
mv fixture-pack/fixture-provenance.tsv daruma-fixture-provenance.tsv
# The normal online fetch step is replaced by the identical pinned fixture sources.
# Parser generation and all native upstream test cases remain unchanged.
cat >> .cargo/config.toml <<'CARGO'

[source.crates-io]
replace-with = "vendored-sources"
[source.vendored-sources]
directory = "vendor"
CARGO
printf '%%s  %%s\n' 19debba8ab72fc7cdbf86b575a62d58f9b597f6cccc27b628a316bebbdf8f83a Cargo.lock | /usr/bin/shasum -a 256 -c -

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -Wall -Wextra -Wshadow -Wpedantic -Werror=incompatible-pointer-types -Werror=strict-aliasing -Wstrict-aliasing=2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LDFLAGS="-arch arm64"
%{__make} -j2 CC="$CC" PREFIX="%{_prefix}" LIBDIR="%{_libdir}" INCLUDEDIR="%{_includedir}" STRIP=

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
%{__make} -j1 install CC="$CC" PREFIX="%{_prefix}" LIBDIR="%{_libdir}" INCLUDEDIR="%{_includedir}" DESTDIR="%{buildroot}" STRIP=
install -d "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{debug_path}/symbols" "%{buildroot}%{debug_path}/source/lib"
install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"
install -m 0644 lib/src/unicode/LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE.Unicode"
/usr/bin/dsymutil "%{buildroot}%{_libdir}/libtree-sitter.0.27.dylib" -o "%{buildroot}%{debug_path}/symbols/libtree-sitter.0.27.dylib.dSYM"
test "$(/usr/bin/dwarfdump --uuid "%{buildroot}%{_libdir}/libtree-sitter.0.27.dylib" | awk '{print $2}')" = "$(/usr/bin/dwarfdump --uuid "%{buildroot}%{debug_path}/symbols/libtree-sitter.0.27.dylib.dSYM" | awk '{print $2}')"
/usr/bin/dwarfdump --debug-info "%{buildroot}%{debug_path}/symbols/libtree-sitter.0.27.dylib.dSYM" | grep -q DW_TAG_compile_unit
# Matching source tree, including upstream notices. No vendor/fixtures in binary RPMs.
find lib/src lib/include -type f \( -name '*.c' -o -name '*.h' -o -name 'LICENSE' \) > daruma-source-files
%{_bindir}/bsdtar -cf daruma-sources.tar -T daruma-source-files
%{_bindir}/bsdtar -xf daruma-sources.tar -C "%{buildroot}%{debug_path}/source"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C.UTF-8
unset CARGO_HOME CARGO_TARGET_DIR RUSTUP_HOME RUSTFLAGS CFLAGS CXXFLAGS CPPFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)" LIBCLANG_PATH=/opt/daruma.opt/llvm21/lib
export CARGO_HOME="$PWD/.daruma-cargo-home" CARGO_NET_OFFLINE=true CARGO_BUILD_JOBS=2 CARGO_INCREMENTAL=0 CARGO_PROFILE_DEV_DEBUG=1 CARGO_PROFILE_TEST_DEBUG=1 RUST_TEST_THREADS=2
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
mkdir -p "$CARGO_HOME"
# Extract exactly the native Node executable into this private test workspace;
# keep the complete signature-verified archive as SRPM source for reproducibility.
/usr/bin/tar -xf '%{SOURCE4}' node-v%{testnodever}-darwin-arm64/bin/node
test "$(/usr/bin/lipo -archs "$PWD/node-v%{testnodever}-darwin-arm64/bin/node")" = arm64
export PATH="$PWD/node-v%{testnodever}-darwin-arm64/bin:$PATH"
test "$(node --version)" = 'v%{testnodever}'
# Replace this private archive by the native Daruma test BuildRequires after #261.

# Same native CI steps after frozen fixture acquisition; no WebAssembly target
# or additional feature is being shipped in this Apple Silicon C library RPM.
cargo run --locked --offline -p xtask -- generate-fixtures
cargo test --workspace --locked --offline
printf '%%s  %%s\n' 19debba8ab72fc7cdbf86b575a62d58f9b597f6cccc27b628a316bebbdf8f83a Cargo.lock | /usr/bin/shasum -a 256 -c -
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libtree-sitter.0.27.dylib")" = arm64
/usr/bin/otool -D "%{buildroot}%{_libdir}/libtree-sitter.0.27.dylib" | grep -Fx '%{_libdir}/libtree-sitter.0.27.dylib'
/usr/bin/otool -L "%{buildroot}%{_libdir}/libtree-sitter.0.27.dylib"
if /usr/bin/otool -L "%{buildroot}%{_libdir}/libtree-sitter.0.27.dylib" | sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig"
test "$(pkgconf --modversion tree-sitter)" = '%{version}'
# Test the staged shared and static C APIs against the newly generated ordinary JSON fixture.
cat > daruma-ts-smoke.c <<'C'
#include <assert.h>
#include <string.h>
#include <tree_sitter/api.h>
extern const TSLanguage *tree_sitter_json(void);
int main(void) {
  const char *input = "{\"title\":\"日本語\",\"count\":3}";
  TSParser *parser = ts_parser_new();
  assert(parser != NULL && ts_parser_set_language(parser, tree_sitter_json()));
  TSTree *tree = ts_parser_parse_string(parser, NULL, input, (uint32_t)strlen(input));
  assert(tree != NULL);
  TSNode root = ts_tree_root_node(tree);
  assert(!ts_node_has_error(root) && strcmp(ts_node_type(root), "document") == 0);
  assert(ts_node_named_child_count(root) == 1);
  assert(strcmp(ts_node_type(ts_node_named_child(root, 0)), "object") == 0);
  ts_tree_delete(tree);
  ts_parser_delete(parser);
  return 0;
}
C
$CC -arch arm64 -I"%{buildroot}%{_includedir}" -Itest/fixtures/grammars/json/src -c test/fixtures/grammars/json/src/parser.c -o daruma-json-parser.o
$CC -arch arm64 -I"%{buildroot}%{_includedir}" daruma-ts-smoke.c daruma-json-parser.o -L"%{buildroot}%{_libdir}" -ltree-sitter -o daruma-ts-shared-check
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-ts-shared-check
$CC -arch arm64 -I"%{buildroot}%{_includedir}" daruma-ts-smoke.c daruma-json-parser.o "%{buildroot}%{_libdir}/libtree-sitter.a" -o daruma-ts-static-check
./daruma-ts-static-check
echo 'Tree-sitter native shared and static C API smoke passed'

%files
%defattr(-,root,wheel,-)
%{_libdir}/libtree-sitter.0.27.dylib
%{_libdir}/libtree-sitter.0.dylib
%license %{_defaultlicensedir}/%{name}/LICENSE*

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/tree_sitter/
%{_libdir}/libtree-sitter.dylib
%{_libdir}/libtree-sitter.a
%{_libdir}/pkgconfig/tree-sitter.pc

%files debug
%defattr(-,root,wheel,-)
%{debug_path}/
