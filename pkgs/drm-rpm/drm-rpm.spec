# SPEC file for drm-rpm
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
# ODTS Task: #16
#   https://github.com/Nijida-Studio/Daruma-Project/issues/16

%global daruma_macrofile /etc/opt/daruma.org.d/macros.d/macros.daruma
%global rpm_configdir %{_libdir}/rpm

Name:           drm-rpm
Version:        4.20.1
Release:        3
Summary:        RPM package manager and package build tools for Daruma
License:        GPL-2.0-or-later
URL:            https://rpm.org/
Source0:        https://github.com/rpm-software-management/rpm/releases/download/rpm-%{version}-release/rpm-%{version}.tar.bz2
# Source0 SHA256: 52647e12638364533ab671cbc8e485c96f9f08889d93fe0ed104a6632661124f

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       daruma-rpm-config
Requires:       drm-pkgconf
Requires:       drm-xz
Requires:       drm-zlib
Requires:       drm-bzip2
Requires:       drm-zstd
Requires:       drm-libiconv
Requires:       drm-libarchive
Requires:       drm-file
Requires:       drm-popt
Requires:       drm-sqlite
Requires:       drm-lua
Requires:       drm-openssl

BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-rpm
BuildRequires:  drm-cmake
BuildRequires:  drm-pkgconf
BuildRequires:  drm-xz
BuildRequires:  drm-zlib
BuildRequires:  drm-bzip2
BuildRequires:  drm-zstd
BuildRequires:  drm-libiconv
BuildRequires:  drm-libarchive
BuildRequires:  drm-file
BuildRequires:  drm-popt
BuildRequires:  drm-sqlite
BuildRequires:  drm-lua
BuildRequires:  drm-openssl
BuildRequires:  %{__make}
BuildRequires:  %{__tar}

Provides:       rpm = %{version}-%{release}
Provides:       rpm-build = %{version}-%{release}
Provides:       rpmbuild = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%description
RPM manages software packages and builds binary and source packages from
SPEC files. This is Daruma's native RPM for Apple Silicon macOS.
It uses Daruma's own libraries, SQLite package database backend and
configuration file. The bootstrap build uses OpenSSL for package digests.

OpenPGP signature verification, signing and public-key import are not
supported in this Stage 2 build. It is not for public package distribution.
The Sequoia OpenPGP implementation must be added before release.

%prep
%setup -q -n rpm-%{version}

# Upstream e1d7046ba6662eac9e5e7638e484eb792afa36cc:
# a compiler flag probe stores its result in the CMake cache; reset it
# between flags so unsupported Clang flags are not enabled.
/usr/bin/grep -F 'unset(found)' CMakeLists.txt
/usr/bin/sed -i '' 's/unset(found)/unset(found CACHE)/' CMakeLists.txt
/usr/bin/grep -F 'unset(found CACHE)' CMakeLists.txt

# Upstream still enters po/ in release tarballs even with ENABLE_NLS=OFF.
# Do not configure translation tools during the bootstrap build.
/usr/bin/sed -i '' '/^if (EXISTS .*\/po\/rpm\.pot)/s/if (EXISTS/if (ENABLE_NLS AND EXISTS/' CMakeLists.txt
/usr/bin/grep -F 'if (ENABLE_NLS AND EXISTS ${CMAKE_SOURCE_DIR}/po/rpm.pot)' CMakeLists.txt

# Darwin does not define sighandler_t. Use the actual C signal handler type.
# Related upstream issue: https://github.com/rpm-software-management/rpm/issues/3688
/usr/bin/grep -F 'sighandler_t oldhandler' build/rpmfc.c
/usr/bin/sed -i '' 's/sighandler_t oldhandler/void (*oldhandler)(int)/' build/rpmfc.c
/usr/bin/grep -F 'void (*oldhandler)(int)' build/rpmfc.c

# Keep upstream configuration search paths and add Daruma's central macro
# file before per-user overrides. This works for rpm, rpmbuild and helper
# processes such as rpmuncompress, with no Homebrew configuration symlink.
/usr/bin/sed -i '' '/^[[:space:]]*usermacros, NULL);/i\
                "%{daruma_macrofile}", ":",\
' lib/rpmrc.c
/usr/bin/grep -F '"%{daruma_macrofile}"' lib/rpmrc.c

# Use Daruma's pkgconf (rather than a hard-coded Linux or Homebrew binary).
# Initialize the counter and replace the uninitialized BSD expr invocation.
/usr/bin/sed -i '' \
    -e 's|^pkgconfig=/usr/bin/pkg-config$|pkgconfig=%{_bindir}/pkg-config|' \
    -e '/^[[:space:]]*i=.*expr .* + 1/s|.*|        i=$((i + 1))|' \
    scripts/pkgconfigdeps.sh
