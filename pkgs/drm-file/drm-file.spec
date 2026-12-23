# SPEC file for drm-file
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

Name:           drm-file
Version:        5.48
Release:        3
Summary:        File type identification utility and libmagic library
License:        BSD-2-Clause-Darwin AND BSD-2-Clause AND LicenseRef-Public-Domain
URL:            https://www.darwinsys.com/file/
Source0:        https://astron.com/pub/file/file-%{version}.tar.gz
# Source0 SHA256: ed14656883b23a364b4057c05595d93252da9bc473d30106519519d0da141283

Requires:       daruma-skeleton
Requires:       drm-zlib
Requires:       drm-bzip2
Requires:       drm-xz
Requires:       drm-zstd
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-zlib
BuildRequires:  drm-bzip2
BuildRequires:  drm-xz
BuildRequires:  drm-zstd
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}

Provides:       file = %{version}-%{release}
Provides:       libmagic = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%description
The file utility and libmagic library identify file types using a compiled
magic database. This package provides Daruma's file command, shared library,
header, magic database and pkg-config metadata on Apple Silicon macOS.
Compressed-file detection uses Daruma's zlib, bzip2, xz and zstd libraries.

%prep
%setup -q -n file-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH MAGIC
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -arch arm64"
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
    --sysconfdir="%{_sysconfdir}" \
    --enable-shared --disable-static \
    --enable-fsect-man5 \
    --enable-zlib \
    --enable-bzlib \
    --enable-xzlib \
    --enable-zstdlib \
    --disable-lzlib \
    --disable-lrziplib \
    --disable-libseccomp \
    --disable-landlock

%{__make} -j"$(/usr/sbin/sysctl -n hw.logicalcpu)"

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libmagic.la"

/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README.md "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH MAGIC
%{__make} check

# Test the staged utility against the compiled magic database.
export DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}"
printf 'Daruma file type identification test\n' > daruma-file-test.txt
file_type="$("%{buildroot}%{_bindir}/file" -b --mime-type -m "%{buildroot}%{_datadir}/misc/magic.mgc" daruma-file-test.txt)"
test "$file_type" = text/plain
unset DYLD_LIBRARY_PATH

/usr/bin/otool -L "%{buildroot}%{_bindir}/file" | /usr/bin/grep -F '%{_libdir}/libmagic.'
library="%{buildroot}%{_libdir}/libmagic.dylib"
linked_libraries="$(/usr/bin/otool -L "$library" | /usr/bin/sed '1d')"
for dependency in libz libbz2 liblzma libzstd; do
    printf '%%s\n' "$linked_libraries" | /usr/bin/grep -F "%{_libdir}/$dependency."
done
for binary in "$library" "%{buildroot}%{_bindir}/file"; do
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
%{_bindir}/file
%{_libdir}/libmagic*.dylib
%{_libdir}/pkgconfig/libmagic.pc
%{_includedir}/magic.h
%{_datadir}/misc/magic.mgc
%{_mandir}/man1/file.1*
%{_mandir}/man3/libmagic.3*
%{_mandir}/man5/magic.5*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
