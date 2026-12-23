# SPEC file for drm-sqlite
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

%global sqlite_sourcever 3550000

Name:           drm-sqlite
Version:        3.55.0
Release:        3
Summary:        SQLite embedded SQL database engine and command-line shell
License:        blessing
URL:            https://sqlite.org/
Source0:        https://www.sqlite.org/2026/sqlite-autoconf-%{sqlite_sourcever}.tar.gz
# Source0 SHA256: 1d9c4569215c99f8e8e1c4a8aa405a89105de45bb1ce010a6bfba9dfa74049e8
# Source0 SHA3-256: 21ba795069fe2197759d1622c281c299e1953c6640c327bc5604e2b0a8367a27

Requires:       daruma-skeleton
Requires:       drm-zlib
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-zlib
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}

Provides:       sqlite = %{version}-%{release}
Provides:       sqlite3 = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%description
SQLite is a self-contained, transactional SQL database engine. This package
provides the shared library, command-line shell, development headers,
manual and pkg-config metadata for Apple Silicon macOS. The library
supports thread-safe operation and is suitable for the RPM database backend.

%prep
%setup -q -n sqlite-autoconf-%{sqlite_sourcever}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export PKG_CONFIG="%{__pkg_config}"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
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
    --mandir="%{_mandir}" \
    --datadir="%{_datadir}" \
    --enable-shared --disable-static --disable-static-shell \
    --enable-threadsafe --disable-readline --disable-editline \
    --enable-fts5 --enable-rtree --enable-column-metadata

%{__make} -j"$(/usr/sbin/sysctl -n hw.logicalcpu)" \
    LDFLAGS="-arch arm64 -L. -L%{_libdir}"

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}" LDFLAGS="-arch arm64 -L. -L%{_libdir}"

/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README.txt "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
cat > "%{buildroot}%{_defaultlicensedir}/%{name}/PUBLIC-DOMAIN" <<'NOTICE'
SQLite is dedicated to the public domain by its authors.
Upstream copyright and licensing information:
https://sqlite.org/copyright.html
NOTICE

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH

# The amalgamation distribution does not include the canonical Tcl test suite.
# Exercise the staged dynamic library using a disposable database.
export DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}"
sqlite="%{buildroot}%{_bindir}/sqlite3"
test "$("$sqlite" -batch :memory: 'SELECT sqlite_version();')" = "%{version}"
"$sqlite" -batch :memory: 'PRAGMA compile_options;' | /usr/bin/grep -Fx THREADSAFE=1

rm -f daruma-sqlite-test.db daruma-sqlite-test.db-wal daruma-sqlite-test.db-shm
test "$("$sqlite" -batch daruma-sqlite-test.db 'PRAGMA journal_mode=WAL;')" = wal
"$sqlite" -batch -bail daruma-sqlite-test.db \
    "BEGIN; CREATE TABLE Packages(id INTEGER PRIMARY KEY, name TEXT); INSERT INTO Packages(name) VALUES ('drm-sqlite'); COMMIT;"
test "$("$sqlite" -batch -bail daruma-sqlite-test.db 'SELECT name FROM Packages WHERE id=1;')" = drm-sqlite
test "$("$sqlite" -batch -bail daruma-sqlite-test.db 'PRAGMA integrity_check;')" = ok
rm -f daruma-sqlite-test.db daruma-sqlite-test.db-wal daruma-sqlite-test.db-shm
unset DYLD_LIBRARY_PATH

/usr/bin/otool -L "$sqlite" | /usr/bin/grep -F '%{_libdir}/libsqlite3.'
/usr/bin/otool -L "$sqlite" | /usr/bin/grep -F '%{_libdir}/libz.'
for binary in "$sqlite" "%{buildroot}%{_libdir}/libsqlite3.dylib"; do
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    linked_libraries="$(/usr/bin/otool -L "$binary" | /usr/bin/sed '1d')"
    printf '%%s\n' "$linked_libraries"
    if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/|/usr/lib/libz\.'; then
        echo "Unexpected dependency: $binary" >&2
        exit 1
    fi
done

%files
%defattr(-,root,wheel,-)
%{_bindir}/sqlite3
%{_libdir}/libsqlite3*.dylib
%{_libdir}/pkgconfig/sqlite3.pc
%{_includedir}/sqlite3.h
%{_includedir}/sqlite3ext.h
%{_mandir}/man1/sqlite3.1*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.txt
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/PUBLIC-DOMAIN