/usr/bin/sed -i '' '/^-R|--requires)/a\
    i=0\
' scripts/pkgconfigdeps.sh
/usr/bin/grep -Fx 'pkgconfig=%{_bindir}/pkg-config' scripts/pkgconfigdeps.sh
/usr/bin/grep -F 'i=$((i + 1))' scripts/pkgconfigdeps.sh
/usr/bin/grep -F 'i=0' scripts/pkgconfigdeps.sh

# Darwin has no separate librt; remove the Linux-specific private linker flag.
/usr/bin/sed -i '' 's/ -lrt / /' rpm.pc.in

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
unset CMAKE_PREFIX_PATH CMAKE_MODULE_PATH CMAKE_TOOLCHAIN_FILE CMAKE_GENERATOR
unset RPM_CONFIGDIR
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG="%{__pkg_config}"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
test -r "%{daruma_macrofile}"

"%{__cmake}" -S . -B _build -G "Unix Makefiles" \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_COMPILER=%{__cc} \
    -DCMAKE_MAKE_PROGRAM=%{__make} \
    -DCMAKE_OSX_ARCHITECTURES=arm64 \
    -DCMAKE_OSX_SYSROOT="$SDKROOT" \
    -DCMAKE_INSTALL_PREFIX="%{_prefix}" \
    -DCMAKE_INSTALL_BINDIR=bin \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_INSTALL_INCLUDEDIR=include \
    -DCMAKE_INSTALL_MANDIR=share/man \
    -DCMAKE_INSTALL_DOCDIR=share/doc/packages/%{name} \
    -DCMAKE_INSTALL_SYSCONFDIR="%{_sysconfdir}" \
    -DCMAKE_INSTALL_LOCALSTATEDIR="%{_var}" \
    -DCMAKE_INSTALL_NAME_DIR="%{_libdir}" \
    -DCMAKE_INSTALL_RPATH="%{_libdir}" \
    -DCMAKE_INSTALL_RPATH_USE_LINK_PATH=OFF \
    -DCMAKE_PREFIX_PATH="%{_prefix}" \
    -DCMAKE_IGNORE_PREFIX_PATH=/opt/homebrew \
    -DCMAKE_FIND_PACKAGE_NO_PACKAGE_REGISTRY=ON \
    -DCMAKE_FIND_PACKAGE_NO_SYSTEM_PACKAGE_REGISTRY=ON \
    -DCMAKE_C_FLAGS="-I%{_includedir}" \
    -DPKG_CONFIG_EXECUTABLE="%{__pkg_config}" \
    -DPKG_CONFIG_USE_CMAKE_PREFIX_PATH=OFF \
    -DRPM_CONFIGDIR="%{rpm_configdir}" \
    -DRPM_VENDOR=daruma \
    -DLUA_INCLUDE_DIR="%{_includedir}/lua5.4" \
    -DLUA_LIBRARY="%{_libdir}/liblua.dylib" \
    -DZLIB_INCLUDE_DIR="%{_includedir}" \
    -DZLIB_LIBRARY="%{_libdir}/libz.dylib" \
    -DBZIP2_INCLUDE_DIR="%{_includedir}" \
    -DBZIP2_LIBRARY_RELEASE="%{_libdir}/libbz2.dylib" \
    -DIconv_IS_BUILT_IN=FALSE \
    -DIconv_INCLUDE_DIR="%{_includedir}" \
    -DIconv_LIBRARY="%{_libdir}/libiconv.dylib" \
    -DMAGIC_INCLUDE_DIR="%{_includedir}" \
    -DMAGIC_LIBRARY="%{_libdir}/libmagic.dylib" \
    -DOPENSSL_ROOT_DIR="%{_prefix}" \
    -DOPENSSL_USE_STATIC_LIBS=FALSE \
    -DOPENSSL_INCLUDE_DIR="%{_includedir}" \
    -DOPENSSL_CRYPTO_LIBRARY="%{_libdir}/libcrypto.dylib" \
    -DOPENSSL_SSL_LIBRARY="%{_libdir}/libssl.dylib" \
    -DENABLE_CUTF8=OFF \
    -DENABLE_NLS=OFF \
    -DENABLE_OPENMP=OFF \
    -DENABLE_PYTHON=OFF \
    -DENABLE_PLUGINS=OFF \
    -DENABLE_SQLITE=ON \
    -DENABLE_NDB=OFF \
    -DENABLE_BDB_RO=OFF \
    -DENABLE_TESTSUITE=OFF \
    -DWITH_CAP=OFF \
    -DWITH_ACL=OFF \
    -DWITH_SELINUX=OFF \
    -DWITH_DBUS=OFF \
    -DWITH_AUDIT=OFF \
    -DWITH_FSVERITY=OFF \
    -DWITH_IMAEVM=OFF \
    -DWITH_FAPOLICYD=OFF \
    -DWITH_SEQUOIA=OFF \
    -DWITH_OPENSSL=ON \
    -DWITH_LEGACY_OPENPGP=OFF \
    -DWITH_READLINE=OFF \
    -DWITH_BZIP2=ON \
    -DWITH_ICONV=ON \
    -DWITH_ZSTD=ON \
    -DWITH_LIBDW=OFF \
    -DWITH_LIBELF=OFF \
    -DWITH_LIBLZMA=ON \
    -DWITH_DOXYGEN=OFF

