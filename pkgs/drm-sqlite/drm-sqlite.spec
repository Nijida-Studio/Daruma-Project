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
# ODTS Task: #267
#   https://github.com/Nijida-Studio/Daruma-Project/issues/267
# ODTS Task: #15
#   https://github.com/Nijida-Studio/Daruma-Project/issues/15

%global sqlite_sourcever 3550000

Name:           drm-sqlite
Version:        3.55.0
Release:        4
Summary:        SQLite embedded SQL database engine and command-line shell
License:        blessing
URL:            https://sqlite.org/
Source0:        https://www.sqlite.org/2026/sqlite-autoconf-%{sqlite_sourcever}.tar.gz
# Source0 SHA256: 1d9c4569215c99f8e8e1c4a8aa405a89105de45bb1ce010a6bfba9dfa74049e8
# Source0 SHA3-256: 21ba795069fe2197759d1622c281c299e1953c6640c327bc5604e2b0a8367a27
# Canonical source/test suite (official SHA3-256: 1f452f4ec87773effe57e6cb21a437383b90837d4ad68873de3cecca3c193f0f).
Source1:        https://www.sqlite.org/2026/sqlite-src-%{sqlite_sourcever}.zip
Source99:       daruma-dsym.sh
# Test-only: Tcl_WideInt is long on Darwin LP64, sqlite3_int64 long long.
# Use correct pointer type for Tcl conversion, preserving signed 64-bit values.
# Also delimit Tcl regexp options so leading-minus patterns remain unchanged.
Patch0:         sqlite-%{version}-tcl-wide-int-tests.patch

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
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-tcl-devel
BuildRequires:  drm-patch
BuildRequires:  drm-libarchive

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
SQLite is a self-contained, transactional SQL database engine. This package
provides the shared library, command-line shell, development headers,
manual and pkg-config metadata for Apple Silicon macOS. The library
supports thread-safe operation and is suitable for the RPM database backend.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of SQLite.

%prep
printf '%%s  %%s\n' 1d9c4569215c99f8e8e1c4a8aa405a89105de45bb1ce010a6bfba9dfa74049e8 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 253298b330bb5c78035db3334610b7aad3f03f92f6079a667ab22d58e3c91a8f '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 4a835eba337a2c295395bcbf1a27b652a251af66f3553a6c3ecbc6707d96ccc6 '%{PATCH0}' | /usr/bin/shasum -a 256 -c -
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
export CC_FOR_BUILD="$CC"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -save-temps=obj -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CPPFLAGS="-I%{_includedir} -DSQLITE_ENABLE_FTS3_PARENTHESIS"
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
    --enable-fts5 --enable-rtree --enable-column-metadata \
    --fts3 --geopoly --session --dbstat --rbu

%{__make} -j1 \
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
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH

# Exercise the staged dynamic library using a disposable database.
# Preserve the existing runtime default configuration.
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
for feature in ENABLE_COLUMN_METADATA ENABLE_DBSTAT_VTAB ENABLE_FTS3 ENABLE_FTS3_PARENTHESIS ENABLE_FTS5 ENABLE_GEOPOLY ENABLE_MATH_FUNCTIONS ENABLE_PERCENTILE ENABLE_PREUPDATE_HOOK ENABLE_RBU ENABLE_RTREE ENABLE_SESSION; do
    "$sqlite" -batch :memory: 'PRAGMA compile_options;' | /usr/bin/grep -Fx "$feature"
