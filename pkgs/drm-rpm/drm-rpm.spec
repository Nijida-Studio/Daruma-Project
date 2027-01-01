# Daruma – ODTS #369; RPM 6 upgrade, native Apple Silicon
%global daruma_macrofile /etc/opt/daruma.org.d/macros.d/macros.daruma
%global rpm_configdir %{_libdir}/rpm
Name: drm-rpm
Version: 6.1.1
Release: 1
Summary: RPM package manager and build tools for Daruma
License: GPL-2.0-or-later
URL: https://rpm.org/
Source0: https://github.com/rpm-software-management/rpm/releases/download/rpm-%{version}-release/rpm-%{version}.tar.bz2
# Verified SHA256 9ae1074c9a2888d616b40ddbaa1477683914b76d05a02e9671f59b3e09b844ad
# PB: construct/destruct nontrivial C++ string-pool mutex. Candidate upstream fix.
Patch0: rpm-6.1.1-rpmstrpool-cxx-lifetime.patch
Requires: daruma-skeleton, daruma-base-system, daruma-rpm-config
Requires: drm-pkgconf, drm-xz, drm-zlib, drm-bzip2, drm-zstd, drm-libiconv
Requires: drm-libarchive, drm-file, drm-popt, drm-sqlite, drm-lua
Requires: drm-rpm-sequoia >= 1.9.0, drm-go-car, drm-readline, drm-gettext, drm-python
BuildRequires: daruma-base-system, daruma-rpm-config, drm-rpm, drm-cmake, drm-pkgconf
BuildRequires: drm-xz, drm-zlib, drm-bzip2, drm-zstd, drm-libiconv, drm-libarchive, drm-file
BuildRequires: drm-popt, drm-sqlite, drm-lua, drm-rpm-sequoia-devel >= 1.9.0
BuildRequires: drm-go-car, drm-scdoc, drm-readline-devel, drm-gettext-devel, drm-python-devel, drm-llvm21
BuildRequires: %{__make}, %{__tar}
Provides: rpm = %{version}-%{release}
Provides: rpm-build = %{version}-%{release}
Provides: rpmbuild = %{version}-%{release}
%description
Native RPM 6 package manager and builder for Apple Silicon macOS, with the
upstream Sequoia OpenPGP implementation and SQLite and NDB database backends.
%prep
%setup -q -n rpm-%{version}
%patch -P 0 -p1
# Preserve Daruma's existing central macro configuration and precedence.
/usr/bin/grep -F 'usermacros, NULL);' lib/rpmrc.cc
/usr/bin/sed -i '' '/^[[:space:]]*usermacros, NULL);/i\
                "%{daruma_macrofile}", ":",\
' lib/rpmrc.cc
/usr/bin/grep -F '"%{daruma_macrofile}"' lib/rpmrc.cc
# Reapply existing Darwin portability corrections still present in RPM 6.
/usr/bin/sed -i '' -e 's|^pkgconfig=/usr/bin/pkg-config$|pkgconfig=%{_bindir}/pkg-config|' -e '/^[[:space:]]*i=.*expr .* + 1/s|.*|        i=$((i + 1))|' scripts/pkgconfigdeps.sh
/usr/bin/sed -i '' '/^-R|--requires)/a\
    i=0\
' scripts/pkgconfigdeps.sh
/usr/bin/grep -Fx 'pkgconfig=%{_bindir}/pkg-config' scripts/pkgconfigdeps.sh
/usr/bin/grep -F 'i=$((i + 1))' scripts/pkgconfigdeps.sh
/usr/bin/sed -i '' 's/ -lrt / /' rpm.pc.in
%build
export PATH=/opt/daruma.opt/llvm21/bin:/opt/daruma.opt/python/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin
export LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH RPM_CONFIGDIR CMAKE_PREFIX_PATH CMAKE_MODULE_PATH CMAKE_TOOLCHAIN_FILE CMAKE_GENERATOR
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
SDKROOT=$(/usr/bin/xcrun --show-sdk-path)
"%{__cmake}" -S . -B _build -G 'Unix Makefiles' \
 -DCMAKE_BUILD_TYPE=Release -DCMAKE_C_COMPILER=/opt/daruma.opt/llvm21/bin/clang -DCMAKE_CXX_COMPILER=/opt/daruma.opt/llvm21/bin/clang++ \
 -DCMAKE_MAKE_PROGRAM=%{__make} -DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_OSX_SYSROOT="$SDKROOT" \
 -DCMAKE_INSTALL_PREFIX="%{_prefix}" -DCMAKE_INSTALL_LIBDIR=lib -DCMAKE_INSTALL_NAME_DIR="%{_libdir}" -DCMAKE_INSTALL_RPATH="%{_libdir}" \
 -DCMAKE_INSTALL_DOCDIR=share/doc/packages/%{name} -DCMAKE_INSTALL_SYSCONFDIR="%{_sysconfdir}" -DCMAKE_INSTALL_LOCALSTATEDIR="%{_var}" \
 -DCMAKE_PREFIX_PATH="%{_prefix}" -DCMAKE_IGNORE_PREFIX_PATH=/opt/homebrew -DCMAKE_FIND_PACKAGE_NO_PACKAGE_REGISTRY=ON -DCMAKE_FIND_PACKAGE_NO_SYSTEM_PACKAGE_REGISTRY=ON \
 -DRPM_CONFIGDIR="%{rpm_configdir}" -DRPM_VENDOR=daruma \
 -DLUA_INCLUDE_DIR="%{_includedir}/lua5.4" -DLUA_LIBRARY="%{_libdir}/liblua.dylib" \
 -DZLIB_INCLUDE_DIR="%{_includedir}" -DZLIB_LIBRARY="%{_libdir}/libz.dylib" -DBZIP2_INCLUDE_DIR="%{_includedir}" -DBZIP2_LIBRARY_RELEASE="%{_libdir}/libbz2.dylib" \
 -DIconv_IS_BUILT_IN=FALSE -DIconv_INCLUDE_DIR="%{_includedir}" -DIconv_LIBRARY="%{_libdir}/libiconv.dylib" \
 -DPKG_CONFIG_EXECUTABLE="%{__pkg_config}" -DPKG_CONFIG_USE_CMAKE_PREFIX_PATH=OFF -DPython3_EXECUTABLE=/opt/daruma.opt/python/bin/python3.15 \
 -DENABLE_CUTF8=OFF -DENABLE_NLS=ON -DENABLE_OPENMP=OFF -DENABLE_PYTHON=ON -DENABLE_PLUGINS=ON -DENABLE_SQLITE=ON -DENABLE_NDB=ON -DENABLE_BDB_RO=OFF \
 -DENABLE_TESTSUITE=OFF -DWITH_CAP=OFF -DWITH_ACL=OFF -DWITH_SELINUX=OFF -DWITH_DBUS=OFF -DWITH_AUDIT=OFF -DWITH_FSVERITY=OFF -DWITH_IMAEVM=OFF -DWITH_FAPOLICYD=OFF \
 -DWITH_SEQUOIA=ON -DWITH_OPENSSL=OFF -DWITH_READLINE=ON -DWITH_BZIP2=ON -DWITH_ICONV=ON -DWITH_ZSTD=ON -DWITH_LIBDW=OFF -DWITH_LIBELF=OFF -DWITH_LIBLZMA=ON -DWITH_DOXYGEN=OFF
