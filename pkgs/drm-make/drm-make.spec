# SPEC file for drm-make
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
# ODTS Task: #139
#   https://github.com/Nijida-Studio/Daruma-Project/issues/139
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #18
#   https://github.com/Nijida-Studio/Daruma-Project/issues/18

Name:           drm-make
Version:        4.4.1
Release:        4
Summary:        GNU Make build automation tool
License:        GPL-3.0-or-later AND GFDL-1.3-or-later
URL:            https://www.gnu.org/software/make/
Source99:       daruma-dsym.sh
Source0:        https://ftp.gnu.org/gnu/make/make-%{version}.tar.gz
# Source0 SHA256: dd16fb1d67bfab79a72f5e8390735c49e3e8e70b4945a15ab1f81ddb78658fb3
Patch0:         drm-make-4.4.1-darwin-archive-tests.patch

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}
BuildRequires:  /usr/bin/perl

Provides:       make = %{version}-%{release}
Provides:       gmake = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
GNU Make builds targets according to the dependencies in a makefile.
The loadable module header is provided by drm-make-devel.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}

%description devel
Development interfaces for software using %{name}.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
%setup -q -n make-%{version}
%patch -P 0 -p1

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
# ODTS #104: Make 4.4.1 declares getenv() without a prototype in fnmatch.c.
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64 -std=gnu17"
export LDFLAGS="-arch arm64"

test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"

./configure \
    --prefix="%{_prefix}" \
    --bindir="%{_bindir}" \
    --libdir="%{_libdir}" \
    --includedir="%{_includedir}" \
    --datadir="%{_datadir}" \
    --mandir="%{_mandir}" \
    --infodir="%{_datadir}/info" \
    --sysconfdir="%{_sysconfdir}" \
    --without-guile \
    --disable-nls

%{__make}

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
./make install DESTDIR="%{buildroot}"

# Keep the common GNU executable name available as well.
ln -s make "%{buildroot}%{_bindir}/gmake"

# A shared Info index must not be owned by this single package.
rm -f "%{buildroot}%{_datadir}/info/dir"

mkdir -p "%{buildroot}%{_defaultdocdir}/packages/%{name}"
/usr/bin/install -m 0644 AUTHORS NEWS README COPYING \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"

/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
./make check

binary="%{buildroot}%{_bindir}/make"
"$binary" --version | /usr/bin/grep -F "GNU Make %{version}"
printf 'all:\n\t@echo daruma-make\n' > daruma-smoke.mk
test "$("$binary" --no-print-directory -f daruma-smoke.mk)" = daruma-make

# GNU Make needs only the approved native macOS libraries in this build.
linked_libraries="$(/usr/bin/otool -L "$binary")"
printf '%%s\n' "$linked_libraries"
if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -E '^[[:space:]]+(/opt/|/usr/local/|/Users/|@rpath/|@loader_path/)'; then
    echo "Unexpected non-system library dependency" >&2
    exit 1
fi

%files
%defattr(-,root,wheel,-)
%{_bindir}/make
%{_bindir}/gmake
%{_mandir}/man1/make.1*
%{_datadir}/info/make.info*
%dir %{_defaultdocdir}/packages/%{name}
%license %{_defaultdocdir}/packages/%{name}/COPYING
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/README

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/gnumake.h

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
