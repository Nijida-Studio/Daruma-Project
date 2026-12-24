# SPEC file for drm-libarchive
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
# ODTS Task: #137
#   https://github.com/Nijida-Studio/Daruma-Project/issues/137
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #15
#   https://github.com/Nijida-Studio/Daruma-Project/issues/15

Name:           drm-libarchive
Version:        3.8.11
Release:        4
Summary:        Multi-format archive library and BSD archive tools
License:        BSD-2-Clause
URL:            https://www.libarchive.org/
Source99:       daruma-dsym.sh
Source0:        https://www.libarchive.org/downloads/libarchive-%{version}.tar.xz
# Source0 SHA256: a3dc0872b1b39da34dc18ef1b944f0f11ffd37425d70ae04be679279f1cf43d2

Requires:       daruma-skeleton
Requires:       drm-zlib
Requires:       drm-bzip2
Requires:       drm-xz
Requires:       drm-zstd
Requires:       drm-libiconv
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-pkgconf
BuildRequires:  %{_includedir}/zlib.h
BuildRequires:  %{_includedir}/bzlib.h
BuildRequires:  %{_includedir}/lzma.h
BuildRequires:  %{_includedir}/zstd.h
BuildRequires:  %{_includedir}/iconv.h
BuildRequires:  %{__make}
BuildRequires:  %{__tar}

Provides:       libarchive = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Multi-format archive library and bsdtar, bsdcpio, bsdcat and bsdunzip
with support for zlib, bzip2, XZ, Zstandard and GNU libiconv.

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
%setup -q -n libarchive-%{version}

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
export PKG_CONFIG="%{__pkg_config}"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"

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
    --enable-shared --disable-static \
    --enable-bsdtar=shared \
    --enable-bsdcpio=shared \
    --enable-bsdcat=shared \
    --enable-bsdunzip=shared \
    --with-zlib \
    --with-bz2lib \
    --with-lzma \
    --with-zstd \
    --with-iconv \
    --with-libiconv-prefix="%{_prefix}" \
    --without-lz4 \
    --without-lzo2 \
    --without-libb2 \
    --without-openssl \
    --without-nettle \
    --without-mbedtls \
    --without-md \
    --without-xml2 \
    --without-expat \
    --without-bsdxml \
    --without-xmllite \
    --without-cng

%{__make} -j"$(/usr/sbin/sysctl -n hw.logicalcpu)"

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libarchive.la"

/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README.md "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"

/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} -j"$(/usr/sbin/sysctl -n hw.logicalcpu)" check

# Exercise every selected compression format with the staged shared library.
export DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}"
printf 'Daruma libarchive compression test\n' > daruma-archive-test.txt
for format in gzip bzip2 xz zstd; do
    "%{buildroot}%{_bindir}/bsdtar" -c --"$format" -f "daruma-test.tar.$format" daruma-archive-test.txt
    "%{buildroot}%{_bindir}/bsdtar" -xOf "daruma-test.tar.$format" daruma-archive-test.txt > daruma-archive-test.out
    /usr/bin/cmp daruma-archive-test.txt daruma-archive-test.out
done
unset DYLD_LIBRARY_PATH

library="%{buildroot}%{_libdir}/libarchive.dylib"
linked_libraries="$(/usr/bin/otool -L "$library" | /usr/bin/sed '1d')"
for dependency in libz libbz2 liblzma libzstd libiconv; do
    printf '%%s\n' "$linked_libraries" | /usr/bin/grep -F "%{_libdir}/$dependency."
done

for binary in "$library" \
              "%{buildroot}%{_bindir}/bsdtar" \
              "%{buildroot}%{_bindir}/bsdcpio" \
              "%{buildroot}%{_bindir}/bsdcat" \
              "%{buildroot}%{_bindir}/bsdunzip"; do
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
%{_bindir}/bsdtar
%{_bindir}/bsdcpio
%{_bindir}/bsdcat
%{_bindir}/bsdunzip
%{_libdir}/libarchive.[0-9]*.dylib
%{_mandir}/man1/bsdtar.1*
%{_mandir}/man1/bsdcpio.1*
%{_mandir}/man1/bsdcat.1*
%{_mandir}/man1/bsdunzip.1*
%{_mandir}/man3/archive*.3*
%{_mandir}/man3/libarchive*.3*
%{_mandir}/man5/libarchive-formats.5*
%{_mandir}/man5/cpio.5*
%{_mandir}/man5/mtree.5*
%{_mandir}/man5/tar.5*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files devel
%defattr(-,root,wheel,-)
%{_libdir}/libarchive.dylib
%{_libdir}/pkgconfig/libarchive.pc
%{_includedir}/archive.h
%{_includedir}/archive_entry.h

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
