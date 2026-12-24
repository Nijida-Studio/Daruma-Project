# SPEC file for drm-readline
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
# ODTS Task: #130
#   https://github.com/Nijida-Studio/Daruma-Project/issues/130

Name:           drm-readline
Version:        8.3
Release:        1
Summary:        GNU Readline and History libraries for interactive command lines
License:        GPL-3.0-or-later
URL:            https://www.gnu.org/software/readline/
Source0:        https://ftp.gnu.org/gnu/readline/readline-%{version}.tar.gz
# Source0 SHA256: fe5383204467828cd495ee8d1d3c037a7eba1389c22bc6a041f627976f9061cc
Patch1:         https://ftp.gnu.org/gnu/readline/readline-8.3-patches/readline83-001
Patch2:         https://ftp.gnu.org/gnu/readline/readline-8.3-patches/readline83-002
Patch3:         https://ftp.gnu.org/gnu/readline/readline-8.3-patches/readline83-003
Patch4:         https://ftp.gnu.org/gnu/readline/readline-8.3-patches/readline83-004
Patch5:         https://ftp.gnu.org/gnu/readline/readline-8.3-patches/readline83-005
Patch6:         https://ftp.gnu.org/gnu/readline/readline-8.3-patches/readline83-006
Source99:       daruma-dsym.sh

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-ncurses
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
BuildRequires:  drm-ncurses-devel
BuildRequires:  drm-patch
Provides:       readline = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
GNU Readline and History libraries for interactive command lines for Apple Silicon macOS.

%package devel
Summary:        Development interfaces for %{name}
Requires:       %{name} = %{version}-%{release}

%description devel
Headers and development files for software that uses %{name}.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and sources from this build of %{name}.

%prep
echo 'fe5383204467828cd495ee8d1d3c037a7eba1389c22bc6a041f627976f9061cc  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n readline-%{version}
echo '21f0a03106dbe697337cd25c70eb0edbaa2bdb6d595b45f83285cdd35bac84de  %{PATCH1}' | /usr/bin/shasum -a 256 -c -
%{?daruma_stage}%{!?daruma_stage:%{_prefix}}/bin/patch -p0 < "%{PATCH1}"
echo 'e27364396ba9f6debf7cbaaf1a669e2b2854241ae07f7eca74ca8a8ba0c97472  %{PATCH2}' | /usr/bin/shasum -a 256 -c -
%{?daruma_stage}%{!?daruma_stage:%{_prefix}}/bin/patch -p0 < "%{PATCH2}"
echo '72dee13601ce38f6746eb15239999a7c56f8e1ff5eb1ec8153a1f213e4acdb29  %{PATCH3}' | /usr/bin/shasum -a 256 -c -
%{?daruma_stage}%{!?daruma_stage:%{_prefix}}/bin/patch -p0 < "%{PATCH3}"
echo '1f189c4566aa35950964647b9ec3be1a821e42b86048129c63eb7f9d4d2f5a74  %{PATCH4}' | /usr/bin/shasum -a 256 -c -
%{?daruma_stage}%{!?daruma_stage:%{_prefix}}/bin/patch -p0 < "%{PATCH4}"
echo '5481adbe161c9f6ba972c74db9e18c7aa351d3df3035cc4a673a1aa06247d1c6  %{PATCH5}' | /usr/bin/shasum -a 256 -c -
%{?daruma_stage}%{!?daruma_stage:%{_prefix}}/bin/patch -p0 < "%{PATCH5}"
echo '4ebd261a608287796e171af0ea9af5a1e3122e46672accda2484b6698c47c1a4  %{PATCH6}' | /usr/bin/shasum -a 256 -c -
%{?daruma_stage}%{!?daruma_stage:%{_prefix}}/bin/patch -p0 < "%{PATCH6}"
# ODTS #130: Darwin defaults to the SDK ncurses even when configure selects ncursesw.
/usr/bin/sed -i '' "s/SHLIB_LIBS='-lncurses'/SHLIB_LIBS='-lncursesw'/" support/shobj-conf
%build
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CXXFLAGS="$CFLAGS"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir} -Wl,-headerpad_max_install_names"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export bash_cv_termcap_lib=libncursesw
export CPPFLAGS="-I%{?daruma_stage}%{!?daruma_stage:%{_prefix}}/include/ncursesw $CPPFLAGS"
export LDFLAGS="-L%{?daruma_stage}%{!?daruma_stage:%{_prefix}}/lib $LDFLAGS"
./configure --prefix=%{_prefix} --libdir=%{_libdir} --mandir=%{_mandir} --infodir=%{_datadir}/info --disable-static --enable-shared --disable-install-examples
%{__make} -j6

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_datadir}/info/dir"
install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"

%{?daruma_finish}
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{?daruma_stage:export DYLD_LIBRARY_PATH="%{daruma_stage}/lib"}
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"


export DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}:%{?daruma_stage}%{!?daruma_stage:%{_prefix}}/lib"
cat > rltest.c <<'END'
#include <stdio.h>
#include <readline/readline.h>
#include <readline/history.h>
#include <string.h>
int main(void) {
    using_history();
    add_history("daruma");
    char *s = readline("");
    return !s || strcmp(s,"hello") || history_length!=1 || strcmp(history_get(1)->line,"daruma");
}
END
"$CC" -I"%{buildroot}%{_includedir}" -L"%{buildroot}%{_libdir}" rltest.c -lreadline -o rltest
echo hello | ./rltest
/usr/bin/otool -L "%{buildroot}%{_libdir}/libreadline.dylib" | grep -F "%{_libdir}/libncursesw."

%files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/
%{_libdir}/libreadline.[0-9]*.dylib
%{_libdir}/libhistory.[0-9]*.dylib
%{_mandir}/man3/*
%{_datadir}/info/*

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/readline/
%{_libdir}/libreadline.dylib
%{_libdir}/libhistory.dylib
%{_libdir}/pkgconfig/*.pc

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
