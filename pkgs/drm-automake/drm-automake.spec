# SPEC file for drm-automake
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
# ODTS Task: #178
#   https://github.com/Nijida-Studio/Daruma-Project/issues/178
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #19
#   https://github.com/Nijida-Studio/Daruma-Project/issues/19

Name:           drm-automake
Version:        1.19
Release:        4
Summary:        GNU Makefile generator
License:        GPL-2.0-or-later AND GFDL-1.3-or-later
URL:            https://www.gnu.org/software/automake/
Source0:        https://ftp.gnu.org/gnu/automake/automake-%{version}.tar.xz
# Source0 SHA256: e3e2c2e3abf37898138db5b6c1d1dc35c9160c5978be7947d2c741705251d445
BuildArch:      noarch

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-autoconf
Requires:       drm-m4
Requires:       drm-perl
BuildRequires:  daruma-base-system
BuildRequires:  drm-autoconf
BuildRequires:  drm-bison
BuildRequires:  drm-m4
BuildRequires:  drm-perl
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}

Provides:       automake = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%description
GNU Automake generates portable Makefile.in files from Makefile.am
templates and includes aclocal for managing Autoconf macros.
Daruma uses its own Perl, Autoconf, M4 and Make.

%prep
echo 'e3e2c2e3abf37898138db5b6c1d1dc35c9160c5978be7947d2c741705251d445  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n automake-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
unset ACLOCAL_PATH PERL5LIB PERL5OPT
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PERL="%{_bindir}/perl"
export M4="%{_bindir}/m4"
export AUTOCONF=autoconf AUTOHEADER=autoheader AUTOM4TE=autom4te

# #178: select commands by name through the controlled Daruma PATH.
# Verify resolution without changing upstream test expectations.
for tool in perl autoconf autoheader autom4te m4 bison yacc; do
    test "$(command -v "$tool")" = "%{_bindir}/$tool"
    "%{_bindir}/rpm" -qf "%{_bindir}/$tool"
done
test "$(uname -m)" = arm64

./configure \
    --prefix="%{_prefix}" \
    --bindir="%{_bindir}" \
    --datadir="%{_datadir}" \
    --mandir="%{_mandir}" \
    --infodir="%{_datadir}/info" \
    --sysconfdir="%{_sysconfdir}" \
    --docdir="%{_defaultdocdir}/packages/%{name}"

%{__make}

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export PERL="%{_bindir}/perl"
export M4="%{_bindir}/m4"
export AUTOCONF=autoconf AUTOHEADER=autoheader AUTOM4TE=autom4te
%{__make} install DESTDIR="%{buildroot}"

rm -f "%{buildroot}%{_datadir}/info/dir"
mkdir -p "%{buildroot}%{_defaultdocdir}/packages/%{name}"
/usr/bin/install -m 0644 AUTHORS NEWS README COPYING \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"

# List installed documentation without making assumptions about optional
# upstream example files. Keep the license explicitly marked.
find "%{buildroot}%{_defaultdocdir}/packages/%{name}" -type f ! -name COPYING \
    | LC_ALL=C sort | while IFS= read -r f; do
    echo '%%doc' "${f#%{buildroot}}"
done > automake-docs.list

%check
# ODTS #104: link the mixed Objective-C++ test with the same GCC runtime.
export OBJC="%{__cc}" OBJCXX="%{__cxx}"
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
unset ACLOCAL_PATH PERL5LIB PERL5OPT
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PERL="%{_bindir}/perl"
export M4="%{_bindir}/m4"
export AUTOCONF=autoconf AUTOHEADER=autoheader AUTOM4TE=autom4te
for tool in perl autoconf autoheader autom4te m4 bison yacc; do
    test "$(command -v "$tool")" = "%{_bindir}/$tool"
done
%{__make} -j4 check

test -x "%{buildroot}%{_bindir}/automake"
test -x "%{buildroot}%{_bindir}/aclocal"
/usr/bin/head -n 1 "%{buildroot}%{_bindir}/automake" | /usr/bin/grep -F '%{_bindir}/perl'

%files -f automake-docs.list
%defattr(-,root,wheel,-)
%{_bindir}/aclocal
%{_bindir}/aclocal-%{version}
%{_bindir}/automake
%{_bindir}/automake-%{version}
%{_datadir}/aclocal/README
%{_datadir}/aclocal-%{version}/
%{_datadir}/automake-%{version}/
%{_datadir}/info/automake*.info*
%{_mandir}/man1/*
%dir %{_defaultdocdir}/packages/%{name}
%license %{_defaultdocdir}/packages/%{name}/COPYING