"%{__cmake}" --build _build --parallel 4

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
DESTDIR="%{buildroot}" "%{__cmake}" --install _build

# Only Apple Silicon and noarch are supported by Daruma.
platform="%{buildroot}%{rpm_configdir}/platform"
test -d "$platform/aarch64-darwin"
test -d "$platform/noarch-darwin"
for architecture in "$platform"/*; do
    case "${architecture##*/}" in
        aarch64-darwin|noarch-darwin) ;;
        *) rm -rf "$architecture" ;;
    esac
done

/usr/bin/install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/COPYING"

cat > "%{buildroot}%{_defaultdocdir}/packages/%{name}/DARUMA-BOOTSTRAP.md" <<'DOC'
# Daruma Stage 2 RPM

RPM uses SQLite and OpenSSL for digest calculation, without OpenPGP signing,
key import or signature verification. Add rpm-sequoia before public release.

Daruma configuration: /etc/opt/daruma.org.d/macros.d/macros.daruma
Daruma RPM database: /var/opt/daruma/rpm/db
Daruma build tree: /opt/daruma.org/rpm/build
Runtime prefix: /usr/local

Native RPM and its helpers automatically load the central macro file
supplied by daruma-rpm-config.

Review the RPM/OpenSSL license compatibility before distributing this
temporary build. Installation preserves the existing live database.
DOC

%check
%{daruma_compilers}
export LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
unset RPM_CONFIGDIR
export PATH="%{buildroot}%{_bindir}:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}"
export RPM_CONFIGDIR="%{buildroot}%{rpm_configdir}"
rpm="%{buildroot}%{_bindir}/rpm"
rpmdb="%{buildroot}%{_bindir}/rpmdb"
rpmkeys="%{buildroot}%{_bindir}/rpmkeys"
rpmbuild="%{buildroot}%{_bindir}/rpmbuild"

# Keep all test configuration and database writes in the private build tree.
testdir="$PWD/daruma-rpm-smoke"
for dir in BUILD BUILDROOT RPMS SOURCES SPECS SRPMS db tmp home xdg/rpm; do
    mkdir -p "$testdir/$dir"
done
export HOME="$testdir/home"
export XDG_CONFIG_HOME="$testdir/xdg"

"$rpm" --version | /usr/bin/grep -F "RPM version %{version}"
test "$("$rpm" --eval '%%{_dbpath}')" = /var/opt/daruma/rpm/db
test "$("$rpm" --eval '%%{_topdir}')" = /opt/daruma.org/rpm/build
test "$("$rpm" --eval '%%{_prefix}')" = /usr/local
test "$("$rpm" --eval '%%{__xz}')" = /usr/local/bin/xz
test "$("$rpm" --eval '%%{__cmake}')" = "%{__cmake}"
test "$("$rpm" --eval '%%{__pkg_config}')" = "%{__pkg_config}"
test "$("$rpm" --eval '%%{__bzip2}')" = "%{__bzip2}"
test "$("$rpm" --eval '%%{__zstd}')" = "%{__zstd}"
test "$("$rpm" --eval '%%{__file}')" = "%{__file}"
test "$("$rpm" --eval '%%{_db_backend}')" = sqlite
test "$("$rpm" --eval '%%{lua:print(6 * 7)}')" = 42

# Verify the corrected dependency generator against the staged rpm.pc file.
printf '%%s\n' "%{buildroot}%{_libdir}/pkgconfig/rpm.pc" |
    "$RPM_CONFIGDIR/pkgconfigdeps.sh" -R |
    /usr/bin/grep -Fx "%{__pkg_config}"

