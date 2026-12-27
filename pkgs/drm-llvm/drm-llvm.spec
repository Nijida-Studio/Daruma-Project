# Daruma – a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #235 – native general-purpose self-hosting LLVM/Clang toolchain
%global app /opt/daruma.opt/llvm
%global debug_path /usr/local/src/debug/%{name}-%{version}-%{release}
Name:           drm-llvm
Version:        23.1.8
Release:        1
Summary:        Native LLVM 23 and Clang toolchain
License:        Apache-2.0 WITH LLVM-exception
URL:            https://llvm.org/
Source0:        https://github.com/llvm/llvm-project/releases/download/llvmorg-%{version}/llvm-project-%{version}.src.tar.xz
# SHA256: 3c29e3e3f31b01df916fabbbf3590bb1901e6e88f96daa1891f9722a33916433
Source1:        https://github.com/llvm/llvm-project/releases/download/llvmorg-%{version}/llvm-project-%{version}.src.tar.xz.sig
# SHA256: b28945d031922f7231c062f5a0b0bcfb2c21d6bf0f899cbce7dab26f48bcdbdd
Source2:        llvm-23.1.8-release-keys.asc
# SHA256: f38bd19b7f2d22cafa755841e6ce9375b9a2e6d41f7b974e4953d6b084839001
# Release-manager detached signature verified: D574BD5D1D0E98895E3BF90044F2485E45D59042.
Source99:       daruma-llvm-dsym.sh
# Generate shared compiler-rt assembly helpers once at configure time.
# Identical source bytes and architecture compile definitions are retained.
Patch0:         llvm23-atomic-helper-generation.patch
# #329: avoid a process-exit TimerGroup destructor in unrelated clients.
# Keep the original bundler timing operations under LLVM's managed registry.
Patch1:         llvm23-managed-offload-timers.patch
# Temporary Daruma workaround (#343) for Darwin/dead-strip.c only.
# Investigate Apple ld metadata retention and remove once the original
# test passes with the default linker. Keep both FileCheck assertions.
Patch2:         llvm23-temporary-dead-strip-lld.patch
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-cmake
BuildRequires:  drm-coreutils
BuildRequires:  drm-libarchive
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__xz}
BuildRequires:  drm-pkgconf
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-zstd-devel
BuildRequires:  drm-libxml2-devel
BuildRequires:  drm-libffi-devel
BuildRequires:  drm-curl-devel
Requires:       daruma-base-system
Requires:       daruma-skeleton
Requires:       drm-zlib
Requires:       drm-zstd
Requires:       drm-libxml2
Requires:       drm-libffi
Requires:       drm-curl

%description
Native arm64 LLVM, Clang and LLD with matching compiler-rt for general-purpose
Daruma development. Versioned command aliases coexist with the LLVM 21
compatibility toolchain for CPython JIT.

%package devel
Summary:        LLVM 23 headers, static libraries and CMake configuration
Requires:       %{name} = %{version}-%{release}
%description devel
Native development headers, static libraries and CMake metadata.

%package debug
Summary:        LLVM 23 matching Darwin debug symbols and sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matched Mach-O dSYMs with mapped line-table debug information and sources.

%prep
printf '%s  %s\n' 3c29e3e3f31b01df916fabbbf3590bb1901e6e88f96daa1891f9722a33916433 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%s  %s\n' b28945d031922f7231c062f5a0b0bcfb2c21d6bf0f899cbce7dab26f48bcdbdd '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%s  %s\n' f38bd19b7f2d22cafa755841e6ce9375b9a2e6d41f7b974e4953d6b084839001 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
%setup -q -n llvm-project-%{version}.src
%patch -P 0 -p1
%patch -P 1 -p1
%patch -P 2 -p1