"%{__cmake}" --build _build --parallel 2
%install
export PATH=/opt/daruma.opt/llvm21/bin:/opt/daruma.opt/python/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin
export LC_ALL=C
DESTDIR="%{buildroot}" "%{__cmake}" --install _build
platform="%{buildroot}%{rpm_configdir}/platform"
test -d "$platform/aarch64-darwin"
test -d "$platform/noarch-darwin"
for architecture in "$platform"/*; do
 case "${architecture##*/}" in aarch64-darwin|noarch-darwin) ;; *) rm -rf "$architecture" ;; esac
done
/usr/bin/install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/COPYING"
# Exact staged file list; do not claim shared prefix directories.
(cd "%{buildroot}"; /usr/bin/find . \( -type f -o -type l \) -print | /usr/bin/sed -e 's|^\./|/|' -e '/\/share\/man\/man[0-9]\//s|$|*|' | LC_ALL=C /usr/bin/sort) > "$PWD/rpm-files.list"
%check
# Native private smoke tests. Upstream full suite uses OCI or Linux bwrap;
# test-suite port/guest acceptance is tracked separately and is not claimed.
export LC_ALL=C
export PATH="%{buildroot}%{_bindir}:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}"
export RPM_CONFIGDIR="%{buildroot}%{rpm_configdir}"
testdir="$PWD/daruma-native-smoke"
mkdir -p "$testdir/home" "$testdir/db" "$testdir/xdg"
export HOME="$testdir/home" XDG_CONFIG_HOME="$testdir/xdg"
rpm="%{buildroot}%{_bindir}/rpm"
"$rpm" --version | /usr/bin/grep -F "RPM version %{version}"
test "$("$rpm" --eval '%%{_dbpath}')" = /var/opt/daruma/rpm/db
test "$("$rpm" --eval '%%{_topdir}')" = /opt/daruma.org/rpm/build
test "$("$rpm" --eval '%%{_prefix}')" = /usr/local
test "$("$rpm" --eval '%%{lua:print(6 * 7)}')" = 42
"%{buildroot}%{_bindir}/rpmdb" --dbpath "$testdir/db" --initdb
test -f "$testdir/db/rpmdb.sqlite"
test -z "$("$rpm" --dbpath "$testdir/db" -qa)"
PYTHONPATH="%{buildroot}/opt/daruma.opt/python/lib/python3.15/site-packages" /opt/daruma.opt/python/bin/python3.15 -B -c 'import rpm; print(rpm.__version__)'
/usr/bin/otool -L "%{buildroot}%{_libdir}/librpmio.dylib" | /usr/bin/grep -F 'librpm_sequoia'
test "$(/usr/bin/lipo -archs "$rpm")" = arm64
# Regression: ordinary SPEC parsing must construct the string pool correctly.
cat > "$testdir/native-fixture.spec" <<'TESTSPEC'
Name: daruma-rpm6-smoke
Version: 1.0
Release: 1
Summary: Native SPEC parser integration fixture
License: MIT
BuildArch: noarch
@PERCENT@description
Disposable native RPM parser fixture.
@PERCENT@files
TESTSPEC
/usr/bin/sed -i '' 's/@PERCENT@/%%/g' "$testdir/native-fixture.spec"
"%{buildroot}%{_bindir}/rpmspec" -P "$testdir/native-fixture.spec" | /usr/bin/grep -F 'Name: daruma-rpm6-smoke'
unset DYLD_LIBRARY_PATH RPM_CONFIGDIR
%files -f rpm-files.list
%defattr(-,root,wheel,-)
%dir %{rpm_configdir}
%dir %{_includedir}/rpm
%dir %{_defaultlicensedir}/%{name}
