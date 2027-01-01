# Daruma — a Nijida Studio project
# Copyright (c) 2027 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Package Epic: https://github.com/Nijida-Studio/Daruma-Project/issues/528
# Stage 6 catalog Item: https://github.com/Nijida-Studio/Daruma-Project/issues/529
# SPEC and build Work task: https://github.com/Nijida-Studio/Daruma-Project/issues/530
# README: https://github.com/Nijida-Studio/Daruma-Project/issues/531
# Release history: https://github.com/Nijida-Studio/Daruma-Project/issues/532
# Patch documentation: https://github.com/Nijida-Studio/Daruma-Project/issues/533
# Known errors: https://github.com/Nijida-Studio/Daruma-Project/issues/534
# Stage 5 bootstrap: https://github.com/Nijida-Studio/Daruma-Project/issues/261
Name:           nodejs
Version:        26.15.1
Release:        2
Summary:        Native Node.js JavaScript runtime for Daruma
License:        MIT AND BSD-2-Clause AND BSD-3-Clause AND Apache-2.0 AND ISC
URL:            https://nodejs.org/
Source0:        https://nodejs.org/dist/v%{version}/node-v%{version}.tar.xz
# OpenPGP-authenticated upstream SHASUMS256.txt; source SHA256:
# d8c56403ffefb6540335541eb03261a3bb107ada6f4f5798b39890f35556e1f7
Source1:        nodejs-manifests.py
# Strict CLDR 49 adaptation of nodejs/node#66992, retaining both Dublin seasons.
Patch0:         node-%{version}-cldr49-strict.patch
# nodejs/node#68644 (614184a53d) and #68626 (9539c3e8fc, shared nghttp2 tests only).
Patch1:         node-%{version}-http2-68644.patch
Patch2:         node-%{version}-http2-68626-shared.patch
# Confirm macOS watcher readiness and batch test runner VM probes.
Patch3:         node-%{version}-macos-watcher-v6.patch
ExclusiveArch:  aarch64

%global node_prefix /opt/daruma.opt/nodejs
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-llvm21 >= 21.1.8
BuildRequires:  python >= 3.15
BuildRequires:  drm-rust
BuildRequires:  drm-make
BuildRequires:  drm-patch
BuildRequires:  drm-libarchive
BuildRequires:  drm-pkgconf
BuildRequires:  drm-coreutils
BuildRequires:  drm-icu-devel
BuildRequires:  drm-openssl-devel
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-zstd-devel
BuildRequires:  drm-brotli-devel
BuildRequires:  drm-c-ares-devel
BuildRequires:  drm-nghttp2-devel
BuildRequires:  drm-sqlite
BuildRequires:  drm-libffi-devel

Requires:       daruma-skeleton
Requires:       drm-icu
Requires:       drm-openssl
Requires:       drm-zlib
Requires:       drm-zstd
Requires:       drm-brotli
Requires:       drm-c-ares
Requires:       drm-nghttp2
Requires:       drm-sqlite
Requires:       drm-libffi
Requires:       drm-ca-certificates
Provides:       drm-nodejs = %{version}-%{release}
Obsoletes:      drm-nodejs < %{version}-%{release}

%description
Native Apple Silicon Node.js LTS runtime. Install nodejs-npm for npm and npx.
Links the existing compatible Daruma shared libraries using the native SDK and
Clang 21. The Rust-backed Temporal API and full system ICU are enabled. Node's
pinned bundled libuv and other internal libraries are retained where Daruma has
no accepted independent provider. Experimental QUIC is not part of the default
upstream profile; no alternate browser or third-party package is installed.

%package npm
Summary:        Bundled npm package manager and npx command
Requires:       %{name} = %{version}-%{release}
Provides:       npm = 11.21.3

%description npm
Install JavaScript dependencies and run package commands with npm and npx.
Includes the matching upstream help files and bundled dependencies.

%package devel
Summary:        Headers for the native Node.js runtime
Requires:       %{name} = %{version}-%{release}
Requires:       drm-llvm21
Provides:       drm-nodejs-devel = %{version}-%{release}
Obsoletes:      drm-nodejs-devel < %{version}-%{release}

%description devel
Headers for building native Node.js addons.

