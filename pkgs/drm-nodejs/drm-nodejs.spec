# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #261 https://github.com/Nijida-Studio/Daruma-Project/issues/261
%global node_prefix /opt/daruma.opt/nodejs
%global debug_path /usr/local/lib/debug/%{name}-%{version}

Name:           drm-nodejs
Version:        26.15.1
Release:        1
Summary:        Native Node.js JavaScript runtime and npm for Daruma
License:        MIT AND BSD-2-Clause AND BSD-3-Clause AND Apache-2.0 AND ISC
URL:            https://nodejs.org/
Source0:        https://nodejs.org/dist/v%{version}/node-v%{version}.tar.xz
# OpenPGP-authenticated upstream SHASUMS256.txt; source SHA256:
# d8c56403ffefb6540335541eb03261a3bb107ada6f4f5798b39890f35556e1f7
ExclusiveArch:  aarch64

BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-llvm21 >= 21.1.8
BuildRequires:  drm-python >= 3.15
BuildRequires:  drm-rust
BuildRequires:  drm-make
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
Provides:       nodejs = %{version}-%{release}
Provides:       npm

%description
Native Apple Silicon Node.js LTS runtime, with the upstream-bundled npm and npx.
Links the existing compatible Daruma shared libraries using the native SDK and
Clang 21. The Rust-backed Temporal API and full system ICU are enabled. Node's
pinned bundled libuv and other internal libraries are retained where Daruma has
no accepted independent provider. Experimental QUIC is not part of the default
upstream profile; no alternate browser or third-party package is installed.

%package devel
Summary:        Headers for the native Node.js runtime
Requires:       %{name} = %{version}-%{release}
Requires:       drm-llvm21

%description devel
Headers for building native Node.js addons.

%package debug
Summary:        Native debug symbols for Node.js
Requires:       %{name} = %{version}-%{release}

%description debug
Darwin dSYM for the native Node.js runtime binary.

%prep
%setup -q -n node-v%{version}

%build
export PATH="/opt/daruma.opt/python/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export CC=/opt/daruma.opt/llvm21/bin/clang CXX=/opt/daruma.opt/llvm21/bin/clang++
export SDKROOT="$(/usr/bin/xcrun --sdk macosx --show-sdk-path)"
export PKG_CONFIG=%{_bindir}/pkgconf PKG_CONFIG_PATH=%{_libdir}/pkgconfig
export CPPFLAGS='-I/usr/local/include' CFLAGS='-gline-tables-only' CXXFLAGS='-gline-tables-only' LDFLAGS='-L/usr/local/lib'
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
export CPPFLAGS='-I/usr/local/include' CFLAGS='-gline-tables-only' CXXFLAGS='-gline-tables-only' LDFLAGS='-L/usr/local/lib'
export HOME="$PWD/.daruma-build-home" CARGO_HOME="$PWD/.daruma-build-home/cargo" CARGO_NET_OFFLINE=true
%{_bindir}/make install DESTDIR="%{buildroot}"
/usr/bin/install -d "%{buildroot}%{_bindir}" "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{debug_path}"
/usr/bin/install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"
for cmd in node npm npx; do
    test -e "%{buildroot}%{node_prefix}/bin/$cmd"
    ln -s "%{node_prefix}/bin/$cmd" "%{buildroot}%{_bindir}/$cmd"
done
/opt/daruma.opt/llvm21/bin/dsymutil "%{buildroot}%{node_prefix}/bin/node" -o "%{buildroot}%{debug_path}/node.dSYM"

%check
export PATH="/opt/daruma.opt/python/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
# GNU make may build generated targets in this phase; use the same toolchain as %build.
export CC=/opt/daruma.opt/llvm21/bin/clang CXX=/opt/daruma.opt/llvm21/bin/clang++
export SDKROOT="$(/usr/bin/xcrun --sdk macosx --show-sdk-path)"
export PKG_CONFIG=%{_bindir}/pkgconf PKG_CONFIG_PATH=%{_libdir}/pkgconfig
export CPPFLAGS='-I/usr/local/include' CFLAGS='-gline-tables-only' CXXFLAGS='-gline-tables-only' LDFLAGS='-L/usr/local/lib'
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

%files
%defattr(-,root,wheel,-)
%dir %{node_prefix}
%{node_prefix}/bin
%{node_prefix}/lib
%{node_prefix}/share
%{_bindir}/node
%{_bindir}/npm
%{_bindir}/npx
%license %{_defaultlicensedir}/%{name}/LICENSE

%files devel
%defattr(-,root,wheel,-)
%{node_prefix}/include

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
