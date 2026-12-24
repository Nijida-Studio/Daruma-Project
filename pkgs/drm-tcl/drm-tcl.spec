# SPEC file for drm-tcl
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
# ODTS Task: #151
#   https://github.com/Nijida-Studio/Daruma-Project/issues/151

Name:           drm-tcl
Version:        8.6.19
Release:        1
Summary:        Tool Command Language interpreter and shared library
License:        TCL
URL:            https://prdownloads.sourceforge.net/tcl/
Source0:        https://prdownloads.sourceforge.net/tcl/tcl8.6.19-src.tar.gz
# Source0 SHA256: 667c2d3302c90d9d8c7285a3de744ee8ad97e725b959b4049a0f45a1d7a65238
Source99:       daruma-dsym-gnu.sh
BuildRequires:  drm-gcc >= 16.2.0
Requires:       daruma-base-system
Requires:       daruma-skeleton
Requires:       drm-zlib
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  drm-coreutils
BuildRequires:  drm-sed
BuildRequires:  drm-grep
BuildRequires:  drm-gawk
BuildRequires:  %{__gzip}
BuildRequires:  drm-zlib-devel

%global app /opt/daruma.opt/tcl
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}
%description
Tool Command Language interpreter and shared library for Daruma on Apple Silicon.

%package devel
Summary:        Development files for tcl
Requires:       %{name} = %{version}-%{release}
%description devel
Headers and development interfaces for tcl.

%package debug
Summary:        Debug symbols and sources for tcl
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching Mach-O symbols and sources for tcl.

%prep
echo '667c2d3302c90d9d8c7285a3de744ee8ad97e725b959b4049a0f45a1d7a65238  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n tcl%{version}

%build
%{daruma_compilers}
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CPPFLAGS="-I/usr/local/include"
export LDFLAGS="-arch arm64 -L/usr/local/lib"
# Build the core first. Database drivers have separate external providers.
cd unix
./configure --prefix=%{app} --enable-threads --enable-shared --enable-64bit --disable-framework
%{__make} -j8 binaries libraries

%install
%{daruma_compilers}
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"

root="%{buildroot}%{app}"
cd unix
%{__make} install-binaries install-libraries install-msgs install-tzdata install-headers install-private-headers install-doc DESTDIR="%{buildroot}"
cd ..
install -d "%{buildroot}%{_bindir}" "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m644 license.terms "%{buildroot}%{_defaultlicensedir}/%{name}/"
ln -s tclsh8.6 "$root/bin/tclsh"
ln -s %{app}/bin/tclsh8.6 "%{buildroot}%{_bindir}/tclsh8.6"
ln -s tclsh8.6 "%{buildroot}%{_bindir}/tclsh"
sed -i -e "s|$PWD/unix|%{app}/lib|g" -e "s|$PWD|%{app}|g" "$root/lib/tclConfig.sh"
if grep -F "$PWD" "$root/lib/tclConfig.sh"; then exit 1; fi
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{app}" "%{debug_path}"

%check
%{daruma_compilers}
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"

export HOME="$PWD/test-home" TMPDIR="$PWD/test-tmp"
mkdir -p "$HOME" "$TMPDIR"
cd unix
# Child processes via Apple /bin/sh cannot rely on DYLD_* variables.
# Link the build-tree library with its local path after staging the package.
%{__make} -W tclBasic.o DYLIB_INSTALL_DIR="$PWD" binaries
/usr/bin/otool -D libtcl8.6.dylib | grep -Fx "$PWD/libtcl8.6.dylib"
%{__make} test-tcl > test.log 2>&1 || { cat test.log; exit 1; }
cat test.log
grep -E 'Total[[:space:]]+[0-9]+.*Failed[[:space:]]+0$' test.log
if grep -E '==== .* FAILED|Test files exiting with errors' test.log; then exit 1; fi

%files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/
%{_bindir}/tclsh*
%dir %{app}
%{app}/bin/
%dir %{app}/lib
%{app}/lib/*.dylib
%{app}/lib/tcl8*/
%{app}/man/

%files devel
%defattr(-,root,wheel,-)
%{app}/include/
%{app}/lib/tclConfig.sh
%{app}/lib/tclooConfig.sh
%{app}/lib/libtclstub*.a
%{app}/lib/pkgconfig/

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
