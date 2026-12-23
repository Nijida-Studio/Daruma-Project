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
# ODTS Task: #19
#   https://github.com/Nijida-Studio/Daruma-Project/issues/19

Name:           drm-autoconf
Version:        2.73
Release:        2
Summary:        GNU configure script generator
License:        GPL-3.0-or-later AND (GPL-3.0-or-later WITH Autoconf-exception-3.0) AND GFDL-1.3-or-later
URL:            https://www.gnu.org/software/autoconf/
Source0:        https://ftp.gnu.org/gnu/autoconf/autoconf-%{version}.tar.xz
# Source0 SHA256: 9fd672b1c8425fac2fa67fa0477b990987268b90ff36d5f016dae57be0d6b52e
BuildArch:      noarch

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-m4
Requires:       /usr/bin/perl
BuildRequires:  daruma-base-system
BuildRequires:  drm-m4
BuildRequires:  /usr/bin/perl
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}

Provides:       autoconf = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%description
GNU Autoconf generates portable configure scripts from macro templates.
Daruma supplies its own GNU M4; the bootstrap temporarily uses the
native macOS Perl interpreter.

%prep
%setup -q -n autoconf-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export M4="%{_bindir}/m4"
export PERL=/usr/bin/perl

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
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export M4="%{_bindir}/m4"
export PERL=/usr/bin/perl
%{__make} install DESTDIR="%{buildroot}"

rm -f "%{buildroot}%{_datadir}/info/dir"
mkdir -p "%{buildroot}%{_defaultdocdir}/packages/%{name}"
/usr/bin/install -m 0644 AUTHORS NEWS README COPYING* \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export M4="%{_bindir}/m4"
export PERL=/usr/bin/perl
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #104: keep libtoolize discovery portable to BSD sed, ensure distinct
# timestamps and preserve mixed C/Fortran output order on redirected stdout.
export GFORTRAN_UNBUFFERED_ALL=y
%{__make} tests/testsuite
/usr/bin/awk '
  /^: > a-stamp-file$/ { print "sleep 1" }
  /^  sed -e .*ln -s.*m4/ && /cp/ {
    print "  awk \047NF >= 2 && $NF == \"m4\" && $(NF-1) ~ /[.]m4$/ { print $(NF-1) }\047 |"
    count++
    next
  }
  { print }
  END { if (count != 2) exit 1 }
' tests/testsuite > tests/testsuite.daruma
cat tests/testsuite.daruma > tests/testsuite
%{__make} check TESTSUITEFLAGS=-j4

# Ensure the generated package uses the Daruma M4 and native Perl.
test -x "%{buildroot}%{_bindir}/autoconf"
test -x "%{buildroot}%{_bindir}/autom4te"
/usr/bin/head -n 1 "%{buildroot}%{_bindir}/autom4te" | /usr/bin/grep -F '/usr/bin/perl'
/usr/bin/grep -R -F '%{_bindir}/m4' \
    "%{buildroot}%{_bindir}" "%{buildroot}%{_datadir}/autoconf" >/dev/null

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
%{_mandir}/man1/*
%dir %{_defaultdocdir}/packages/%{name}
%license %{_defaultdocdir}/packages/%{name}/COPYING*
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/README