done
# Keep the existing memory-status default (Node's override is not an API requirement).
if "$sqlite" -batch :memory: 'PRAGMA compile_options;' | /usr/bin/grep -Fx DEFAULT_MEMSTATUS=0; then exit 1; fi
"$sqlite" -batch -bail :memory: <<'SQL'
CREATE VIRTUAL TABLE f USING fts3(body);
INSERT INTO f VALUES('alpha beta');
SELECT CASE WHEN count(*)=1 THEN 1 ELSE abs(-9223372036854775808) END FROM f WHERE f MATCH 'alpha AND (beta OR gamma)';
CREATE VIRTUAL TABLE g USING geopoly();
INSERT INTO g(_shape) VALUES ('[[0,0],[1,0],[1,1],[0,1],[0,0]]');
SELECT CASE WHEN geopoly_area(_shape)=1 THEN 1 ELSE abs(-9223372036854775808) END FROM g;
CREATE TABLE t(id INTEGER PRIMARY KEY, value TEXT);
INSERT INTO t VALUES(1,'old');
SELECT CASE WHEN count(*)>0 THEN 1 ELSE abs(-9223372036854775808) END FROM dbstat WHERE name='t';
SQL
# Canonical test source also supplies the RBU declarations for a real C API smoke fixture.
%{_bindir}/bsdtar -xf '%{SOURCE1}'
%{_bindir}/patch -d sqlite-src-%{sqlite_sourcever} -p1 < '%{PATCH0}'
cat > daruma-sqlite-features.c <<'C'
#include <assert.h>
#include <stdlib.h>
#include <string.h>
#include <sqlite3.h>
#include "sqlite3rbu.h"
static int updates;
static void preupdate(void *p, sqlite3 *db, int op, const char *d, const char *t, sqlite3_int64 a, sqlite3_int64 b) {
  (void)p;(void)db;(void)op;(void)d;(void)t;(void)a;(void)b; updates++;
}
static void exec(sqlite3 *db, const char *sql) { assert(sqlite3_exec(db, sql, 0, 0, 0)==SQLITE_OK); }
static int conflict(void *p, int op, sqlite3_changeset_iter *i) { (void)p;(void)op;(void)i;return SQLITE_CHANGESET_ABORT; }
int main(void) {
  sqlite3 *a=0,*b=0,*r=0; sqlite3_session *session=0; sqlite3_stmt *st=0;
  sqlite3rbu *rbu=0; void *change=0; int size=0,rc=0;
  assert(sqlite3_open(":memory:",&a)==SQLITE_OK); assert(sqlite3_open(":memory:",&b)==SQLITE_OK);
  exec(a,"CREATE TABLE t(id INTEGER PRIMARY KEY,value TEXT)"); exec(b,"CREATE TABLE t(id INTEGER PRIMARY KEY,value TEXT)");
  sqlite3_preupdate_hook(a,preupdate,0); exec(a,"INSERT INTO t VALUES(1,'hook')"); assert(updates==1); sqlite3_preupdate_hook(a,0,0);
  assert(sqlite3session_create(a,"main",&session)==SQLITE_OK); assert(sqlite3session_attach(session,"t")==SQLITE_OK);
  exec(a,"INSERT INTO t VALUES(2,'session')"); assert(sqlite3session_changeset(session,&size,&change)==SQLITE_OK && size>0);
  assert(sqlite3changeset_apply(b,size,change,0,conflict,0)==SQLITE_OK);
  assert(sqlite3_prepare_v2(b,"SELECT value FROM t WHERE id=2",-1,&st,0)==SQLITE_OK && sqlite3_step(st)==SQLITE_ROW);
  assert(strcmp((const char*)sqlite3_column_text(st,0),"session")==0); sqlite3_finalize(st);
  sqlite3_free(change);sqlite3session_delete(session);sqlite3_close(a);sqlite3_close(b);
  assert(sqlite3_open("daruma-rbu-target.db",&a)==SQLITE_OK); exec(a,"CREATE TABLE t(id INTEGER PRIMARY KEY,value TEXT)"); sqlite3_close(a);
  assert(sqlite3_open("daruma-rbu-update.db",&r)==SQLITE_OK); exec(r,"CREATE TABLE data_t(id INTEGER PRIMARY KEY,value TEXT,rbu_control); INSERT INTO data_t VALUES(1,'rbu',0)");sqlite3_close(r);
  rbu=sqlite3rbu_open("daruma-rbu-target.db","daruma-rbu-update.db",0);assert(rbu);
  while((rc=sqlite3rbu_step(rbu))==SQLITE_OK) {} assert(rc==SQLITE_DONE);assert(sqlite3rbu_close(rbu,0)==SQLITE_DONE);
  assert(sqlite3_open("daruma-rbu-target.db",&a)==SQLITE_OK); assert(sqlite3_prepare_v2(a,"SELECT value FROM t WHERE id=1",-1,&st,0)==SQLITE_OK && sqlite3_step(st)==SQLITE_ROW);
  assert(strcmp((const char*)sqlite3_column_text(st,0),"rbu")==0); sqlite3_finalize(st);sqlite3_close(a);return 0;
}
C
$CC -arch arm64 -DSQLITE_ENABLE_SESSION -DSQLITE_ENABLE_PREUPDATE_HOOK -I"%{buildroot}%{_includedir}" -I"sqlite-src-%{sqlite_sourcever}/ext/rbu" daruma-sqlite-features.c -L"%{buildroot}%{_libdir}" -lsqlite3 -o daruma-sqlite-features
/usr/bin/otool -L daruma-sqlite-features | /usr/bin/grep -F '%{_libdir}/libsqlite3.'
./daruma-sqlite-features
rm -f daruma-rbu-target.db daruma-rbu-update.db daruma-rbu-target.db-* daruma-rbu-update.db-*
unset DYLD_LIBRARY_PATH

