# SPEC file for drm-libsolv
# Daruma - a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #355, Zybbre prerequisite #81
Name:           drm-libsolv
Version:        0.7.42
Release:        1
Summary:        Native package dependency solver and RPM repository reader
License:        BSD-3-Clause
URL:            https://github.com/openSUSE/libsolv
Source0:        https://github.com/openSUSE/libsolv/archive/refs/tags/%{version}.tar.gz#/libsolv-%{version}.tar.gz
Source99:       daruma-dsym.sh
Requires:       daruma-skeleton
Requires:       drm-rpm >= 4.20.1
Requires:       drm-libxml2
Requires:       drm-openssl
Requires:       drm-zlib
Requires:       drm-xz
Requires:       drm-bzip2
Requires:       drm-zstd
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-cmake >= 3.5
BuildRequires:  drm-rpm >= 4.20.1
BuildRequires:  drm-libxml2-devel
BuildRequires:  drm-openssl-devel
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-xz-devel
BuildRequires:  drm-bzip2-devel
BuildRequires:  drm-zstd-devel
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       libsolv = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native satisfiability-based package dependency solver and repository reader
for Daruma RPM and RPM-MD repositories, built with native librpm, libxml2,
OpenSSL and zlib, xz, bzip2 and zstd compression providers. Includes support
for SUSE repository data and comps metadata.

%package devel
Summary:        Development libraries, headers and metadata for Libsolv
Requires:       %{name} = %{version}-%{release}
Requires:       drm-rpm >= 4.20.1
Requires:       drm-libxml2-devel
Requires:       drm-openssl-devel
Requires:       drm-zlib-devel
Requires:       drm-xz-devel
Requires:       drm-bzip2-devel
Requires:       drm-zstd-devel
%description devel
Native development headers, linker aliases, static archives, pkg-config and
CMake metadata for solv and solvext.

%package tools
Summary:        Upstream Libsolv command-line utilities
Requires:       %{name} = %{version}-%{release}
%description tools
Native repository conversion, package metadata and dependency-solving tools.

%package debug
Summary:        Matching native debugging symbols and sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Mach-O dSYM bundles and matching sources for the native libraries and tools.

%prep
# Official tag archive checked against archive of signed commit
# 3256b93366b5b80d20dd200eb3eb013477aea48d (GitHub verified).
printf '%%s  %%s\n' 01d30c5c60c2f07f6f9427d325ab34d6414e5c6a812b1008cb469fb05e4c310d '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libsolv-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
# The native target is Daruma RPM, not Fedora or SUSE system paths.
# Other package ecosystems and language bindings are separate optional scope.
cmake -S . -B build -G 'Unix Makefiles' \
    -DCMAKE_C_COMPILER="$CC" -DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_OSX_SYSROOT="$SDKROOT" \
    -DCMAKE_INSTALL_PREFIX="%{_prefix}" -DCMAKE_INSTALL_LIBDIR=lib -DCMAKE_INSTALL_MANDIR=share/man \
    -DCMAKE_INSTALL_NAME_DIR="%{_libdir}" -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DCMAKE_C_FLAGS="-std=gnu17 -gdwarf-4 -I%{_includedir} -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source" \
    -DCMAKE_EXE_LINKER_FLAGS="-L%{_libdir}" -DCMAKE_SHARED_LINKER_FLAGS="-L%{_libdir}" \
    -DCMAKE_PREFIX_PATH="%{_prefix}" -DCMAKE_IGNORE_PREFIX_PATH=/opt/homebrew \
    -DRPM_INCLUDE_DIR="%{_includedir}" -DRPMDB_LIBRARY="%{_libdir}/librpm.dylib" -DRPMIO_LIBRARY="%{_libdir}/librpmio.dylib" \
    -DLIBXML2_INCLUDE_DIR="%{_includedir}/libxml2" -DLIBXML2_LIBRARY="%{_libdir}/libxml2.dylib" \
    -DZLIB_INCLUDE_DIR="%{_includedir}" -DZLIB_LIBRARY="%{_libdir}/libz.dylib" \
    -DLZMA_INCLUDE_DIR="%{_includedir}" -DLZMA_LIBRARY="%{_libdir}/liblzma.dylib" \
    -DBZIP2_INCLUDE_DIR="%{_includedir}" -DBZIP2_LIBRARY_RELEASE="%{_libdir}/libbz2.dylib" \
    -DZSTD_LIBRARY="%{_libdir}/libzstd.dylib" -DZSTD_INCLUDE_DIRS="%{_includedir}" \
    -DOPENSSL_ROOT_DIR="%{_prefix}" -DOPENSSL_CRYPTO_LIBRARY="%{_libdir}/libcrypto.dylib" \
    -DOPENSSL_SSL_LIBRARY="%{_libdir}/libssl.dylib" -DOPENSSL_INCLUDE_DIR="%{_includedir}" \
    -DENABLE_STATIC=ON -DENABLE_RPMDB=ON -DENABLE_RPMDB_LIBRPM=ON -DENABLE_RPMDB_BYRPMHEADER=ON \
    -DENABLE_RPMPKG_LIBRPM=ON -DENABLE_RPMMD=ON -DENABLE_SUSEREPO=ON -DENABLE_COMPS=ON \
    -DENABLE_PUBKEY=ON -DENABLE_ZLIB_COMPRESSION=ON -DENABLE_LZMA_COMPRESSION=ON \
    -DENABLE_BZIP2_COMPRESSION=ON -DENABLE_ZSTD_COMPRESSION=ON -DWITH_LIBXML2=ON \
    -DWITH_OPENSSL=ON -DENABLE_COMPLEX_DEPS=ON
