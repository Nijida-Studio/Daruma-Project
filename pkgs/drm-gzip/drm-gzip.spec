# SPEC file for drm-gzip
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
# ODTS Task: #138
#   https://github.com/Nijida-Studio/Daruma-Project/issues/138
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #18
#   https://github.com/Nijida-Studio/Daruma-Project/issues/18

Name:           drm-gzip
Version:        1.15
Release:        3
Summary:        GNU gzip compression utilities
License:        GPL-3.0-or-later AND GFDL-1.3-or-later
URL:            https://www.gnu.org/software/gzip/
Source99:       daruma-dsym.sh
Source0:        https://ftp.gnu.org/gnu/gzip/gzip-%{version}.tar.xz
# Source0 SHA256: 9aa0cc780dec156b8282844833b342ab7cb08c25d2cd9a1869cdd0df31deff48

Requires:       daruma-skeleton
Requires:       daruma-base-system
BuildRequires:  daruma-base-system
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}

Provides:       gzip = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
GNU gzip provides compression, decompression and companion shell tools
for working with compressed files on Apple Silicon macOS.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
%setup -q -n gzip-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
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
    --sysconfdir="%{_sysconfdir}"

%{__make} -j4

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} install DESTDIR="%{buildroot}"

# Keep the shared Info index outside the ownership of a single package.
rm -f "%{buildroot}%{_datadir}/info/dir"
mkdir -p "%{buildroot}%{_defaultdocdir}/packages/%{name}"
/usr/bin/install -m 0644 AUTHORS NEWS README COPYING \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"

/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} -j4 check

binary="%{buildroot}%{_bindir}/gzip"
"$binary" --version | /usr/bin/grep -F "gzip %{version}"
printf 'Daruma gzip round-trip\n' > daruma-smoke.txt
"$binary" -c daruma-smoke.txt > daruma-smoke.txt.gz
"$binary" -t daruma-smoke.txt.gz
"$binary" -dc daruma-smoke.txt.gz > daruma-smoke.out
/usr/bin/cmp daruma-smoke.txt daruma-smoke.out

linked_libraries="$(/usr/bin/otool -L "$binary")"
printf '%%s\n' "$linked_libraries"
if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -E '^[[:space:]]+(/opt/|/usr/local/|/Users/|@rpath/|@loader_path/)'; then
    echo "Unexpected non-system library dependency" >&2
    exit 1
fi

%files
%defattr(-,root,wheel,-)
%{_bindir}/gzip
%{_bindir}/gunzip
%{_bindir}/uncompress
%{_bindir}/gzexe
%{_bindir}/zcat
%{_bindir}/zcmp
%{_bindir}/zdiff
%{_bindir}/zegrep
%{_bindir}/zfgrep
%{_bindir}/zforce
%{_bindir}/zgrep
%{_bindir}/zless
%{_bindir}/zmore
%{_bindir}/znew
%{_mandir}/man1/*
%{_datadir}/info/gzip.info*
%dir %{_defaultdocdir}/packages/%{name}
%license %{_defaultdocdir}/packages/%{name}/COPYING
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/README

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
