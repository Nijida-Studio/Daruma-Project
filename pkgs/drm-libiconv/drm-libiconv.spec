# SPEC file for drm-libiconv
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
# ODTS Task: #15
#   https://github.com/Nijida-Studio/Daruma-Project/issues/15

Name:           drm-libiconv
Version:        1.19.1
Release:        3
Summary:        GNU character encoding conversion library and tools
License:        GPL-3.0-or-later AND LGPL-2.0-or-later
URL:            https://www.gnu.org/software/libiconv/
Source0:        https://ftp.gnu.org/gnu/libiconv/libiconv-%{version}.tar.gz
# Source0 SHA256: 9a06844846d664d7122161700c10a64480d7c7bcead3091925a785b38c91edab

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}

Provides:       libiconv = %{version}-%{release}
Provides:       libcharset = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%description
GNU libiconv provides character encoding conversion. This package supplies
Daruma's own iconv command and shared libiconv and libcharset libraries,
headers, manual pages and pkg-config metadata for Apple Silicon macOS.
The macOS system implementation is not replaced.

%prep
%setup -q -n libiconv-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -arch arm64"
export LDFLAGS="-arch arm64"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"

# Build the release tarball, without regenerating the GNU build system.
./configure \
    --prefix="%{_prefix}" \
    --bindir="%{_bindir}" \
    --libdir="%{_libdir}" \
    --includedir="%{_includedir}" \
    --datadir="%{_datadir}" \
    --mandir="%{_mandir}" \
    --docdir="%{_defaultdocdir}/packages/%{name}" \
    --sysconfdir="%{_sysconfdir}" \
    --enable-shared \
    --enable-static \
    --enable-extra-encodings \
    --disable-nls \
    --without-libiconv-prefix \
    --without-libintl-prefix

%{__make}

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"

# Do not install static archives, libtool metadata or an unnecessary shared
# charset.alias file on Darwin.
rm -f "%{buildroot}%{_libdir}/libiconv.a" \
      "%{buildroot}%{_libdir}/libcharset.a" \
      "%{buildroot}%{_libdir}/libiconv.la" \
      "%{buildroot}%{_libdir}/libcharset.la" \
      "%{buildroot}%{_libdir}/charset.alias"

/usr/bin/install -d "%{buildroot}%{_libdir}/pkgconfig" \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"

cat > "%{buildroot}%{_libdir}/pkgconfig/libiconv.pc" <<'PC'
prefix=%{_prefix}
libdir=%{_libdir}
includedir=%{_includedir}

Name: libiconv
Description: GNU character encoding conversion library
Version: %{version}
Libs: -L${libdir} -liconv
Cflags: -I${includedir}
PC

/usr/bin/install -m 0644 README NEWS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING COPYING.LIB "%{buildroot}%{_defaultlicensedir}/%{name}/"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} check

# Test the staged GNU iconv command with our own libraries.
export DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}"
printf '\344' > daruma-iconv.in
printf '\303\244' > daruma-iconv.expected
"%{buildroot}%{_bindir}/iconv" -f ISO-8859-1 -t UTF-8 daruma-iconv.in > daruma-iconv.out
/usr/bin/cmp daruma-iconv.expected daruma-iconv.out
unset DYLD_LIBRARY_PATH

/usr/bin/otool -L "%{buildroot}%{_bindir}/iconv" | /usr/bin/grep -F '%{_libdir}/libiconv.'
for binary in "%{buildroot}%{_bindir}/iconv" \
              "%{buildroot}%{_libdir}/libiconv.dylib" \
              "%{buildroot}%{_libdir}/libcharset.dylib"; do
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    linked_libraries="$(/usr/bin/otool -L "$binary" | /usr/bin/sed '1d')"
    printf '%%s\n' "$linked_libraries"
    if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/'; then
        echo "Unexpected bootstrap or build directory dependency: $binary" >&2
        exit 1
    fi
done

%files
%defattr(-,root,wheel,-)
%{_bindir}/iconv
%{_libdir}/libiconv*.dylib
%{_libdir}/libcharset*.dylib
%{_libdir}/pkgconfig/libiconv.pc
%{_includedir}/iconv.h
%{_includedir}/libcharset.h
%{_includedir}/localcharset.h
%{_mandir}/man1/iconv.1*
%{_mandir}/man3/iconv*.3*
%doc %{_defaultdocdir}/packages/%{name}/
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
%license %{_defaultlicensedir}/%{name}/COPYING.LIB
