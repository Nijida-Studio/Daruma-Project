# SPEC file for drm-tk
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #347
# https://github.com/Nijida-Studio/Daruma-Project/issues/347
Name:           drm-tk
Version:        8.6.19
Release:        1
Summary:        Native Aqua graphical toolkit for Tcl
License:        TCL
URL:            https://www.tcl-lang.org/
Source0:        https://downloads.sourceforge.net/project/tcl/Tcl/%{version}/tk%{version}-src.tar.gz
Source1:        drm-tk-knownerrors-%{version}-%{release}.md
Source99:       daruma-dsym.sh
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-llvm21 >= 21.1.8
BuildRequires:  drm-tcl-devel >= 8.6.19
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Requires:       daruma-skeleton
Requires:       drm-tcl >= 8.6.19
Requires:       drm-tcl < 9
Requires:       drm-zlib
Provides:       tk = %{version}-%{release}
# TK-001: provisional 8.6.19-1 acceptance explicitly deferred; enable the
# original full Aqua suite with --with aqua_acceptance for the MS8 retest.
%bcond_with aqua_acceptance
%global app /opt/daruma.opt/tk
%global tcl /opt/daruma.opt/tcl
%global llvm /opt/daruma.opt/llvm21
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native Aqua/Cocoa Tk graphical toolkit for Apple Silicon Daruma, including
its Tcl scripts, wish interpreter, widgets, photography and theme support.
Tk remains separate from the Tcl interpreter and Python bindings.

%package devel
Summary:        Headers, stubs and native build metadata for Tk
Requires:       %{name} = %{version}-%{release}
Requires:       drm-tcl-devel >= 8.6.19
%description devel
Public and private Tk headers, stub archive, pkg-config and TEA metadata.

%package debug
Summary:        Matching Mach-O debug symbols and sources for Tk
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Debug symbols and mapped source files matching the native build.

%prep
printf '%%s  %%s\n' 819e4b60ff0ff37595673d69848a90377503366728a310ec9c7af0ef4eb7d013 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' b2ccd929fc12314bf4834136ce11b99b8debb9659e9093e1b35034b2baa241e2 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
%setup -q -n tk%{version}

%build
export PATH="%{llvm}/bin:%{tcl}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH TCLLIBPATH TK_LIBRARY TCL_LIBRARY
export CC="%{llvm}/bin/clang" CXX="%{llvm}/bin/clang++" SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG="%{_bindir}/pkgconf" PKG_CONFIG_LIBDIR="%{tcl}/lib/pkgconfig:%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export CPPFLAGS="-I%{tcl}/include -I%{_includedir}"
export CFLAGS="-O2 -g -gdwarf-4 -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LDFLAGS="-arch arm64 -L%{tcl}/lib -L%{_libdir}"
cd unix
./configure --prefix="%{app}" --with-tcl="%{tcl}/lib" --enable-aqua=yes --without-x --enable-threads --enable-shared --enable-64bit --disable-framework
%{__make} -j4

%install
export PATH="%{llvm}/bin:%{tcl}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
root="%{buildroot}%{app}"
cd unix
%{__make} install install-private-headers DESTDIR="%{buildroot}"
cd ..
/usr/bin/install -d "%{buildroot}%{_bindir}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 license.terms "%{buildroot}%{_defaultlicensedir}/%{name}/"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/%{name}"
/usr/bin/install -m 0644 "%{SOURCE1}" "%{buildroot}%{_defaultdocdir}/%{name}/knownerrors-%{version}-%{release}.md"
ln -s wish8.6 "$root/bin/wish"
ln -s "%{app}/bin/wish8.6" "%{buildroot}%{_bindir}/wish8.6"
ln -s wish8.6 "%{buildroot}%{_bindir}/wish"
sed -i -e "s|$PWD/unix|%{app}/lib|g" -e "s|$PWD|%{app}|g" "$root/lib/tkConfig.sh"
if grep -F "$PWD" "$root/lib/tkConfig.sh"; then exit 1; fi
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{app}" "%{debug_path}"

%check
export PATH="%{llvm}/bin:%{tcl}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
mkdir -p "$HOME" "$TMPDIR"
root="%{buildroot}%{app}"
for f in "$root/bin/wish8.6" "$root/lib/libtk8.6.dylib" "$root/lib/libtkstub8.6.a"; do
  test "$(/usr/bin/lipo -archs "$f")" = arm64
done
/usr/bin/otool -D "$root/lib/libtk8.6.dylib" | grep -Fx '%{app}/lib/libtk8.6.dylib'
/usr/bin/otool -L "$root/bin/wish8.6" | grep -F '%{tcl}/lib/libtcl8.6.dylib'
/usr/bin/otool -L "$root/bin/wish8.6" "$root/lib/libtk8.6.dylib" | grep -F '/System/Library/Frameworks/Cocoa.framework/'
if /usr/bin/otool -L "$root/bin/wish8.6" "$root/lib/libtk8.6.dylib" | grep -E '^[[:space:]]+/opt/homebrew/|^[[:space:]]+/opt/daruma.org/rpm/build/'; then exit 1; fi
%if %{with aqua_acceptance}
# Use the staged package for verification; relink only the private build-tree
# test library to work without a live installation or DYLD environment leakage.
cd unix
%{__make} -W tkWindow.o DYLIB_INSTALL_DIR="$PWD" binaries
/usr/bin/otool -D libtk8.6.dylib | grep -Fx "$PWD/libtk8.6.dylib"
# Original classic and themed test suites, with the installed Daruma Tcl script
# directory instead of the upstream default referring to a Tcl source tree.
: > daruma-tk-test-input
ERROR_ON_FAILURES=1 %{__make} test "SHELL_ENV=TCL_LIBRARY=%{tcl}/lib/tcl8.6; export TCL_LIBRARY; TK_LIBRARY=$PWD/../library; export TK_LIBRARY;" TESTFLAGS="-verbose tbe" < daruma-tk-test-input > daruma-tk-check.log 2>&1 || { cat daruma-tk-check.log; exit 1; }
cat daruma-tk-check.log
awk '/Total.*Passed.*Skipped.*Failed/ {for(i=1;i<NF;i++) if($i=="Failed"){n++; if($(i+1)+0!=0) bad=1}} END{if(n<2 || bad) exit 1}' daruma-tk-check.log

%else
printf "%%s\n" "TK-001: Full Aqua classic/themed acceptance DEFERRED; provisional 8.6.19-1 candidate. See packaged knownerrors document. This is not a GUI suite pass."
%endif

%files
%defattr(-,root,wheel,-)
%{app}/bin
%{app}/lib/libtk8.6.dylib
%{app}/lib/tk8.6
%{app}/lib/Tk.icns
%{app}/lib/Tk.tiff
%{app}/man
%{_bindir}/wish8.6
%{_bindir}/wish
%license %{_defaultlicensedir}/%{name}/license.terms
%doc %{_defaultdocdir}/%{name}/knownerrors-%{version}-%{release}.md

%files devel
%defattr(-,root,wheel,-)
%{app}/include
%{app}/lib/libtkstub8.6.a
%{app}/lib/tkConfig.sh
%{app}/lib/pkgconfig

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
