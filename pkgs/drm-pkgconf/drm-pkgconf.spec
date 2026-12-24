# SPEC file for drm-pkgconf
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
# ODTS Task: #140
#   https://github.com/Nijida-Studio/Daruma-Project/issues/140
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #15
#   https://github.com/Nijida-Studio/Daruma-Project/issues/15

Name:           drm-pkgconf
Version:        3.0.11
Release:        4
Summary:        Package compiler and linker configuration tool
License:        ISC
URL:            https://github.com/pkgconf/pkgconf
Source99:       daruma-dsym.sh
Source0:        https://distfiles.ariadne.space/pkgconf/pkgconf-%{version}.tar.xz
# Source0 SHA256: d0cd841bc8e55b9da888106c00dc256d05b7d1d8e5a46f4be4eb4c5125bd2dc4

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-xz
BuildRequires:  %{__make}

Provides:       pkgconf = %{version}-%{release}
Provides:       pkg-config = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
pkgconf provides compiler and linker flags for libraries using pkg-config
metadata. It is built for Apple Silicon macOS and searches the Daruma
/usr/local hierarchy by default.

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
%setup -q -n pkgconf-%{version}

%build
# Use the macOS SDK and Daruma tools, not Homebrew's build flags or libraries.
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
    --with-pkg-config-dir="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig" \
    --with-system-includedir="/usr/include" \
    --with-system-libdir="/usr/lib" \
    --disable-static

%{__make} -j4

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
%{__make} install DESTDIR="%{buildroot}"

ln -s pkgconf "%{buildroot}%{__pkg_config}"
ln -s pkgconf.1 "%{buildroot}%{_mandir}/man1/pkg-config.1"
rm -f "%{buildroot}%{_libdir}/libpkgconf.la"

/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# The libtool wrapper runs the freshly built executable and library.
test "$(./pkgconf --version)" = "%{version}"

# Fail if one of our Mach-O executables or libraries links to Homebrew.
for binary in "%{buildroot}%{_bindir}/pkgconf" \
              "%{buildroot}%{_bindir}/bomtool" \
              "%{buildroot}%{_bindir}/pccritic" \
              "%{buildroot}%{_bindir}/spdxtool" \
              "%{buildroot}%{_libdir}/libpkgconf.dylib"; do
    linked_libraries="$(/usr/bin/otool -L "$binary")"
    printf '%%s\n' "$linked_libraries"
    if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -q '/opt/homebrew/'; then
        echo "Unexpected Homebrew dependency: $binary" >&2
        exit 1
    fi
done

%files
%defattr(-,root,wheel,-)
%{_bindir}/pkgconf
%{__pkg_config}
%{_bindir}/bomtool
%{_bindir}/pccritic
%{_bindir}/spdxtool
%{_libdir}/libpkgconf.[0-9]*.dylib
%{_mandir}/man1/pkgconf.1*
%{_mandir}/man1/pkg-config.1*
%{_mandir}/man1/bomtool.1*
%{_mandir}/man1/pccritic.1*
%{_mandir}/man1/spdxtool.1*
%{_mandir}/man5/pc.5*
%{_mandir}/man5/pkgconf-personality.5*
%{_mandir}/man7/pkg.m4.7*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%doc %{_defaultdocdir}/packages/%{name}/CONTRIBUTING.md
%doc %{_defaultdocdir}/packages/%{name}/DCO
%doc %{_defaultdocdir}/packages/%{name}/README.md
%license %{_defaultdocdir}/packages/%{name}/COPYING

%files devel
%defattr(-,root,wheel,-)
%{_libdir}/libpkgconf.dylib
%{_libdir}/pkgconfig/libpkgconf.pc
%{_includedir}/pkgconf/
%{_datadir}/aclocal/pkg.m4

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
