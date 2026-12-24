# SPEC file for drm-expect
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
# ODTS Task: #152
#   https://github.com/Nijida-Studio/Daruma-Project/issues/152

Name:           drm-expect
Version:        5.45.4
Release:        1
Summary:        Expect interactive process automation for Tcl
License:        LicenseRef-Public-Domain
URL:            https://downloads.sourceforge.net/project/expect/Expect/5.45.4/
Source0:        https://downloads.sourceforge.net/project/expect/Expect/5.45.4/expect5.45.4.tar.gz
# Source0 SHA256: 49a7da83b0bdd9f46d04a04deec19c7767bb9a323e40c4781f89caf760b92c34
Source99:       daruma-dsym-gnu.sh
BuildRequires:  drm-gcc >= 16.2.0
Requires:       daruma-base-system
Requires:       daruma-skeleton
Requires:       drm-tcl
Requires:       drm-coreutils
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  drm-coreutils
BuildRequires:  drm-sed
BuildRequires:  drm-grep
BuildRequires:  drm-gawk
BuildRequires:  %{__gzip}
BuildRequires:  drm-tcl-devel

%global app /opt/daruma.opt/expect
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}
%description
Expect interactive process automation for Tcl for Daruma on Apple Silicon.

%package devel
Summary:        Development files for expect
Requires:       %{name} = %{version}-%{release}
%description devel
Headers and development interfaces for expect.

%package debug
Summary:        Debug symbols and sources for expect
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching Mach-O symbols and sources for expect.

%prep
echo '49a7da83b0bdd9f46d04a04deec19c7767bb9a323e40c4781f89caf760b92c34  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n expect%{version}
# The bundled config.sub predates AArch64. Use the native compiler triplet.
sed -i "s/| arm-[*]/| aarch64-* | arm-*/" tclconfig/config.sub

# Darwin prototypes missing from the upstream 5.45.4 translation units.
sed -i '/^#include "expect_cf.h"/a #include <util.h>\nextern char *expErrnoMsg(int);' pty_termios.c
sed -i '/^#include "expect_cf.h"/a #include <unistd.h>\n#define SETPGRP_VOID 1\nextern void exp_init_tty(void);' exp_clib.c
sed -i '/^#include "expect_cf.h"/a #include <sys/ioctl.h>' exp_win.c
sed -i '/^#include "exp_tty_in.h"/a extern int exp_tty_cooked_echo(Tcl_Interp *, exp_tty *, int *, int *);' exp_main_sub.c
sed -i '/^#include "exp_command.h"/a extern void exp_background_channelhandler(ClientData, int);' exp_chan.c

%build
%{daruma_compilers}
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CPPFLAGS="-I/usr/local/include"
export LDFLAGS="-arch arm64 -L/usr/local/lib"
# Separate CLI and headers, Tcl extension in the interpreter's package path.
tcl=/opt/daruma.opt/tcl
export CFLAGS="$CFLAGS -std=gnu17 -Wno-error=implicit-int -Wno-error=implicit-function-declaration -Wno-error=incompatible-pointer-types"
/usr/bin/script -q /dev/null ./configure --build="$($CC -dumpmachine)" --prefix=%{app} --exec-prefix=%{app} --mandir=%{app}/man --with-tcl="$tcl/lib" --with-tclinclude="$tcl/include" --enable-shared
%{__make} -j6 SHLIB_LD='${CC} -dynamiclib ${CFLAGS} -current_version %{version} -compatibility_version %{version} -Wl,-install_name,%{app}/lib/expect%{version}/$@' TCLSH_PROG="$tcl/bin/tclsh"

%install
%{daruma_compilers}
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"

root="%{buildroot}%{app}"
%{__make} install DESTDIR="%{buildroot}" TCLSH_PROG=/opt/daruma.opt/tcl/bin/tclsh
install -d "%{buildroot}%{_bindir}" "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}/opt/daruma.opt/tcl/lib"
install -m644 license.terms "%{buildroot}%{_defaultlicensedir}/%{name}/"
ln -s %{app}/bin/expect "%{buildroot}%{_bindir}/expect"
ln -s %{app}/lib/expect%{version} "%{buildroot}/opt/daruma.opt/tcl/lib/expect%{version}"
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{app}" "%{debug_path}"

%check
%{daruma_compilers}
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"

export HOME="$PWD/test-home" TMPDIR="$PWD/test-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{__make} test TCLSH_PROG=/opt/daruma.opt/tcl/bin/tclsh > test.log 2>&1 || { cat test.log; exit 1; }
cat test.log
grep -E 'Total[[:space:]]+[0-9]+.*Failed[[:space:]]+0$' test.log
if grep -E "FAILED|^stty:" test.log; then exit 1; fi

%files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/
%{_bindir}/expect
/opt/daruma.opt/tcl/lib/expect%{version}
%dir %{app}
%{app}/bin/
%{app}/lib/
%{app}/man/

%files devel
%defattr(-,root,wheel,-)
%{app}/include/

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
