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
# ODTS Task: #187
#   https://github.com/Nijida-Studio/Daruma-Project/issues/187
# ODTS Task: #190
#   https://github.com/Nijida-Studio/Daruma-Project/issues/190
# ODTS Task: #180
#   https://github.com/Nijida-Studio/Daruma-Project/issues/180
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #19
#   https://github.com/Nijida-Studio/Daruma-Project/issues/19

Name:           drm-texinfo
Version:        7.3
Release:        5
Summary:        GNU documentation system and Info utilities
License:        GPL-3.0-or-later AND GFDL-1.3-no-invariants-or-later
URL:            https://www.gnu.org/software/texinfo/
Source0:        https://ftp.gnu.org/gnu/texinfo/texinfo-%{version}.tar.xz
# Source0 SHA256: 51f74eb0f51cfa9873b85264dfdd5d46e8957ec95b88f0fb762f63d9e164c72e
Source99:       daruma-dsym-gnu.sh
# Source99 SHA256: 179e2cb0c89d83236011ae517abed524b1a43062fb3adabc01ab56fc2b95db4e
# Prefer Daruma wide ncurses before the Apple SDK fallback; production configure only.
Patch0:         drm-texinfo-7.3-prefer-ncursesw.patch
# Patch0 SHA256: 0388dc8d7a7df93094d1c107ed9cfe66166a2e018ea4c2582bc93da2d2ce4f4a
# Pass a full unsigned long to both variadic Unicode escape formats on arm64.
Patch1:         drm-texinfo-7.3-unicode-format.patch
# Patch1 SHA256: f807acc7a1397f13ea9c9bf199269a685bf0c7567a1319421dc61fb22ebec067
# Match the documented U+FFFF boundary for pure Perl HTML identifiers.
Patch2:         drm-texinfo-7.3-perl-identifier-boundary.patch
# Patch2 SHA256: ad936b9a9370e4088d484bade564b7a4074ecb0eef6c465cbad8c0bbb075171b

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-perl
Requires:       drm-gettext
Requires:       drm-libiconv
Requires:       drm-ncurses
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-perl
BuildRequires:  drm-perl-devel
BuildRequires:  drm-gettext
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-ncurses-devel
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}
Provides:       texinfo = %{version}-%{release}
Provides:       %{_bindir}/makeinfo

BuildRequires:  drm-gcc >= 16.2.0

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
GNU Texinfo converts documentation into Info, HTML and other formats.
It provides makeinfo (texi2any), the standalone Info reader, install-info,
and related tools required by GNU software builds.

Native Daruma Perl, wide ncurses and Gettext provide the terminal and
native-language capabilities. Perl XS acceleration is detected and tested.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and sources for native Texinfo programs and XS modules.

%prep
printf '%%s  %%s\n' 51f74eb0f51cfa9873b85264dfdd5d46e8957ec95b88f0fb762f63d9e164c72e "%{SOURCE0}" | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 179e2cb0c89d83236011ae517abed524b1a43062fb3adabc01ab56fc2b95db4e "%{SOURCE99}" | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 0388dc8d7a7df93094d1c107ed9cfe66166a2e018ea4c2582bc93da2d2ce4f4a "%{PATCH0}" | /usr/bin/shasum -a 256 -c -
echo "f807acc7a1397f13ea9c9bf199269a685bf0c7567a1319421dc61fb22ebec067  %{PATCH1}" | %{_bindir}/sha256sum --check -
echo "ad936b9a9370e4088d484bade564b7a4074ecb0eef6c465cbad8c0bbb075171b  %{PATCH2}" | %{_bindir}/sha256sum --check -
%setup -q -n texinfo-%{version}
# The production patch updates both configure.ac and its generated configure
# identically. Preserve the release archive's original generation ordering
# so make does not unnecessarily invoke the older Automake 1.18 maintainer tools.
touch -r configure.ac .daruma-configure-ac.mtime
touch -r configure .daruma-configure.mtime
%patch -P 0 -p1
touch -r .daruma-configure-ac.mtime configure.ac
touch -r .daruma-configure.mtime configure
rm -f .daruma-configure-ac.mtime .daruma-configure.mtime
%patch -P 1 -p1
%patch -P 2 -p1

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export PERL="%{_bindir}/perl"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64 -std=gnu17"
export CXXFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64 -std=gnu++17"
export CPPFLAGS="-I%{_includedir}/ncursesw -I%{_includedir}"
export LDFLAGS="-L%{_libdir} -arch arm64"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
# XS flags inherit Daruma compiler and debug source mapping, not host Perl.
export PERL_EXT_CFLAGS="$CFLAGS"
export PERL_EXT_CPPFLAGS="$CPPFLAGS"
export PERL_EXT_LDFLAGS="$LDFLAGS"
test "$(command -v perl)" = "%{_bindir}/perl"
"$PERL" -V:version -V:archname -V:cc
"%{_bindir}/rpm" -qf "%{_bindir}/perl" "%{_bindir}/msgfmt" "%{_libdir}/libncursesw.dylib"

test "$(/usr/bin/uname -m)" = arm64

./configure \
    --prefix="%{_prefix}" \
    --bindir="%{_bindir}" \
    --libdir="%{_libdir}" \
    --datadir="%{_datadir}" \
    --mandir="%{_mandir}" \
    --infodir="%{_datadir}/info" \
    --docdir="%{_defaultdocdir}/packages/%{name}" \
    --with-libintl-prefix="%{_prefix}" \
    --with-libiconv-prefix="%{_prefix}" \
    --enable-nls

%{__make} -j4

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PERL="%{_bindir}/perl"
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

/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PERL="%{_bindir}/perl"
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
/usr/bin/head -n 1 "%{buildroot}%{_bindir}/texi2any" | /usr/bin/grep -F "%{_bindir}/perl"
/usr/bin/otool -L "%{buildroot}%{_bindir}/info" | /usr/bin/grep -F "%{_libdir}/libncursesw"
/usr/bin/otool -L "%{buildroot}%{_bindir}/install-info" | /usr/bin/grep -F "%{_libdir}/libintl"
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

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
