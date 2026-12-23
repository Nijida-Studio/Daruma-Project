# SPEC file for drm-bison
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

Name:           drm-bison
Version:        3.8.2
Release:        2
Summary:        GNU parser generator
License:        GPL-3.0-or-later AND GFDL-1.3-or-later AND GPL-3.0-or-later WITH Bison-exception-2.2
URL:            https://www.gnu.org/software/bison/
Source0:        https://ftp.gnu.org/gnu/bison/bison-%{version}.tar.xz
# Source0 SHA256: 9bba0214ccf7f1079c5d59210045227bcf619519840ebfa80cd3849cff5a5bf2

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-m4
Requires:       drm-libiconv
BuildRequires:  daruma-base-system
BuildRequires:  drm-m4
BuildRequires:  drm-libiconv
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}

Provides:       bison = %{version}-%{release}
Provides:       yacc

BuildRequires:  drm-gcc >= 16.2.0

%description
GNU Bison is a parser generator compatible with traditional Yacc.
Daruma provides the native Apple Silicon build, including the yacc
wrapper, parser skeletons, examples and liby.a. Native language support
is temporarily disabled until Daruma supplies GNU Gettext.

%prep
%setup -q -n bison-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export M4="%{_bindir}/m4"
# Bison 3.8.2 predates the compiler's C23 default.
export CFLAGS="-O2 -arch arm64 -std=gnu11"
export CXXFLAGS="-O2 -arch arm64"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir}"

test "$(uname -m)" = arm64

./configure \
    --prefix="%{_prefix}" \
    --bindir="%{_bindir}" \
    --libdir="%{_libdir}" \
    --datadir="%{_datadir}" \
    --mandir="%{_mandir}" \
    --infodir="%{_datadir}/info" \
    --sysconfdir="%{_sysconfdir}" \
    --docdir="%{_defaultdocdir}/packages/%{name}" \
    --with-libiconv-prefix="%{_prefix}" \
    --disable-nls

%{__make}

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export M4="%{_bindir}/m4"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} install DESTDIR="%{buildroot}"

rm -f "%{buildroot}%{_datadir}/info/dir"
mkdir -p "%{buildroot}%{_defaultdocdir}/packages/%{name}"
/usr/bin/install -m 0644 AUTHORS NEWS README COPYING \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"

# Preserve upstream examples and other installed documentation.
doc="%{buildroot}%{_defaultdocdir}/packages/%{name}"
find "$doc" -mindepth 1 ! -path "$doc/COPYING" \
    | LC_ALL=C sort | while IFS= read -r f; do
    if [ -d "$f" ]; then
        echo '%%dir' "${f#%{buildroot}}"
    else
        echo '%%doc' "${f#%{buildroot}}"
    fi
done > bison-docs.list

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export M4="%{_bindir}/m4"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} check TESTSUITEFLAGS=-j4

binary="%{buildroot}%{_bindir}/bison"
"$binary" --version | /usr/bin/grep -F "%{version}"
test -x "%{buildroot}%{_bindir}/yacc"
linked_libraries="$(/usr/bin/otool -L "$binary")"
printf '%%s\n' "$linked_libraries"
if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -E '^[[:space:]]+(/opt/|/Users/|@rpath/|@loader_path/)'; then
    echo "Unexpected external library dependency" >&2
    exit 1
fi

%files -f bison-docs.list
%defattr(-,root,wheel,-)
%{_bindir}/bison
%{_bindir}/yacc
%{_libdir}/liby.a
%{_datadir}/aclocal/bison-i18n.m4
%{_datadir}/bison/
%{_datadir}/info/bison.info*
%{_mandir}/man1/*
%dir %{_defaultdocdir}/packages/%{name}
%license %{_defaultdocdir}/packages/%{name}/COPYING
