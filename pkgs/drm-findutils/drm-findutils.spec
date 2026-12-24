# SPEC file for drm-findutils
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
# ODTS Task: #149
#   https://github.com/Nijida-Studio/Daruma-Project/issues/149

Name:           drm-findutils
Version:        4.11.0
Release:        1
Summary:        GNU filesystem search and argument processing utilities
License:        GPL-3.0-or-later AND GFDL-1.3-or-later
URL:            https://www.gnu.org/software/findutils/
Source0:        https://ftp.gnu.org/gnu/findutils/findutils-%{version}.tar.xz
# Source0 SHA256: bfd19cb06cc71f3352d567e90284d8cdac02ac89774bbeadf0b533b0c11432fd
Source99:       daruma-dsym-gnu.sh
Patch0:         darwin-tests.patch

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-gettext
Requires:       drm-libiconv
Requires:       drm-coreutils
Requires:       drm-bash
Requires:       drm-sed
Requires:       drm-grep
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__xz}
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-pkgconf
BuildRequires:  drm-sed
BuildRequires:  drm-grep
BuildRequires:  drm-gawk
BuildRequires:  drm-diffutils
BuildRequires:  drm-bash
BuildRequires:  drm-dejagnu
BuildRequires:  drm-coreutils
Provides:       findutils = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
GNU filesystem search and argument processing utilities for Apple Silicon macOS.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and sources from this build of %{name}.

%prep
echo 'bfd19cb06cc71f3352d567e90284d8cdac02ac89774bbeadf0b533b0c11432fd  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n findutils-%{version}
%patch -P 0 -p1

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
export CONFIG_SHELL="%{_bindir}/bash"
export MSGFMT="%{_bindir}/msgfmt"
./configure --prefix=%{_prefix} --libdir=%{_libdir} --mandir=%{_mandir} --infodir=%{_datadir}/info --enable-nls --with-libintl-prefix=%{_prefix} --with-libiconv-prefix=%{_prefix} --localstatedir=/var/opt/daruma --libexecdir=%{_prefix}/libexec
%{__make} -j8

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_datadir}/info/dir"
install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
# Use the packaged shell for the optional, manually invoked database builder.
%{_bindir}/sed -i '1c#!%{_bindir}/bash' "%{buildroot}%{_bindir}/updatedb"
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset B W T P
export HOME="$PWD/test-home" TMPDIR="$PWD/test-tmp"
mkdir -p "$HOME" "$TMPDIR"
# #149: the xargs signal test pulls dgettext from static gnulib on Darwin.
%{__make} -j6 check 'tests_xargs_test_sigusr_LDADD=$(LDADD) $(LIBINTL)'
bin="%{buildroot}%{_bindir}"
mkdir -p sample
echo hello > "sample/Grüße 1"
"$bin/find" sample -type f -print0 | "$bin/xargs" -0 %{_bindir}/cat | grep -Fx hello
test -x "$bin/locate"
test -x "$bin/updatedb"
test -x "%{buildroot}%{_prefix}/libexec/frcode"

%files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/
%{_bindir}/*
%{_mandir}/man1/*
%{_datadir}/info/*
%{_datadir}/locale/
%{_mandir}/man5/*
%{_prefix}/libexec/frcode

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
