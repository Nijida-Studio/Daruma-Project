# SPEC file for drm-gn
# Daruma — a Nijida Studio project
#
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
#
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
#
# ODTS Task: #354
# https://github.com/Nijida-Studio/Daruma-Project/issues/354
# Chromium test-browser prerequisite: #266
#
# GN has no numbered releases: its native version is the initial-commit
# distance. Chromium 152.0.7977.42 DEPS pins this exact commit for GN.
%global gn_commit 641ace93dd9560e75e7add0d08f77b446fbb3b78
%global gn_short_commit 641ace93dd95
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}
%global gn_llvm /opt/daruma.opt/llvm21
%global gn_python /opt/daruma.opt/python/bin/python3

Name:           drm-gn
Version:        2486
Release:        1
Summary:        GN meta-build system for generating Ninja build files
License:        BSD-3-Clause AND Unicode-DFS-2016 AND (MIT OR Apache-2.0)
URL:            https://gn.googlesource.com/gn/
Source0:        https://gn.googlesource.com/gn/+archive/%{gn_commit}.tar.gz#/gn-%{gn_commit}.tar.gz
# The official Gitiles archive file contents and paths were independently
# compared to the same pinned official Git checkout. Tree:
# 90329c7841d68716991cf2c247bcd9906c884c91; git describe:
# initial-commit-2486-g641ace93dd95.
Source1:        gn-%{gn_commit}-commit.json
Source2:        chromium-152.0.7977.42-DEPS
# The generated vendored CXX header in this GN revision exactly matches the
# 1.0.196 header from the fork commit pinned in Cargo.lock, after removing GN's
# two leading provenance comments. The vendor README still says 1.0.194.
%global cxx_commit a3259e72e27a86b6d722bd9d168a2c29c96c898f
Source3:        https://raw.githubusercontent.com/matts1/cxx/%{cxx_commit}/LICENSE-MIT#/cxx-1.0.196-a3259e72-LICENSE-MIT
Source4:        https://raw.githubusercontent.com/matts1/cxx/%{cxx_commit}/LICENSE-APACHE#/cxx-1.0.196-a3259e72-LICENSE-APACHE
Source5:        https://raw.githubusercontent.com/matts1/cxx/%{cxx_commit}/Cargo.toml#/cxx-1.0.196-a3259e72-Cargo.toml
Requires:       daruma-skeleton
Requires:       drm-ninja
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-ninja
BuildRequires:  drm-python >= 3.9
BuildRequires:  drm-llvm21-devel >= 21.1.8
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Provides:       gn = %{version}-%{release}

%description
GN generates Ninja build descriptions for Chromium and other large
multi-platform projects. This package uses the exact GN source revision
selected by Chromium 152.0.7977.42. The upstream native macOS build uses
C++23 and specifies macOS 14 as its minimum deployment target.

%package debug
Summary:        GN native debug symbols and matching sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Native Mach-O symbol bundle and corresponding source files for GN.