cmake --build build --parallel 2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
DESTDIR="%{buildroot}" cmake --install build
# Static archive consumers need libsolvext's ordinary private dependencies;
# upstream libsolv.pc already supplies the libcrypto dependency for libsolv.
cat >> "%{buildroot}%{_libdir}/pkgconfig/libsolvext.pc" <<'PC'
Requires.private: rpm libxml-2.0 libcrypto zlib liblzma libzstd
Libs.private: -lbz2
PC
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS CREDITS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 LICENSE.BSD "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig:%{_libdir}/pkgconfig"
ctest --test-dir build --output-on-failure --parallel 2
cat build/Testing/Temporary/LastTest.log
for x in "%{buildroot}%{_libdir}"/libsolv*.dylib "%{buildroot}%{_libdir}"/libsolv*.a "%{buildroot}%{_bindir}"/*; do
  test "$(/usr/bin/lipo -archs "$x")" = arm64
  case "$x" in *.a) continue ;; esac
  /usr/bin/otool -L "$x"
  if /usr/bin/otool -L "$x" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/|/usr/lib/lib(xml2|z\.|bz2|lzma|crypto|rpm)'; then exit 1; fi
done
for dep in librpm librpmio libxml2 libz liblzma libbz2 libzstd libcrypto; do
  /usr/bin/otool -L "%{buildroot}%{_libdir}/libsolvext.1.dylib" | grep -F "%{_libdir}/$dep."
done
test "$(pkgconf --modversion libsolvext)" = '%{version}'
cat > primary.xml <<'XML'
<?xml version="1.0" encoding="UTF-8"?>
<metadata xmlns="http://linux.duke.edu/metadata/common" xmlns:rpm="http://linux.duke.edu/metadata/rpm" packages="2">
 <package type="rpm"><name>fixture-base</name><arch>aarch64</arch><version epoch="0" ver="1.0" rel="1"/><checksum type="sha256" pkgid="YES">aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa</checksum><summary>Base</summary><description>Base fixture</description><format><rpm:provides><rpm:entry name="fixture-base" flags="EQ" epoch="0" ver="1.0" rel="1"/></rpm:provides></format></package>
 <package type="rpm"><name>fixture-app</name><arch>aarch64</arch><version epoch="0" ver="2.0" rel="1"/><checksum type="sha256" pkgid="YES">bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb</checksum><summary>App</summary><description>App fixture</description><format><rpm:provides><rpm:entry name="fixture-app" flags="EQ" epoch="0" ver="2.0" rel="1"/></rpm:provides><rpm:requires><rpm:entry name="fixture-base" flags="GE" epoch="0" ver="1.0" rel="1"/></rpm:requires></format></package>
</metadata>
XML
cat > daruma-solve-check.c <<'C'
#include <assert.h>
#include <stdio.h>
#include <solv/pool.h>
#include <solv/poolarch.h>
#include <solv/repo.h>
#include <solv/repo_rpmmd.h>
#include <solv/solver.h>
#include <solv/transaction.h>
#include <solv/solvversion.h>
int main(void) {
  Pool *pool = pool_create();
  pool_setdisttype(pool, DISTTYPE_RPM);
  pool_setarch(pool, "aarch64");
  Repo *repo = repo_create(pool, "fixture");
  FILE *fp = fopen("primary.xml", "r");
  assert(fp && repo_add_rpmmd(repo, fp, 0, 0) == 0);
  fclose(fp);
  assert(repo->nsolvables == 2);
  pool_createwhatprovides(pool);
  Queue job;
  queue_init(&job);
  queue_push2(&job, SOLVER_INSTALL | SOLVER_SOLVABLE_NAME, pool_str2id(pool,"fixture-app",0));
  Solver *solver = solver_create(pool);
  assert(solver_solve(solver, &job) == 0);
  Transaction *trans = solver_create_transaction(solver);
  assert(trans->steps.count == 2);
  puts("Daruma RPM-MD ordinary two-package dependency solve passed");
  transaction_free(trans); solver_free(solver); queue_free(&job); pool_free(pool);
  return 0;
}
C
$CC -I"%{buildroot}%{_includedir}" daruma-solve-check.c -L"%{buildroot}%{_libdir}" -lsolvext -lsolv -o daruma-solve-check
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-solve-check
# rpm.pc inherits the installed Popt provider's Solaris-style -R flag.
# Retain the dependency metadata and log the raw output; adapt only this
# known flag in the supplementary native static consumer test. The provider
# metadata itself needs a separately tracked Daruma correction.
rawstaticflags="$(pkgconf --static --libs libsolvext)"
printf '%%s\n' "$rawstaticflags"
staticflags="$(printf '%%s\n' "$rawstaticflags" | /usr/bin/sed 's/-lsolvext//g; s/-lsolv//g; s|-R/usr/local/lib|-Wl,-rpath,/usr/local/lib|g')"
$CC -I"%{buildroot}%{_includedir}" daruma-solve-check.c "%{buildroot}%{_libdir}/libsolvext.a" "%{buildroot}%{_libdir}/libsolv.a" $staticflags -o daruma-solve-static-check
./daruma-solve-static-check
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" "%{buildroot}%{_bindir}/rpmmd2solv" < primary.xml > fixture.solv
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" "%{buildroot}%{_bindir}/dumpsolv" fixture.solv > fixture.txt
grep -F fixture-base fixture.txt
grep -F fixture-app fixture.txt

%files
%defattr(-,root,wheel,-)
%{_libdir}/libsolv.1.dylib
%{_libdir}/libsolvext.1.dylib
%{_defaultdocdir}/packages/%{name}/
%license %{_defaultlicensedir}/%{name}/LICENSE.BSD

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/solv/
%{_libdir}/libsolv.dylib
%{_libdir}/libsolvext.dylib
%{_libdir}/libsolv.a
%{_libdir}/libsolvext.a
%{_libdir}/pkgconfig/libsolv*.pc
%{_datadir}/cmake/Modules/FindLibSolv.cmake
%{_mandir}/man3/libsolv*.3*

%files tools
%defattr(-,root,wheel,-)
%{_bindir}/rpms2solv
%{_bindir}/repo2solv
%{_bindir}/rpmdb2solv
%{_bindir}/dumpsolv
%{_bindir}/susetags2solv
%{_bindir}/rpmmd2solv
%{_bindir}/mergesolv
%{_bindir}/updateinfoxml2solv
%{_bindir}/comps2solv
%{_bindir}/testsolv
%{_bindir}/installcheck
%{_bindir}/deltainfoxml2solv
%{_bindir}/repomdxml2solv
%{_mandir}/man1/*solv.1*
%{_mandir}/man1/installcheck.1*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}/