%build
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH CFLAGS CXXFLAGS CPPFLAGS LDFLAGS CMAKE_PREFIX_PATH CMAKE_MODULE_PATH CMAKE_TOOLCHAIN_FILE CMAKE_GENERATOR PYTHONPATH PYTHONHOME PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG=/usr/local/bin/pkg-config PKG_CONFIG_LIBDIR=/usr/local/lib/pkgconfig:/usr/local/share/pkgconfig
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
mkdir -p "$HOME" "$TMPDIR"
# Initial bootstrap: Apple Clang and existing Python 3.14 only. A second
# independent self-hosting build with the resulting Daruma Clang is required.
# Matching native C++ runtimes and Rust revalidation remain separate scope.
debugflags="-O2 -gline-tables-only -DNDEBUG -fdebug-prefix-map=$PWD=%{debug_path}/source"
runtimeargs="-DCMAKE_C_FLAGS_RELWITHDEBINFO=$debugflags;-DCMAKE_CXX_FLAGS_RELWITHDEBINFO=$debugflags;-DCMAKE_ASM_FLAGS_RELWITHDEBINFO=$debugflags"
%{__cmake} -G 'Unix Makefiles' -S llvm -B build \
  -DCMAKE_MAKE_PROGRAM=%{__make} \
  -DCMAKE_C_COMPILER=/usr/bin/clang -DCMAKE_CXX_COMPILER=/usr/bin/clang++ \
  -DCMAKE_BUILD_TYPE=RelWithDebInfo \
  -DCMAKE_C_FLAGS_RELWITHDEBINFO="$debugflags" \
  -DCMAKE_CXX_FLAGS_RELWITHDEBINFO="$debugflags" \
  "-DBUILTINS_CMAKE_ARGS=$runtimeargs" "-DRUNTIMES_CMAKE_ARGS=$runtimeargs" \
  -DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_OSX_SYSROOT="$SDKROOT" -DCMAKE_OSX_DEPLOYMENT_TARGET=13.0 \
  -DCMAKE_INSTALL_PREFIX=%{app} -DCMAKE_PREFIX_PATH=/usr/local \
  -DCMAKE_IGNORE_PREFIX_PATH=/opt/homebrew -DCMAKE_INSTALL_RPATH_USE_LINK_PATH=OFF \
  -DCMAKE_INSTALL_RPATH=%{app}/lib \
  -DPython3_EXECUTABLE=/usr/local/bin/python3 -DPKG_CONFIG_EXECUTABLE=/usr/local/bin/pkg-config \
  -DLLVM_TARGETS_TO_BUILD=AArch64 -DLLVM_DEFAULT_TARGET_TRIPLE=arm64-apple-darwin \
  '-DLLVM_ENABLE_PROJECTS=clang;lld' -DLLVM_ENABLE_RUNTIMES=compiler-rt \
  -DLLVM_ENABLE_ASSERTIONS=ON -DLLVM_ENABLE_RTTI=ON -DLLVM_ENABLE_EH=ON \
  -DLLVM_BUILD_LLVM_DYLIB=ON -DLLVM_LINK_LLVM_DYLIB=ON -DCLANG_LINK_CLANG_DYLIB=ON \
  -DLLVM_ENABLE_FFI=FORCE_ON -DFFI_INCLUDE_DIRS=/usr/local/include -DFFI_LIBRARIES=/usr/local/lib/libffi.dylib \
  -DLLVM_ENABLE_ZLIB=FORCE_ON -DZLIB_INCLUDE_DIR=/usr/local/include -DZLIB_LIBRARY=/usr/local/lib/libz.dylib \
  -DLLVM_ENABLE_ZSTD=FORCE_ON -Dzstd_INCLUDE_DIR=/usr/local/include -Dzstd_LIBRARY=/usr/local/lib/libzstd.dylib \
  -DLLVM_ENABLE_LIBXML2=FORCE_ON -DLIBXML2_INCLUDE_DIR=/usr/local/include/libxml2 -DLIBXML2_LIBRARY=/usr/local/lib/libxml2.dylib \
  -DLLVM_ENABLE_CURL=FORCE_ON -DCURL_INCLUDE_DIR=/usr/local/include -DCURL_LIBRARY=/usr/local/lib/libcurl.dylib \
  -DLLVM_ENABLE_LIBEDIT=OFF -DLLVM_ENABLE_LIBPFM=OFF -DLLVM_ENABLE_Z3_SOLVER=OFF \
  -DLLVM_INCLUDE_TESTS=ON -DLLVM_INCLUDE_EXAMPLES=OFF -DLLVM_INCLUDE_BENCHMARKS=OFF -DLLVM_INSTALL_UTILS=ON \
  -DLLVM_ENABLE_SPHINX=OFF -DLLVM_ENABLE_DOXYGEN=OFF \
  '-DLLVM_LIT_ARGS=-sv --show-unsupported --show-xfail' \
  -DCOMPILER_RT_ENABLE_IOS=OFF -DCOMPILER_RT_ENABLE_WATCHOS=OFF -DCOMPILER_RT_ENABLE_TVOS=OFF -DCOMPILER_RT_ENABLE_XROS=OFF
