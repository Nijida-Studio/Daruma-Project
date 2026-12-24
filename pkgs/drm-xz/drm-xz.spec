# SPEC file for drm-xz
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
# ODTS Task: #135
#   https://github.com/Nijida-Studio/Daruma-Project/issues/135
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #15
#   https://github.com/Nijida-Studio/Daruma-Project/issues/15

Name:           drm-xz
Version:        5.8.5
Release:        4
Summary:        XZ compression tools and liblzma
License:        0BSD AND GPL-2.0-or-later
URL:            https://tukaani.org/xz/
# Use the gzip release archive to bootstrap xz without an existing xz tool.
Source99:       daruma-dsym.sh
Source0:        https://github.com/tukaani-project/xz/releases/download/v%{version}/xz-%{version}.tar.gz
# Source0 SHA256: 7393bd41ebac79c9817547f27b599a55db5574978f5902453f5a9e6665fec789

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}

Provides:       xz = %{version}-%{release}
Provides:       liblzma = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
XZ compression tools, manual pages and the shared liblzma library for macOS.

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
%setup -q -n xz-%{version}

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
    --sysconfdir="%{_sysconfdir}" \
    --docdir="%{_defaultdocdir}/packages/%{name}" \
    --disable-static \
    --disable-nls \
    --enable-lzma-links \
    --enable-path-for-scripts="%{_bindir}:/usr/bin:/bin"

%{__make} -j4

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/liblzma.la"

/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} -j4 check

# Verify the installed files do not link to Homebrew and use our liblzma.
for binary in "%{buildroot}%{_bindir}/xz" \
              "%{buildroot}%{_bindir}/xzdec" \
              "%{buildroot}%{_bindir}/lzmadec" \
              "%{buildroot}%{_bindir}/lzmainfo" \
              "%{buildroot}%{_libdir}/liblzma.dylib"; do
    linked_libraries="$(/usr/bin/otool -L "$binary")"
    printf '%%s\n' "$linked_libraries"
    if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -q '/opt/homebrew/'; then
        echo "Unexpected Homebrew dependency: $binary" >&2
        exit 1
    fi
done
/usr/bin/otool -L "%{buildroot}%{_bindir}/xz" | /usr/bin/grep -F '%{_libdir}/liblzma.'

%files
%defattr(-,root,wheel,-)
%{_bindir}/xz
%{_bindir}/unxz
%{_bindir}/xzcat
%{_bindir}/xzdec
%{_bindir}/lzma
%{_bindir}/unlzma
%{_bindir}/lzcat
%{_bindir}/lzmadec
%{_bindir}/lzmainfo
%{_bindir}/xzdiff
%{_bindir}/xzcmp
%{_bindir}/xzgrep
%{_bindir}/xzegrep
%{_bindir}/xzfgrep
%{_bindir}/xzless
%{_bindir}/xzmore
%{_bindir}/lzdiff
%{_bindir}/lzcmp
%{_bindir}/lzgrep
%{_bindir}/lzegrep
%{_bindir}/lzfgrep
%{_bindir}/lzless
%{_bindir}/lzmore
%{_libdir}/liblzma.[0-9]*.dylib
%{_mandir}/man1/xz*.1*
%{_mandir}/man1/lz*.1*
%{_mandir}/man1/unxz.1*
%{_mandir}/man1/unlzma.1*
%dir %{_defaultdocdir}/packages/%{name}
%license %{_defaultdocdir}/packages/%{name}/COPYING
%license %{_defaultdocdir}/packages/%{name}/COPYING.0BSD
%license %{_defaultdocdir}/packages/%{name}/COPYING.GPLv2
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/THANKS
%doc %{_defaultdocdir}/packages/%{name}/*.txt
%doc %{_defaultdocdir}/packages/%{name}/examples/

%files devel
%defattr(-,root,wheel,-)
%{_libdir}/liblzma.dylib
%{_libdir}/pkgconfig/liblzma.pc
%{_includedir}/lzma.h
%{_includedir}/lzma/

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
