# SPEC file for drm-autoconf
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
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #157
#   https://github.com/Nijida-Studio/Daruma-Project/issues/157
# ODTS Task: #163
#   https://github.com/Nijida-Studio/Daruma-Project/issues/163
# ODTS Task: #165
#   https://github.com/Nijida-Studio/Daruma-Project/issues/165
# ODTS Task: #19
#   https://github.com/Nijida-Studio/Daruma-Project/issues/19

Name:           drm-autoconf
Version:        2.73
Release:        3
Summary:        GNU configure script generator
License:        GPL-3.0-or-later AND (GPL-3.0-or-later WITH Autoconf-exception-3.0) AND GFDL-1.3-or-later
URL:            https://www.gnu.org/software/autoconf/
Source0:        https://ftp.gnu.org/gnu/autoconf/autoconf-%{version}.tar.xz
# Source0 SHA256: 9fd672b1c8425fac2fa67fa0477b990987268b90ff36d5f016dae57be0d6b52e
Patch0:         drm-autoconf-%{version}-gettext-lib-ld.patch
# Patch0 SHA256: a6914d9b0a44bde0c879f9b3d7dae236fa6a86bfbd30819c132d0e2dde69fc73
BuildArch:      noarch

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-m4
Requires:       drm-perl
Requires:       drm-gawk
Requires:       drm-sed
Requires:       drm-grep
BuildRequires:  daruma-base-system
BuildRequires:  drm-m4
BuildRequires:  drm-perl
BuildRequires:  drm-sed
BuildRequires:  drm-coreutils
BuildRequires:  drm-diffutils
BuildRequires:  drm-patch
BuildRequires:  drm-texinfo
BuildRequires:  %{__gzip}
BuildRequires:  drm-libtool
BuildRequires:  drm-gawk
BuildRequires:  drm-grep
# Bootstrap test providers; Autoconf and Automake are a cyclic group.
BuildRequires:  drm-automake
BuildRequires:  drm-gettext
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}

Provides:       autoconf = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%description
GNU Autoconf generates portable configure scripts from macro templates.
Daruma supplies its own GNU M4 and Perl interpreter.

%prep
echo "9fd672b1c8425fac2fa67fa0477b990987268b90ff36d5f016dae57be0d6b52e  %{SOURCE0}" | %{_bindir}/sha256sum --check -
echo "a6914d9b0a44bde0c879f9b3d7dae236fa6a86bfbd30819c132d0e2dde69fc73  %{PATCH0}" | %{_bindir}/sha256sum --check -
%setup -q -n autoconf-%{version}
%{__patch} --batch --fuzz=0 -p1 < "%{PATCH0}"

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS FFLAGS FCFLAGS OBJCFLAGS OBJCXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export M4="%{_bindir}/m4"
export PERL="%{_bindir}/perl"
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT

test "$(uname -m)" = arm64

./configure \
    --prefix="%{_prefix}" \
    --bindir="%{_bindir}" \
    --datadir="%{_datadir}" \
    --mandir="%{_mandir}" \
    --infodir="%{_datadir}/info" \
    --sysconfdir="%{_sysconfdir}"

%{__make}

%install
unset CFLAGS CPPFLAGS CXXFLAGS FFLAGS FCFLAGS OBJCFLAGS OBJCXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export M4="%{_bindir}/m4"
export PERL="%{_bindir}/perl"
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT
%{__make} install DESTDIR="%{buildroot}"

rm -f "%{buildroot}%{_datadir}/info/dir"
mkdir -p "%{buildroot}%{_defaultdocdir}/packages/%{name}"
%{_bindir}/install -m 0644 AUTHORS NEWS README COPYING* \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS FFLAGS FCFLAGS OBJCFLAGS OBJCXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export M4="%{_bindir}/m4"
export PERL="%{_bindir}/perl"
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT
# ODTS #157: run the unchanged upstream testsuite.
unset GFORTRAN_UNBUFFERED_ALL
%{__make} check TESTSUITEFLAGS=-j4

# Verify the actual interpreter and M4 defaults of the staged tools.
for tool in autoconf autoheader autom4te autoreconf autoscan autoupdate ifnames; do
    program="%{buildroot}%{_bindir}/$tool"
    test -x "$program"
    test "$(%{_bindir}/head -n 1 "$program")" = '#! %{_bindir}/perl'
done
%{_bindir}/grep -F "my \$m4 = \$ENV{\"M4\"} || '%{_bindir}/m4';" \
    "%{buildroot}%{_bindir}/autom4te" >/dev/null

%files
%defattr(-,root,wheel,-)
%{_bindir}/autoconf
%{_bindir}/autoheader
%{_bindir}/autom4te
%{_bindir}/autoreconf
%{_bindir}/autoscan
%{_bindir}/autoupdate
%{_bindir}/ifnames
%{_datadir}/autoconf/
%{_datadir}/info/autoconf.info*
%{_datadir}/info/standards.info*
%{_mandir}/man1/*
%dir %{_defaultdocdir}/packages/%{name}
%license %{_defaultdocdir}/packages/%{name}/COPYING*
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/README