"$rpmdb" --dbpath "$testdir/db" --initdb
test -f "$testdir/db/rpmdb.sqlite"
test -z "$("$rpm" --dbpath "$testdir/db" -qa)"

# Delay the creation of RPM section markers until the shell runs.
/usr/bin/sed 's/@PERCENT@/%%/g' > "$testdir/SPECS/daruma-rpm-smoke.spec" <<'SPEC'
Name: daruma-rpm-smoke
Version: 1.0
Release: 1
Summary: Daruma bootstrap test package
License: MIT
BuildArch: noarch

@PERCENT@description
Disposable package for the Daruma RPM bootstrap test.

@PERCENT@install
mkdir -p "@PERCENT@{buildroot}/usr/local/share/doc/packages/daruma-rpm-smoke"
echo "hello Daruma" > "@PERCENT@{buildroot}/usr/local/share/doc/packages/daruma-rpm-smoke/test.txt"

@PERCENT@files
@PERCENT@dir /usr/local/share/doc/packages/daruma-rpm-smoke
/usr/local/share/doc/packages/daruma-rpm-smoke/test.txt
SPEC

"$rpmbuild" \
    --define "_topdir $testdir" \
    --define "_tmppath $testdir/tmp" \
    --define "_dbpath $testdir/db" \
    -bb "$testdir/SPECS/daruma-rpm-smoke.spec"
testpkg="$testdir/RPMS/noarch/daruma-rpm-smoke-1.0-1.noarch.rpm"
test -f "$testpkg"
"$rpmkeys" --dbpath "$testdir/db" --checksig "$testpkg"
"$rpm" --dbpath "$testdir/db" -qpl "$testpkg" |
    /usr/bin/grep -Fx /usr/local/share/doc/packages/daruma-rpm-smoke/test.txt

# Record only in the isolated database. Do not install test package files.
"$rpm" --dbpath "$testdir/db" --justdb --nodeps --noscripts --notriggers -U "$testpkg"
test "$("$rpm" --dbpath "$testdir/db" -q daruma-rpm-smoke)" = daruma-rpm-smoke-1.0-1.noarch

unset DYLD_LIBRARY_PATH RPM_CONFIGDIR
for binary in "%{buildroot}%{_bindir}/rpm" \
    "%{buildroot}%{_bindir}/rpmbuild" \
    "%{buildroot}%{_libdir}/librpm.dylib" \
    "%{buildroot}%{_libdir}/librpmio.dylib" \
    "%{buildroot}%{_libdir}/librpmbuild.dylib" \
    "%{buildroot}%{_libdir}/librpmsign.dylib" \
    "%{buildroot}%{rpm_configdir}/rpmuncompress"; do
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    linked_libraries="$(/usr/bin/otool -L "$binary" | /usr/bin/sed '1d')"
    printf '%%s\n' "$linked_libraries"
    if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/'; then
        echo "Unexpected dependency: $binary" >&2
        exit 1
    fi
done

# Check the actual runtime providers of the important RPM libraries.
/usr/bin/otool -L "%{buildroot}%{_libdir}/librpm.dylib" |
    /usr/bin/grep -F "%{_libdir}/libsqlite3."
/usr/bin/otool -L "%{buildroot}%{_libdir}/librpmio.dylib" |
    /usr/bin/grep -F "%{_libdir}/libcrypto."
for dependency in liblua libz libbz2 liblzma libzstd libpopt; do
    /usr/bin/otool -L "%{buildroot}%{_libdir}/librpmio.dylib" |
        /usr/bin/grep -F "%{_libdir}/$dependency."
done
for dependency in libmagic libiconv; do
    /usr/bin/otool -L "%{buildroot}%{_libdir}/librpmbuild.dylib" |
        /usr/bin/grep -F "%{_libdir}/$dependency."
done
/usr/bin/otool -L "%{buildroot}%{rpm_configdir}/rpmuncompress" |
    /usr/bin/grep -F "%{_libdir}/libarchive."

%files
%defattr(-,root,wheel,-)
%{_bindir}/rpm*
%{_bindir}/gendiff
%{_libdir}/librpm*.dylib
%{rpm_configdir}/
%{_libdir}/pkgconfig/rpm.pc
%{_libdir}/cmake/rpm/
%{_includedir}/rpm/
%{_mandir}/man1/gendiff.1*
%{_mandir}/man8/rpm*.8*
%doc %{_defaultdocdir}/packages/%{name}/
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
