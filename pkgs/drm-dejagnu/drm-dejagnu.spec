# SPEC file for drm-dejagnu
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
# ODTS Task: #153
#   https://github.com/Nijida-Studio/Daruma-Project/issues/153
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #19
#   https://github.com/Nijida-Studio/Daruma-Project/issues/19

Name:           drm-dejagnu
Version:        1.6.3
Release:        3
Summary:        GNU framework for automated software testing
License:        GPL-3.0-or-later AND GFDL-1.3-no-invariants-or-later
URL:            https://www.gnu.org/software/dejagnu/
Source0:        https://ftp.gnu.org/gnu/dejagnu/dejagnu-%{version}.tar.gz
# Source0 SHA256: 87daefacd7958b4a69f88c6856dbd1634261963c414079d0c371f589cd66a2e3
BuildArch:      noarch

Requires:       drm-expect
Requires:       drm-tcl
BuildRequires:  drm-expect
BuildRequires:  drm-tcl
Requires:       daruma-skeleton
Requires:       daruma-base-system
BuildRequires:  daruma-base-system
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}

Provides:       dejagnu = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%description
DejaGnu is an automated testing framework used by GCC and other GNU
software.

%package devel
Summary:        DejaGNU C and C++ test interface
Requires:       %{name} = %{version}-%{release}
%description devel
Header for applications using the DejaGNU test interface.

%prep
echo '87daefacd7958b4a69f88c6856dbd1634261963c414079d0c371f589cd66a2e3  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n dejagnu-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export EXPECT=/usr/local/bin/expect
export TCLSH=/usr/local/bin/tclsh

test -x "$EXPECT"
test -x "$TCLSH"

./configure \
    --prefix="%{_prefix}" \
    --bindir="%{_bindir}" \
    --includedir="%{_includedir}" \
    --datadir="%{_datadir}" \
    --mandir="%{_mandir}" \
    --infodir="%{_datadir}/info" \
    --sysconfdir="%{_sysconfdir}" \
    --docdir="%{_defaultdocdir}/packages/%{name}"

%{__make}

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_datadir}/info/dir"

/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING \
    "%{buildroot}%{_defaultlicensedir}/%{name}/"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export EXPECT=/usr/local/bin/expect
export TCLSH=/usr/local/bin/tclsh
"$EXPECT" -c 'puts [list [info nameofexecutable] [info patchlevel] [info library] [package require Expect]]'
%{__make} check EXPECT="$EXPECT" TCLSH="$TCLSH"

DEJAGNULIBS="%{buildroot}%{_datadir}/dejagnu" \
    "%{buildroot}%{_bindir}/runtest" --version

%files
%defattr(-,root,wheel,-)
%{_bindir}/dejagnu
%{_bindir}/runtest
%{_datadir}/dejagnu/
%{_datadir}/info/dejagnu.info*
%{_mandir}/man1/dejagnu*.1*
%{_mandir}/man1/runtest.1*
%doc %{_defaultdocdir}/packages/%{name}/
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/dejagnu.h
