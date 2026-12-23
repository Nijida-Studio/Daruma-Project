# SPEC file for drm-texinfo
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

Name:           drm-texinfo
Version:        7.3
Release:        4
Summary:        GNU documentation system and Info utilities
License:        GPL-3.0-or-later AND GFDL-1.3-no-invariants-or-later
URL:            https://www.gnu.org/software/texinfo/
Source0:        https://ftp.gnu.org/gnu/texinfo/texinfo-%{version}.tar.xz
# Source0 SHA256: 51f74eb0f51cfa9873b85264dfdd5d46e8957ec95b88f0fb762f63d9e164c72e

Requires:       daruma-skeleton
Requires:       daruma-base-system
BuildRequires:  daruma-base-system
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}
Provides:       texinfo = %{version}-%{release}
Provides:       %{_bindir}/makeinfo

BuildRequires:  drm-gcc >= 16.2.0

%description
GNU Texinfo converts documentation into Info, HTML and other formats.
It provides makeinfo (texi2any), the standalone Info reader, install-info,
and related tools required by GNU software builds.

Stage 3 temporarily uses the macOS Perl interpreter and SDK curses
library. Native language support is deferred until Daruma gettext is
available; Perl XS acceleration is left enabled where supported.

%prep
%setup -q -n texinfo-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export PERL=/usr/bin/perl
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -arch arm64 -std=gnu17"
export CXXFLAGS="-O2 -arch arm64 -std=gnu++17"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-L%{_libdir} -arch arm64"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"

test "$(/usr/bin/uname -m)" = arm64

./configure \
    --prefix="%{_prefix}" \
    --bindir="%{_bindir}" \
    --libdir="%{_libdir}" \
    --datadir="%{_datadir}" \
    --mandir="%{_mandir}" \
    --infodir="%{_datadir}/info" \
    --docdir="%{_defaultdocdir}/packages/%{name}" \
    --disable-nls \
    --disable-install-warnings

%{__make}

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PERL=/usr/bin/perl
%{__make} install DESTDIR="%{buildroot}"

# Info's shared index must not be owned or overwritten by this package.
rm -f "%{buildroot}%{_datadir}/info/dir"

/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING \
    "%{buildroot}%{_defaultlicensedir}/%{name}/"

# Register the required texi2any data tree first so the RPM manifest
# is nonempty even when the optional Perl XS tree and catalogs are absent.
# List only the files supplied by this build, not shared locale directories.
test -d "%{buildroot}%{_datadir}/texi2any"
echo "%{_datadir}/texi2any/" > texinfo-extra.files
if [ -d "%{buildroot}%{_libdir}/texi2any" ]; then
    echo "%{_libdir}/texi2any/" >> texinfo-extra.files
fi
if [ -d "%{buildroot}%{_datadir}/locale" ]; then
    find "%{buildroot}%{_datadir}/locale" -type f -name 'texinfo*.mo' \
        | sed 's|^%{buildroot}||' >> texinfo-extra.files
fi

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PERL=/usr/bin/perl
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} check

# texindex is a shell wrapper for the AWK implementation.
# Only compiled native tools require the Mach-O architecture check.
for program in info install-info; do
    binary="%{buildroot}%{_bindir}/$program"
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    linked_libraries="$(/usr/bin/otool -L "$binary" | /usr/bin/sed '1d')"
    printf '%%s\n' "$linked_libraries"
    if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/'; then
        echo "Unexpected external bootstrap or build directory dependency" >&2
        exit 1
    fi
done
test -x "%{buildroot}%{_bindir}/makeinfo"
test -x "%{buildroot}%{_bindir}/texindex"

%files -f texinfo-extra.files
%defattr(-,root,wheel,-)
%{_bindir}/info
%{_bindir}/install-info
%{_bindir}/makeinfo
%{_bindir}/pdftexi2dvi
%{_bindir}/pod2texi
%{_bindir}/texi2any
%{_bindir}/texi2dvi
%{_bindir}/texi2pdf
%{_bindir}/texindex
%{_datadir}/texinfo/
%{_datadir}/info/info*.info*
%{_datadir}/info/texinfo.info*
%{_mandir}/man1/info.1*
%{_mandir}/man1/install-info.1*
%{_mandir}/man1/makeinfo.1*
%{_mandir}/man1/pdftexi2dvi.1*
%{_mandir}/man1/pod2texi.1*
%{_mandir}/man1/texi2any.1*
%{_mandir}/man1/texi2dvi.1*
%{_mandir}/man1/texi2pdf.1*
%{_mandir}/man1/texindex.1*
%{_mandir}/man5/info.5*
%{_mandir}/man5/texinfo.5*
%doc %{_defaultdocdir}/packages/%{name}/
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
