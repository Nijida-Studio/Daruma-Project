# SPEC file for drm-libtool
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

Name:           drm-libtool
Version:        2.6.2
Release:        3
Summary:        GNU portable library build tools and dynamic loading library
License:        GPL-2.0-or-later AND LGPL-2.1-or-later AND GFDL-1.3-no-invariants-or-later
URL:            https://www.gnu.org/software/libtool/
Source0:        https://ftp.gnu.org/gnu/libtool/libtool-%{version}.tar.xz
# Source0 SHA256: 2ef1067c16c97db930fd740cc9bc3d3ba9a583804ae5ac42cc3e8719e49e191e
Patch0:         drm-libtool-2.6.2-darwin-tests.patch
# Patch0 SHA256: 6d2b5a6c9ebcc49b4e1fc20d98e204bd3ccfaa981474f62fafdafdf1870a7898

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-m4
Requires:       drm-autoconf
Requires:       drm-automake
BuildRequires:  daruma-base-system
BuildRequires:  drm-m4
BuildRequires:  drm-autoconf
BuildRequires:  drm-automake
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}

Provides:       libtool = %{version}-%{release}
Provides:       libltdl = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%description
GNU Libtool provides a portable interface for building shared and static
libraries and includes the libltdl dynamic loading library.
Only the conflicting GNU libtool command is named glibtool, leaving the
native Apple Mach-O libtool available under its original name.
Libtoolize keeps its standard name for Autoconf and Automake integration.

%prep
%setup -q -n libtool-%{version}
%patch -P 0 -p1

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH LTDL_LIBRARY_PATH
unset ACLOCAL_PATH PERL5LIB PERL5OPT
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -arch arm64"
export CXXFLAGS="-O2 -arch arm64"
export LDFLAGS="-arch arm64"
export M4="%{_bindir}/m4"

test "$(uname -m)" = arm64

# Keep all GNU tool names except the one that collides with Apple libtool.
./configure \
    --prefix="%{_prefix}" \
    --bindir="%{_bindir}" \
    --libdir="%{_libdir}" \
    --includedir="%{_includedir}" \
    --datadir="%{_datadir}" \
    --mandir="%{_mandir}" \
    --infodir="%{_datadir}/info" \
    --sysconfdir="%{_sysconfdir}" \
    --docdir="%{_defaultdocdir}/packages/%{name}" \
    --program-transform-name='s/^libtool$/glibtool/' \
    --enable-ltdl-install \
    --enable-shared \
    --enable-static

%{__make}

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export M4="%{_bindir}/m4"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH LTDL_LIBRARY_PATH
%{__make} install DESTDIR="%{buildroot}"

# Avoid owning the shared Info index or retaining libtool's .la metadata.
rm -f "%{buildroot}%{_datadir}/info/dir" \
      "%{buildroot}%{_libdir}/libltdl.la"

/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 AUTHORS NEWS README \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING \
    "%{buildroot}%{_defaultlicensedir}/%{name}/"
/usr/bin/install -m 0644 "%{buildroot}%{_datadir}/libtool/COPYING.LIB" \
    "%{buildroot}%{_defaultlicensedir}/%{name}/"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export M4="%{_bindir}/m4"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH LTDL_LIBRARY_PATH
unset ACLOCAL_PATH PERL5LIB PERL5OPT
# Regenerate the complete suite through Libtool's own Makefile rule,
# which passes all TESTSUITE_AT inputs to Autotest.
rm -f tests/testsuite
%{__make} tests/testsuite AUTOM4TE="%{_bindir}/autom4te"
/usr/bin/grep -q -F 'versioning.at' tests/testsuite
/usr/bin/grep -q -F 'exceptions.at' tests/testsuite
%{__make} check TESTSUITEFLAGS=-j4

# The native macOS tool must remain untouched and unshadowed.
test ! -e "%{buildroot}%{_bindir}/libtool"
"%{buildroot}%{_bindir}/glibtool" --version | /usr/bin/grep -F "%{version}"
"%{buildroot}%{_bindir}/libtoolize" --version | /usr/bin/grep -F "%{version}"
"%{buildroot}%{_bindir}/libtool-next-version" --version | /usr/bin/grep -F "%{version}"

binary="%{buildroot}%{_libdir}/libltdl.dylib"
test "$(/usr/bin/lipo -archs "$binary")" = arm64
/usr/bin/otool -D "$binary" | /usr/bin/grep -F '%{_libdir}/libltdl.'
linked_libraries="$(/usr/bin/otool -L "$binary" | /usr/bin/sed '1d')"
printf '%%s\n' "$linked_libraries"
if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/'; then
    echo "Unexpected bootstrap or build directory dependency" >&2
    exit 1
fi

%files
%defattr(-,root,wheel,-)
%{_bindir}/glibtool
%{_bindir}/libtoolize
%{_bindir}/libtool-next-version
%{_libdir}/libltdl*.dylib
%{_libdir}/libltdl.a
%{_includedir}/ltdl.h
%{_includedir}/libltdl/
%{_datadir}/aclocal/libtool.m4
%{_datadir}/aclocal/ltargz.m4
%{_datadir}/aclocal/ltdl.m4
%{_datadir}/aclocal/ltoptions.m4
%{_datadir}/aclocal/ltsugar.m4
%{_datadir}/aclocal/ltversion.m4
%{_datadir}/aclocal/lt~obsolete.m4
%{_datadir}/libtool/
%{_datadir}/info/libtool.info*
%{_mandir}/man1/*
%doc %{_defaultdocdir}/packages/%{name}/
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
%license %{_defaultlicensedir}/%{name}/COPYING.LIB