/usr/bin/otool -L "$sqlite" | /usr/bin/grep -F '%{_libdir}/libsqlite3.'
/usr/bin/otool -L "$sqlite" | /usr/bin/grep -F '%{_libdir}/libz.'
for binary in "$sqlite" "%{buildroot}%{_libdir}/libsqlite3.dylib"; do
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    linked_libraries="$(/usr/bin/otool -L "$binary" | /usr/bin/sed '1d')"
    printf '%%s\n' "$linked_libraries"
    if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/|/usr/lib/libz\.'; then
        echo "Unexpected dependency: $binary" >&2
        exit 1
    fi
done

# The autoconf tarball lacks Tcl tests. Build the upstream canonical test fixture
# with the same feature flags in a disposable local workspace, using native Tcl.
mkdir canonical-test-build
cd canonical-test-build
export CFLAGS="-O2 -arch arm64"
export CPPFLAGS="-I%{_includedir} -DSQLITE_ENABLE_FTS3_PARENTHESIS"
export LDFLAGS="-arch arm64 -L%{_libdir}"
export PKG_CONFIG="%{__pkg_config}" PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export PATH="/opt/daruma.opt/tcl/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export NJOB=1 MAKEFLAGS=-j1 CC_FOR_BUILD="$CC"
../sqlite-src-%{sqlite_sourcever}/configure --prefix="%{_prefix}" --with-tcl=/opt/daruma.opt/tcl/lib --with-tclsh=/opt/daruma.opt/tcl/bin/tclsh8.6 \
    --enable-shared --disable-static --disable-static-cli-shell --enable-threadsafe --disable-readline --disable-editline \
    --enable-fts5 --enable-rtree --enable-column-metadata --fts3 --geopoly --session --dbstat --rbu
%{__make} -j1 testfixture sqlite3
# Standard upstream veryquick suite, plus dedicated original FTS3/session/RBU suites.
# Test expected colored prompt output, independent of host session preferences.
unset NO_COLOR
suite_rc=0
for suite in veryquick fts3 session rbu; do
    if ./testfixture ../sqlite-src-%{sqlite_sourcever}/test/testrunner.tcl --jobs 1 "$suite"; then
        echo "SQLite upstream suite $suite passed"
    else
        echo "SQLite upstream suite $suite failed"
        suite_rc=1
    fi
done
test "$suite_rc" = 0
cd ..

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

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