%{__cmake} --build build --parallel 4

%install
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
DESTDIR="%{buildroot}" %{__cmake} --install build
root="%{buildroot}%{app}"
mkdir -p "%{buildroot}%{_bindir}" "%{buildroot}%{_defaultlicensedir}/%{name}"
# License texts must be preserved individually despite identical basenames.
for sub in llvm clang lld compiler-rt; do install -m644 "$sub/LICENSE.TXT" "%{buildroot}%{_defaultlicensedir}/%{name}/$sub-LICENSE.TXT"; done
# Expose versioned and general-purpose tool names; no Apple SDK files change.
# Host installation remains subject to a separate conflict check.
for name in clang clang++ llvm-config llvm-readobj llvm-objdump llvm-dwarfdump llvm-ar llvm-nm llvm-ranlib llvm-strip llvm-dis llvm-as llc opt lli lld ld64.lld; do
  test -x "$root/bin/$name"
  ln -s "%{app}/bin/$name" "%{buildroot}%{_bindir}/$name-23"
  ln -s "%{app}/bin/$name" "%{buildroot}%{_bindir}/$name"
done
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{app}" "%{debug_path}"

%check
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
export HOME="$PWD/daruma-test-home"
# Darwin UNIX socket path limits require a short private test directory.
# Keep all upstream socket assertions and isolate concurrent builds.
checktmp="$(/usr/bin/mktemp -d /tmp/drm-llvm23-check.XXXXXX)"
export TMPDIR="$checktmp"
trap '/bin/rm -rf "$checktmp"' EXIT
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
# Run original applicable compiler, LLVM and linker suites. No expected
# results are modified. Runtime suites remain separate targets.
# Lit per-test timeouts require psutil, unavailable in the bootstrap Python.
# Bound the whole original suite with GNU timeout; a timeout remains a failure.
check_failed=0
for suite in check-llvm check-clang check-lld check-compiler-rt; do
  if /usr/local/bin/timeout -k 15s 90m %{__cmake} --build build --target "$suite" --parallel 4; then
    printf '%s: completed\n' "$suite"
  else
    rc=$?
    printf '%s: failed (exit %s)\n' "$suite" "$rc"
    check_failed=1
  fi
done
test "$check_failed" = 0
build/bin/clang --version
build/bin/llvm-config --version
for tool in clang llvm-readobj llvm-objdump llvm-dwarfdump; do test -x "build/bin/$tool"; done

%files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/
%{app}/
%exclude %{app}/include/
%exclude %{app}/lib/*.a
%exclude %{app}/lib/cmake/
%{_bindir}/clang-23
%{_bindir}/clang
%{_bindir}/clang++-23
%{_bindir}/clang++
%{_bindir}/llvm-config-23
%{_bindir}/llvm-config
%{_bindir}/llvm-readobj-23
%{_bindir}/llvm-readobj
%{_bindir}/llvm-objdump-23
%{_bindir}/llvm-objdump
%{_bindir}/llvm-dwarfdump-23
%{_bindir}/llvm-dwarfdump
%{_bindir}/llvm-ar-23
%{_bindir}/llvm-ar
%{_bindir}/llvm-nm-23
%{_bindir}/llvm-nm
%{_bindir}/llvm-ranlib-23
%{_bindir}/llvm-ranlib
%{_bindir}/llvm-strip-23
%{_bindir}/llvm-strip
%{_bindir}/llvm-dis-23
%{_bindir}/llvm-dis
%{_bindir}/llvm-as-23
%{_bindir}/llvm-as
%{_bindir}/llc-23
%{_bindir}/llc
%{_bindir}/opt-23
%{_bindir}/opt
%{_bindir}/lli-23
%{_bindir}/lli
%{_bindir}/lld-23
%{_bindir}/lld
%{_bindir}/ld64.lld-23
%{_bindir}/ld64.lld

%files devel
%defattr(-,root,wheel,-)
%{app}/include/
%{app}/lib/*.a
%{app}/lib/cmake/

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
