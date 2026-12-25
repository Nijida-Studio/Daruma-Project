# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# ODTS Task: #240
#   https://github.com/Nijida-Studio/Daruma-Project/issues/240

Name:           drm-libffi
Version:        3.8.3
Release:        1
Summary:        Portable foreign-function interface library
License:        MIT
URL:            https://github.com/libffi/libffi
Source0:        https://github.com/libffi/libffi/releases/download/v%{version}/libffi-%{version}.tar.gz
Source99:       daruma-dsym.sh
# Preserve GCC Darwin's existing struct packing but match both native compilers'
# register-sized stack slots for small non-HFA integer complex arguments.
Patch0:         libffi-3.8.3-darwin-complex-stack.patch
# Variadic unsigned long must be passed as unsigned long, not an int literal.
# The original expected values and test assertions are unchanged.
Patch1:         libffi-3.8.3-varargs-unsigned-long.patch
# Source0 SHA256 (official GitHub release asset digest): ec4eced49619165c5a18a66b00a0a501250e74eb1b0e7b6547c8beabf95a98e2

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-dejagnu
BuildRequires:  drm-expect
BuildRequires:  drm-texinfo
BuildRequires:  %{__patch}
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}
Provides:       libffi = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native libffi for calling functions by their runtime type descriptions on
Apple Silicon macOS.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Provides:       libffi-devel = %{version}-%{release}

%description devel
Headers, library links, static library, pkg-config metadata and developer
reference documentation for libffi.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' ec4eced49619165c5a18a66b00a0a501250e74eb1b0e7b6547c8beabf95a98e2 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libffi-%{version}
%patch -P 0 -p1
%patch -P 1 -p1

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CXXFLAGS="$CFLAGS"
export LDFLAGS="-arch arm64"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
# GCC Darwin emits its unwind data separately instead of placing the
# configure probe's inline .cfi_remember_state inside .cfi_startproc.
# Test the actual supported assembler form, including the FDE, before
# overriding that false-negative feature probe.
cat > daruma-cfi-probe.S <<'ASM'
.text
.globl _probe
.p2align 2
_probe:
.cfi_startproc
stp x29,x30,[sp,#-16]!
.cfi_adjust_cfa_offset 16
.cfi_rel_offset x29,0
.cfi_rel_offset x30,8
.cfi_remember_state
.cfi_restore_state
ldp x29,x30,[sp],#16
.cfi_adjust_cfa_offset -16
.cfi_restore x29
.cfi_restore x30
ret
.cfi_endproc
ASM
"$CC" $CFLAGS -c daruma-cfi-probe.S -o daruma-cfi-probe.o
/usr/bin/dwarfdump --eh-frame daruma-cfi-probe.o > daruma-cfi-probe.log
/usr/bin/grep -F 'FDE cie=' daruma-cfi-probe.log
/usr/bin/grep -F 'DW_CFA_remember_state' daruma-cfi-probe.log
/usr/bin/grep -F 'DW_CFA_restore_state' daruma-cfi-probe.log
rm -f daruma-cfi-probe.S daruma-cfi-probe.o
gcc_cv_as_cfi_pseudo_op=yes ./configure --disable-builddir --prefix="%{_prefix}" --libdir="%{_libdir}" \
    --includedir="%{_includedir}" --mandir="%{_mandir}" \
    --infodir="%{_infodir}" --enable-shared --enable-static
/usr/bin/grep -F "#define HAVE_AS_CFI_PSEUDO_OP 1" fficonfig.h
%{__make} -j2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
%{__make} -j2 install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libffi.la" "%{buildroot}%{_infodir}/dir"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README.md "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# DejaGnu uses the configured CC/CXX for test builds but independently looks
# up unversioned gcc/g++ for compiler metadata. Keep both in the native build
# toolchain with private aliases, without changing global command resolution.
mkdir -p "$PWD/daruma-test-bin"
ln -s "$CC" "$PWD/daruma-test-bin/gcc"
ln -s "$CXX" "$PWD/daruma-test-bin/g++"
export PATH="$PWD/daruma-test-bin:$PATH"
# Run all original tests and preserve their expected outputs.
%{__make} -j2 check
find testsuite -name '*.sum' -type f -print -exec cat {} \;
find testsuite -name '*.sum' -type f -exec grep -H '^# of expected passes' {} \; > daruma-ffi-test-summary.txt
test -s daruma-ffi-test-summary.txt
if find testsuite -name '*.sum' -type f -exec grep -H -E '^# of (unexpected failures|unexpected successes|unresolved testcases)' {} \; | grep -q .; then
    echo 'Unexpected DejaGnu result' >&2; exit 1
fi
library="%{buildroot}%{_libdir}/libffi.dylib"
test "$(/usr/bin/lipo -archs "$library")" = arm64
/usr/bin/otool -D "$library" | /usr/bin/grep -Fx '%{_libdir}/libffi.8.dylib'
/usr/bin/otool -L "$library"
if /usr/bin/otool -L "$library" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libffi.a")" = arm64

%files
%defattr(-,root,wheel,-)
%{_libdir}/libffi.[0-9]*.dylib
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE

%files devel
%defattr(-,root,wheel,-)
%{_libdir}/libffi.dylib
%{_libdir}/libffi.a
%{_includedir}/ffi.h
%{_includedir}/ffitarget.h
%{_libdir}/pkgconfig/libffi.pc
%{_mandir}/man3/ffi*.3*
%{_infodir}/libffi.info*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