%package debug
Summary:        Native debug symbols for Node.js
Requires:       %{name} = %{version}-%{release}
Provides:       drm-nodejs-debug = %{version}-%{release}
Obsoletes:      drm-nodejs-debug < %{version}-%{release}

%description debug
Darwin dSYM for the native Node.js runtime binary.

%package debugsrc
Summary:        Source files referenced by the Node.js dSYM
Requires:       %{name}-debug = %{version}-%{release}

%description debugsrc
Sources and generated files from this build referenced by native debug lines.

%prep
%setup -q -n node-v%{version}
%{__patch} --fuzz=0 -p1 < '%{PATCH0}'
%{__patch} --fuzz=0 -p1 < '%{PATCH1}'
%{__patch} --fuzz=0 -p1 < '%{PATCH2}'
%{__patch} --fuzz=0 -p1 < '%{PATCH3}'

%build
export PATH="/opt/daruma.opt/python/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export CC=/opt/daruma.opt/llvm21/bin/clang CXX=/opt/daruma.opt/llvm21/bin/clang++
export SDKROOT="$(/usr/bin/xcrun --sdk macosx --show-sdk-path)"
export PKG_CONFIG=%{_bindir}/pkgconf PKG_CONFIG_PATH=%{_libdir}/pkgconfig
export CPPFLAGS='-I/usr/local/include' CFLAGS="-gline-tables-only -fdebug-prefix-map=$PWD=%{debug_path}/source" CXXFLAGS="-gline-tables-only -fdebug-prefix-map=$PWD=%{debug_path}/source" LDFLAGS='-L/usr/local/lib'
export HOME="$PWD/.daruma-build-home" CARGO_HOME="$PWD/.daruma-build-home/cargo" CARGO_NET_OFFLINE=true
mkdir -p "$HOME" "$CARGO_HOME"
/opt/daruma.opt/python/bin/python3.15 configure.py --prefix=%{node_prefix} --dest-cpu=arm64 \
    --with-intl=system-icu --v8-enable-temporal-support \
    --shared-openssl --shared-zlib --shared-zstd --shared-brotli --shared-cares \
    --shared-nghttp2 --shared-sqlite --shared-ffi
%{_bindir}/make -j2

%install
export PATH="/opt/daruma.opt/python/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
# GNU make may build generated targets in this phase; use the same toolchain as %build.
export CC=/opt/daruma.opt/llvm21/bin/clang CXX=/opt/daruma.opt/llvm21/bin/clang++
export SDKROOT="$(/usr/bin/xcrun --sdk macosx --show-sdk-path)"
export PKG_CONFIG=%{_bindir}/pkgconf PKG_CONFIG_PATH=%{_libdir}/pkgconfig
export CPPFLAGS='-I/usr/local/include' CFLAGS="-gline-tables-only -fdebug-prefix-map=$PWD=%{debug_path}/source" CXXFLAGS="-gline-tables-only -fdebug-prefix-map=$PWD=%{debug_path}/source" LDFLAGS='-L/usr/local/lib'
export HOME="$PWD/.daruma-build-home" CARGO_HOME="$PWD/.daruma-build-home/cargo" CARGO_NET_OFFLINE=true
%{_bindir}/make install DESTDIR="%{buildroot}"
/usr/bin/install -d "%{buildroot}%{_bindir}" "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{debug_path}/symbols"
/usr/bin/install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"
for cmd in node npm npx; do
    test -e "%{buildroot}%{node_prefix}/bin/$cmd"
    ln -s "%{node_prefix}/bin/$cmd" "%{buildroot}%{_bindir}/$cmd"
done
/opt/daruma.opt/llvm21/bin/dsymutil "%{buildroot}%{node_prefix}/bin/node" -o "%{buildroot}%{debug_path}/symbols/node.dSYM"
/opt/daruma.opt/python/bin/python3.15 "%{SOURCE1}" "%{buildroot}" "%{node_prefix}" "%{debug_path}"

%check
# Keep inherited terminal settings out of the REPL and color tests.
unset NO_COLOR FORCE_COLOR NODE_DISABLE_COLORS NODE_TEST_DIR
if [ "${TERM:-}" = dumb ]; then
    unset TERM
