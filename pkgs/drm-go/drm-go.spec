# Daruma — a Nijida Studio project
# ODTS Task: #168 https://github.com/Nijida-Studio/Daruma-Project/issues/168
Name:           drm-go
Version:        1.27.5
Release:        1
Summary:        Native Go compiler, tools and standard library
License:        BSD-3-Clause
URL:            https://go.dev/
Source0:        https://go.dev/dl/go%{version}.src.tar.gz
# Official native bootstrap, build-only; never packaged as the installed SDK.
Source1:        https://go.dev/dl/go1.26.11.darwin-arm64.tar.gz
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-llvm21 >= 21.1.8
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Requires:       daruma-skeleton
Recommends:     %{name}-cgo = %{version}-%{release}
Provides:       go = %{version}-%{release}
%global app /opt/daruma.opt/go

%description
Native Go compiler and development tools built from the official release
source for Apple Silicon Daruma. The compiler, its standard-library source
and toolchain support files form one SDK. Native Clang is recommended for
projects that use cgo. The private upstream bootstrap is not installed.

%package cgo
Summary:        Native compiler SDK integration for cgo
Requires:       %{name} = %{version}-%{release}
Requires:       drm-llvm21 >= 21.1.8
%description cgo
SDK-aware native Clang and Clang++ launchers for Go builds using cgo.
Pure-Go builds do not require these optional launchers.

%prep
# The release contains UTF-8 test fixture names; preserve them on extraction.
export LC_ALL=C.UTF-8
# SHA256 values published at https://go.dev/dl/.
printf '%%s  %%s\n' 72b8bac669666b1a72706f0703babf8936f316183afd4cdc479adb2a59b34779 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' e3a42e67a7a8acf450ebada2b074c7ca863000ca514907b7185b45e8f5cdff57 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
%setup -q -n go
mkdir -p ../daruma-go-bootstrap ../daruma-go-cache ../daruma-go-home ../daruma-go-modcache ../daruma-go-helpers
# Keep a single executable name as the compiler default. The macOS SDK is
# located at runtime, even if a subprocess does not inherit SDKROOT.
cat > ../daruma-go-helpers/daruma-go-clang <<'DARUMA_CC'
#!/bin/sh
exec /usr/bin/xcrun --sdk macosx /opt/daruma.opt/llvm21/bin/clang "$@"
DARUMA_CC
cat > ../daruma-go-helpers/daruma-go-clang++ <<'DARUMA_CXX'
#!/bin/sh
exec /usr/bin/xcrun --sdk macosx /opt/daruma.opt/llvm21/bin/clang++ "$@"
DARUMA_CXX
chmod 0755 ../daruma-go-helpers/daruma-go-clang ../daruma-go-helpers/daruma-go-clang++
/usr/bin/tar -xzf '%{SOURCE1}' -C ../daruma-go-bootstrap

%build
base=$(cd .. && pwd -P)
export PATH="$base/daruma-go-helpers:%{_bindir}:/opt/daruma.opt/llvm21/bin:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset GOROOT GOROOT_FINAL GOPATH GOFLAGS GOEXPERIMENT GOCACHE GOMODCACHE GOWORK CGO_CFLAGS CGO_CPPFLAGS CGO_CXXFLAGS CGO_LDFLAGS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export GOENV=off GOTOOLCHAIN=local GOPROXY=off
export GOOS=darwin GOARCH=arm64 CGO_ENABLED=1
export CC=daruma-go-clang CXX=daruma-go-clang++ SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CC_FOR_TARGET=daruma-go-clang CXX_FOR_TARGET=daruma-go-clang++
export GOROOT_BOOTSTRAP="$base/daruma-go-bootstrap/go"
export HOME="$base/daruma-go-home" GOCACHE="$base/daruma-go-cache" GOMODCACHE="$base/daruma-go-modcache"
# Short canonical temporary directory avoids Darwin Unix-domain socket path limits.
export TMPDIR="$(/usr/bin/mktemp -d /tmp/dgo.XXXXXX)"
test -d "$TMPDIR"
export GOMAXPROCS=4
"$GOROOT_BOOTSTRAP/bin/go" version | grep -Fx 'go version go1.26.11 darwin/arm64'
cd src
/bin/bash make.bash

