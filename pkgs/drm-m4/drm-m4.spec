# SPEC file for drm-m4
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
# ODTS Task: #145
#   https://github.com/Nijida-Studio/Daruma-Project/issues/145
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #19
#   https://github.com/Nijida-Studio/Daruma-Project/issues/19

Name:           drm-m4
Version:        1.4.21
Release:        3
Summary:        GNU M4 macro processor
License:        GPL-3.0-or-later AND GFDL-1.3-or-later
URL:            https://www.gnu.org/software/m4/
Source99:       daruma-dsym.sh
Source0:        https://ftp.gnu.org/gnu/m4/m4-%{version}.tar.xz
# Source0 SHA256: f25c6ab51548a73a75558742fb031e0625d6485fe5f9155949d6486a2408ab66

Requires:       daruma-skeleton
Requires:       drm-libiconv
BuildRequires:  daruma-base-system
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}
BuildRequires:  drm-libiconv-devel

Provides:       m4 = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
GNU M4 is a general-purpose macro processor used by GNU Autoconf and
other source build systems. This package provides native GNU M4 for
Apple Silicon macOS.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
%setup -q -n m4-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir}"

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
    --with-libiconv-prefix="%{_prefix}" \
    --without-libsigsegv \
    --disable-nls

%{__make} -j8

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} install DESTDIR="%{buildroot}"

rm -f "%{buildroot}%{_datadir}/info/dir"
mkdir -p "%{buildroot}%{_defaultdocdir}/packages/%{name}"
/usr/bin/install -m 0644 AUTHORS NEWS README COPYING \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"

/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} -j8 check

binary="%{buildroot}%{_bindir}/m4"
"$binary" --version | /usr/bin/grep -F "%{version}"
test "$(printf 'eval(6*7)\n' | "$binary")" = 42

linked_libraries="$(/usr/bin/otool -L "$binary")"
printf '%%s\n' "$linked_libraries"
if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -E '^[[:space:]]+(/opt/|/Users/|@rpath/|@loader_path/)'; then
    echo "Unexpected external library dependency" >&2
    exit 1
fi

%files
%defattr(-,root,wheel,-)
%{_bindir}/m4
%{_mandir}/man1/m4.1*
%{_datadir}/info/m4.info*
%dir %{_defaultdocdir}/packages/%{name}
%license %{_defaultdocdir}/packages/%{name}/COPYING
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/README

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
