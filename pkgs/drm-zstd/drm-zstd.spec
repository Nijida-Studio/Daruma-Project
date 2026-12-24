# SPEC file for drm-zstd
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
# ODTS Task: #136
#   https://github.com/Nijida-Studio/Daruma-Project/issues/136
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #15
#   https://github.com/Nijida-Studio/Daruma-Project/issues/15

Name:           drm-zstd
Version:        1.6.0
Release:        4
Summary:        Zstandard compression tools and library
License:        (BSD-3-Clause OR GPL-2.0-only) AND BSD-2-Clause AND MIT
URL:            https://meta.github.io/zstd/
Source99:       daruma-dsym.sh
Source0:        https://github.com/meta/zstd/releases/download/v%{version}/zstd-%{version}.tar.gz
# Source0 SHA256: 2ba599ae2a257976278e7e71e998433a387bfd18aa7b78678229fd5d84f5e9b8

Requires:       daruma-skeleton
Requires:       drm-zlib
Requires:       drm-xz
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  %{_includedir}/zlib.h
BuildRequires:  %{_includedir}/lzma.h
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}

Provides:       zstd = %{version}-%{release}
Provides:       libzstd = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Zstandard tools and shared library with gzip and XZ support in the CLI.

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
%setup -q -n zstd-%{version}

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

%{__make} -C lib libzstd-release \
    PREFIX="%{_prefix}" LIBDIR="%{_libdir}" ZSTD_LEGACY_SUPPORT=5

# Prefer the library in the build tree and the installed Daruma libraries
# over SDK copies and old installed versions of libzstd.
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L$PWD/lib -L%{_libdir}"
%{__make} -C programs zstd-dll \
    ZSTD_LEGACY_SUPPORT=5 HAVE_ZLIB=1 HAVE_LZMA=1 HAVE_LZ4=0

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
%{__make} -C lib install-shared install-includes install-pc \
    DESTDIR="%{buildroot}" PREFIX="%{_prefix}" LIBDIR="%{_libdir}" \
    INCLUDEDIR="%{_includedir}" INSTALL=/usr/bin/install ZSTD_LEGACY_SUPPORT=5
%{__make} -C programs install \
    DESTDIR="%{buildroot}" PREFIX="%{_prefix}" BINDIR="%{_bindir}" \
    MAN1DIR="%{_mandir}/man1" INSTALL=/usr/bin/install \
    ZSTD_LEGACY_SUPPORT=5 HAVE_ZLIB=1 HAVE_LZMA=1 HAVE_LZ4=0

/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README.md "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 LICENSE COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
# Retain the MIT notice for the bundled divsufsort implementation.
/usr/bin/awk '{ print } /\*\// { exit }' lib/dictBuilder/divsufsort.c \
    > "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE.divsufsort"

/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export DYLD_LIBRARY_PATH="$PWD/lib"
printf 'Daruma Zstandard compression test\n' > daruma-test.txt
for format in zstd gzip xz; do
    ./programs/zstd -q --format="$format" -c daruma-test.txt > "daruma-test.$format"
    ./programs/zstd -q -d -c "daruma-test.$format" > daruma-test.out
    /usr/bin/cmp daruma-test.txt daruma-test.out
done
unset DYLD_LIBRARY_PATH

binary="%{buildroot}%{_bindir}/zstd"
linked_libraries="$(/usr/bin/otool -L "$binary")"
for library in libzstd libz liblzma; do
    printf '%%s\n' "$linked_libraries" | /usr/bin/grep -F "%{_libdir}/$library."
done
for binary in "$binary" "%{buildroot}%{_libdir}/libzstd.dylib"; do
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    linked_libraries="$(/usr/bin/otool -L "$binary")"
    printf '%%s\n' "$linked_libraries"
    if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -q '/opt/homebrew/'; then
        echo "Unexpected Homebrew dependency: $binary" >&2
        exit 1
    fi
done

%files
%defattr(-,root,wheel,-)
%{_bindir}/zstd
%{_bindir}/zstdcat
%{_bindir}/unzstd
%{_bindir}/zstdmt
%{_bindir}/zstdless
%{_bindir}/zstdgrep
%{_libdir}/libzstd.[0-9]*.dylib
%{_mandir}/man1/zstd*.1*
%{_mandir}/man1/unzstd.1*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE
%license %{_defaultlicensedir}/%{name}/COPYING
%license %{_defaultlicensedir}/%{name}/LICENSE.divsufsort

%files devel
%defattr(-,root,wheel,-)
%{_libdir}/libzstd.dylib
%{_libdir}/pkgconfig/libzstd.pc
%{_includedir}/zstd.h
%{_includedir}/zstd_errors.h
%{_includedir}/zdict.h

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