%install
root="%{buildroot}%{app}"
/usr/bin/install -d "$root" "%{buildroot}%{_bindir}" "%{buildroot}%{_defaultlicensedir}/%{name}"
# Retain the normal Go distribution tree; bootstrap and temporary test caches
# are outside the source root, and the build-only pkg/obj directory is not shipped.
for f in api bin doc lib misc src test LICENSE PATENTS README.md SECURITY.md CONTRIBUTING.md codereview.cfg go.env VERSION; do
  /bin/cp -R "$f" "$root/"
done
/usr/bin/install -d "$root/pkg"
/bin/cp -R pkg/include pkg/tool "$root/pkg/"
/usr/bin/install -m 0644 LICENSE PATENTS "%{buildroot}%{_defaultlicensedir}/%{name}/"
ln -s '%{app}/bin/go' "%{buildroot}%{_bindir}/go"
ln -s '%{app}/bin/gofmt' "%{buildroot}%{_bindir}/gofmt"
/usr/bin/install -m 0755 ../daruma-go-helpers/daruma-go-clang ../daruma-go-helpers/daruma-go-clang++ "$root/bin/"
ln -s '%{app}/bin/daruma-go-clang' "%{buildroot}%{_bindir}/daruma-go-clang"
ln -s '%{app}/bin/daruma-go-clang++' "%{buildroot}%{_bindir}/daruma-go-clang++"

%check
base=$(cd .. && pwd -P)
export PATH="$base/daruma-go-helpers:%{_bindir}:/opt/daruma.opt/llvm21/bin:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset GOROOT GOROOT_FINAL GOPATH GOFLAGS GOEXPERIMENT GOWORK CGO_CFLAGS CGO_CPPFLAGS CGO_CXXFLAGS CGO_LDFLAGS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export GOENV=off GOTOOLCHAIN=local GOOS=darwin GOARCH=arm64 CGO_ENABLED=1
export CC=daruma-go-clang CXX=daruma-go-clang++ SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CC_FOR_TARGET=daruma-go-clang CXX_FOR_TARGET=daruma-go-clang++
export GOROOT_BOOTSTRAP="$base/daruma-go-bootstrap/go"
export HOME="$base/daruma-go-home" GOCACHE="$base/daruma-go-cache" GOMODCACHE="$base/daruma-go-modcache"
# Short canonical temporary directory avoids Darwin Unix-domain socket path limits.
export TMPDIR="$(/usr/bin/mktemp -d /tmp/dgo.XXXXXX)"
test -d "$TMPDIR"
export GOMAXPROCS=4
root="%{buildroot}%{app}"
for f in "$root/bin/go" "$root/bin/gofmt" "$root/pkg/tool/darwin_arm64/"*; do
  test "$(/usr/bin/lipo -archs "$f")" = arm64
  if /usr/bin/otool -L "$f" | grep -E '^[[:space:]]+/opt/homebrew/|^[[:space:]]+/opt/daruma.org/rpm/build/'; then exit 1; fi
done
GOROOT="$root" "$root/bin/go" version | grep -Fx 'go version go%{version} darwin/arm64'
# Check the actual baked-in defaults without CC/CXX overrides.
test "$(env -u CC -u CXX GOROOT="$root" "$root/bin/go" env CC)" = daruma-go-clang
test "$(env -u CC -u CXX GOROOT="$root" "$root/bin/go" env CXX)" = daruma-go-clang++
# Original upstream source-build test phase, same as all.bash after make.bash.
cd src
/bin/bash run.bash --no-rebuild > daruma-go-check.log 2>&1 || { cat daruma-go-check.log; exit 1; }
cat daruma-go-check.log

%files
%defattr(-,root,wheel,-)
%{app}
# Plan 9 host build launchers are not runnable on Darwin. The SRPM retains them.
%exclude %{app}/src/all.rc
%exclude %{app}/src/clean.rc
%exclude %{app}/src/make.rc
%exclude %{app}/src/run.rc
%exclude %{app}/bin/daruma-go-clang
%exclude %{app}/bin/daruma-go-clang++
%{_bindir}/go
%{_bindir}/gofmt
%license %{_defaultlicensedir}/%{name}/LICENSE
%license %{_defaultlicensedir}/%{name}/PATENTS

%files cgo
%{app}/bin/daruma-go-clang
%{app}/bin/daruma-go-clang++
%{_bindir}/daruma-go-clang
%{_bindir}/daruma-go-clang++