fi
export PATH="/opt/daruma.opt/python/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
# GNU make may build generated targets in this phase; use the same toolchain as %build.
export CC=/opt/daruma.opt/llvm21/bin/clang CXX=/opt/daruma.opt/llvm21/bin/clang++
export SDKROOT="$(/usr/bin/xcrun --sdk macosx --show-sdk-path)"
export PKG_CONFIG=%{_bindir}/pkgconf PKG_CONFIG_PATH=%{_libdir}/pkgconfig
export CPPFLAGS='-I/usr/local/include' CFLAGS="-gline-tables-only -fdebug-prefix-map=$PWD=%{debug_path}/source" CXXFLAGS="-gline-tables-only -fdebug-prefix-map=$PWD=%{debug_path}/source" LDFLAGS='-L/usr/local/lib'
export HOME="$PWD/.daruma-test-home" CARGO_HOME="$PWD/.daruma-build-home/cargo" CARGO_NET_OFFLINE=true
mkdir -p "$HOME"
# Original upstream default test suite, including native-addon and C++ cases.
%{_bindir}/make -j2 test
NODE="%{buildroot}%{node_prefix}/bin/node"
/usr/bin/lipo -archs "$NODE" | grep -Fx arm64
/usr/bin/otool -L "$NODE"
if /usr/bin/otool -L "$NODE" | sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/workspaces/|/private/tmp/'; then exit 1; fi
test "$("$NODE" --version)" = 'v%{version}'
"$NODE" -e 'if (process.arch !== "arm64" || typeof Temporal === "undefined") process.exit(1); console.log("native runtime OK")'
"$NODE" "%{buildroot}%{node_prefix}/lib/node_modules/npm/bin/npm-cli.js" --version

test "$("$NODE" -p "require('./deps/npm/package.json').version")" = 11.21.3
"$NODE" -e 'for (const lang of ["en", "de", "ja"]) if (!Intl.DateTimeFormat.supportedLocalesOf([lang]).length) process.exit(1)'
for cmd in npm npx; do
    test "$("$NODE" "%{buildroot}%{node_prefix}/bin/$cmd" --version)" = 11.21.3
done
sym="%{buildroot}%{debug_path}/symbols/node.dSYM/Contents/Resources/DWARF/node"
test -s "$sym"
cmp src/node.cc "%{buildroot}%{debug_path}/source/src/node.cc"

%files
%defattr(-,root,wheel,-)
%dir %{node_prefix}
%dir %{node_prefix}/bin
%{node_prefix}/bin/node
%{_bindir}/node
%dir %{node_prefix}/share
%dir %{node_prefix}/share/man
%dir %{node_prefix}/share/man/man1
%{node_prefix}/share/man/man1/node.1
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE

%files npm -f npm.files
%defattr(-,root,wheel,-)
%{node_prefix}/bin/npm
%{node_prefix}/bin/npx
%{_bindir}/npm
%{_bindir}/npx

%files devel -f devel.files
%defattr(-,root,wheel,-)

%files debug
%defattr(-,root,wheel,-)
%dir %{node_prefix}/share/doc
%dir %{node_prefix}/share/doc/node
%{node_prefix}/share/doc/node/gdbinit
%{node_prefix}/share/doc/node/lldb_commands.py
%dir %{debug_path}
%dir %{debug_path}/symbols
%dir %{debug_path}/symbols/node.dSYM
%dir %{debug_path}/symbols/node.dSYM/Contents
%{debug_path}/symbols/node.dSYM/Contents/Info.plist
%dir %{debug_path}/symbols/node.dSYM/Contents/Resources
%dir %{debug_path}/symbols/node.dSYM/Contents/Resources/DWARF
%{debug_path}/symbols/node.dSYM/Contents/Resources/DWARF/node
%dir %{debug_path}/symbols/node.dSYM/Contents/Resources/Relocations
%dir %{debug_path}/symbols/node.dSYM/Contents/Resources/Relocations/aarch64
%{debug_path}/symbols/node.dSYM/Contents/Resources/Relocations/aarch64/node.yml

%files debugsrc -f debugsrc.files
%defattr(-,root,wheel,-)