%prep
printf '%%s  %%s\n' 56d5133be0377a01d862c14791785c96b62ed3ac549cdfd86c53629c5838a7ba '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 1c92c8311c1d14f9ca24a02a43dc603f00638d5ce673e0c5f48a6fb293eaf558 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 0c545fa72f65a5a7ee6d6aa018f33f537a18c62492e21955ae563dab48fa6986 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
/usr/bin/grep -F "'gn_version': 'git_revision:%{gn_commit}'" '%{SOURCE2}'
printf '%%s  %%s\n' 23f18e03dc49df91622fe2a76176497404e46ced8a715d9d2b67a7446571cca3 '%{SOURCE3}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 62c7a1e35f56406896d7aa7ca52d0cc0d272ac022b5d2796e7d6905db8a3636a '%{SOURCE4}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 99e5616801d1cf4d50fef916d82992499b08ac0288b686058f071b9b2f87a4ca '%{SOURCE5}' | /usr/bin/shasum -a 256 -c -
/usr/bin/grep -Fx 'version = "1.0.196"' '%{SOURCE5}'
/usr/bin/grep -Fx 'license = "MIT OR Apache-2.0"' '%{SOURCE5}'
%setup -q -c -n gn-%{version}
/usr/bin/grep -F 'git+https://github.com/matts1/cxx.git?branch=gn#%{cxx_commit}' src/gn/starlark/Cargo.lock
test "$(/usr/bin/tail -n +3 src/gn/starlark/vendor/cxx/include/cxx.h | /usr/bin/shasum -a 256 | awk '{print $1}')" = 6e05835358f3f3db4d818e7aaa30c94f8558acdf3a3e8ff22c0b6fa33e70d604

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CC="%{gn_llvm}/bin/clang" CXX="%{gn_llvm}/bin/clang++" AR="%{gn_llvm}/bin/llvm-ar"
export CXXFLAGS="-arch arm64 -fdebug-prefix-map=$PWD=%{debug_path}/source"
export LDFLAGS="-arch arm64"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
test "$(command -v ninja)" = "%{_bindir}/ninja"
test "$(/usr/bin/lipo -archs "%{_bindir}/ninja")" = arm64
# An upstream source archive omits .git. Provide the verified commit-position
# header matching gen.py's original format, avoiding a checkout at build time.
mkdir -p out
cat > out/last_commit_position.h <<'HEADER'
// Generated by build/gen.py (archive metadata from verified upstream Git).
#ifndef OUT_LAST_COMMIT_POSITION_H_
#define OUT_LAST_COMMIT_POSITION_H_
#define LAST_COMMIT_POSITION_NUM %{version}
#define LAST_COMMIT_POSITION "%{version} (%{gn_short_commit})"
#endif  // OUT_LAST_COMMIT_POSITION_H_
HEADER
%{gn_python} build/gen.py --no-last-commit-position --no-strip
ninja -C out -j2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
install -d "%{buildroot}%{_bindir}" "%{buildroot}%{_datadir}/doc/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0755 out/gn "%{buildroot}%{_bindir}/gn"
install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"
install -m 0644 src/base/third_party/icu/LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE.Unicode"
install -m 0644 '%{SOURCE3}' "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE.CXX-MIT"
install -m 0644 '%{SOURCE4}' "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE.CXX-APACHE"
install -m 0644 README.md AUTHORS "%{buildroot}%{_datadir}/doc/packages/%{name}/"
cp -R docs "%{buildroot}%{_datadir}/doc/packages/%{name}/"
install -d "%{buildroot}%{debug_path}/symbols" "%{buildroot}%{debug_path}/source/out"
# Generate native dSYM using the original object paths.
/usr/bin/dsymutil "%{buildroot}%{_bindir}/gn" -o "%{buildroot}%{debug_path}/symbols/gn.dSYM"
test "$(/usr/bin/dwarfdump --uuid "%{buildroot}%{_bindir}/gn" | awk '{print $2}')" = "$(/usr/bin/dwarfdump --uuid "%{buildroot}%{debug_path}/symbols/gn.dSYM" | awk '{print $2}')"
/usr/bin/dwarfdump --debug-info "%{buildroot}%{debug_path}/symbols/gn.dSYM" | grep -q DW_TAG_compile_unit
# Keep original source files and the generated version header.
cp -R src "%{buildroot}%{debug_path}/source/"
install -m 0644 out/last_commit_position.h "%{buildroot}%{debug_path}/source/out/"
install -m 0644 LICENSE "%{buildroot}%{debug_path}/source/"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# GN's upstream Ninja files regenerate when integration fixture directories
# change; keep the exact build compiler and flags in this separate RPM phase.
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CC="%{gn_llvm}/bin/clang" CXX="%{gn_llvm}/bin/clang++" AR="%{gn_llvm}/bin/llvm-ar"
export CXXFLAGS="-arch arm64 -fdebug-prefix-map=$PWD=%{debug_path}/source"
export LDFLAGS="-arch arm64"
# Full unchanged upstream test suite, including integration-test goldens.
out/gn_unittests
ninja -C out -j2 run_tests
/usr/bin/grep -Fx 'cxx = %{gn_llvm}/bin/clang++' out/build.ninja
/usr/bin/cmp out/gn "%{buildroot}%{_bindir}/gn"
test "$(/usr/bin/lipo -archs "%{buildroot}%{_bindir}/gn")" = arm64
test "$("%{buildroot}%{_bindir}/gn" --version)" = '%{version} (%{gn_short_commit})'
/usr/bin/otool -L "%{buildroot}%{_bindir}/gn"
if /usr/bin/otool -L "%{buildroot}%{_bindir}/gn" | sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/|/private/tmp/'; then exit 1; fi
# Ordinary native consumer: unchanged upstream example generating a Ninja
# project and compiling/linking an executable, static and shared library.
(
mkdir -p "$PWD/.daruma-test-tools"
ln -s "%{gn_llvm}/bin/clang" "$PWD/.daruma-test-tools/gcc"
ln -s "%{gn_llvm}/bin/clang++" "$PWD/.daruma-test-tools/g++"
export PATH="$PWD/.daruma-test-tools:$PATH"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
cd examples/simple_build
"%{buildroot}%{_bindir}/gn" gen out
ninja -C out -j2
test "$(/usr/bin/lipo -archs out/hello)" = arm64
test "$(./out/hello)" = "Hello, world"
)
echo 'GN native generation and build passed'

%files
%defattr(-,root,wheel,-)
%{_bindir}/gn
%doc %{_datadir}/doc/packages/%{name}/
%license %{_defaultlicensedir}/%{name}/LICENSE*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}/
