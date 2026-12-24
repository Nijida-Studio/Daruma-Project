# SPEC file for drm-ncurses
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
# ODTS Task: #131
#   https://github.com/Nijida-Studio/Daruma-Project/issues/131

Name:           drm-ncurses
Version:        6.6
Release:        1
Summary:        Wide-character terminal libraries, tools and terminfo data
License:        MIT
URL:            https://www.gnu.org/software/ncurses/
Source0:        https://ftp.gnu.org/gnu/ncurses/ncurses-%{version}.tar.gz
# Source0 SHA256: 355b4cbbed880b0381a04c46617b7656e362585d52e9cf84a67e2009b749ff11
Source99:       daruma-dsym.sh

Requires:       daruma-skeleton
Requires:       daruma-base-system
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
BuildRequires:  drm-pkgconf
Provides:       ncurses = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Wide-character terminal libraries, tools and terminfo data for Apple Silicon macOS.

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
echo '355b4cbbed880b0381a04c46617b7656e362585d52e9cf84a67e2009b749ff11  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n ncurses-%{version}

%build
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CXXFLAGS="$CFLAGS"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir}"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"

./configure --prefix=%{_prefix} --libdir=%{_libdir} --mandir=%{_mandir} --infodir=%{_datadir}/info --enable-widec --enable-ext-colors --enable-ext-mouse --with-shared --without-normal --without-debug --without-ada --disable-stripping --enable-pc-files --with-pkg-config=%{__pkg_config} --with-pkg-config-libdir=%{_libdir}/pkgconfig --disable-overwrite --with-default-terminfo-dir=%{_datadir}/terminfo --with-terminfo-dirs=%{_datadir}/terminfo
%{__make} -j6

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_datadir}/info/dir"
install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"

/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"


export TERMINFO="%{buildroot}%{_datadir}/terminfo"
export DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}"
"%{buildroot}%{_bindir}/infocmp" -A "$TERMINFO" xterm-256color > terminal.src
mkdir testdb
"%{buildroot}%{_bindir}/tic" -o testdb terminal.src
"%{buildroot}%{_bindir}/infocmp" -A testdb xterm-256color | grep xterm-256color
cat > probe.c <<'END'
#include <locale.h>
#include <curses.h>
int main(void) {
    cchar_t cell;
    if (!setlocale(LC_ALL,"en_US.UTF-8")) return 1;
    return setcchar(&cell, L"界", 0, 0, NULL) == ERR;
}
END
"$CC" -D_XOPEN_SOURCE_EXTENDED -I"%{buildroot}%{_includedir}" -I"%{buildroot}%{_includedir}/ncursesw" -L"%{buildroot}%{_libdir}" probe.c -lncursesw -o probe
/usr/bin/otool -L probe | grep -F "%{_libdir}/libncursesw."
./probe

%files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/
%{_bindir}/*
%exclude %{_bindir}/ncurses*-config
%{_libdir}/lib*.[0-9]*.dylib
%{_datadir}/terminfo/
%{_datadir}/tabset/
%{_mandir}/man*/*
%{_libdir}/terminfo

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/ncursesw/
%{_bindir}/ncurses*-config
%{_libdir}/pkgconfig/*.pc
%{_libdir}/libncursesw.dylib
%{_libdir}/libformw.dylib
%{_libdir}/libmenuw.dylib
%{_libdir}/libpanelw.dylib
%{_libdir}/libncurses++w.a

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
