# SPEC file for drm-lmdb
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #300
# https://github.com/Nijida-Studio/Daruma-Project/issues/300

Name:           drm-lmdb
Version:        1.0.3
Release:        1
Summary:        Native Lightning Memory-Mapped Database library and tools
License:        OLDAP-2.8
URL:            https://www.openldap.org/
# LMDB 1.0.3 as shipped in the authenticated OpenLDAP 2.7.2 release.
Source0:        https://www.openldap.org/software/download/OpenLDAP/openldap-release/openldap-2.7.2.tgz
Source1:        https://www.openldap.org/software/download/OpenLDAP/openldap-release/openldap-2.7.2.tgz.asc
Source2:        openldap-2.7.2-release-key.asc
Source99:       daruma-dsym-gnu.sh
Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       lmdb = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native ARM64 Darwin LMDB shared library and database inspection, copy,
import/export and drop tools. Source release is aligned with OpenLDAP.

%package devel
Summary:        Headers, static library and development metadata for LMDB
Requires:       %{name} = %{version}-%{release}
%description devel
Public LMDB header, native static archive and pkg-config metadata.

%package debug
Summary:        Native symbols and matching sources for LMDB
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching native dSYM bundles and source files.

%prep
printf '%%s  %%s\n' aad731aa22118ff327b9b4ddfc4b6f18ef9476586205da88a532e90940b523d2 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 9c620abd08e9a49dd70e8f3332667c60ed5211541afd5b7257023b93f2c8cf8b '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 24a64d58467923ede12ed5dbc551d8a252a8a29719c5fa3a2a01908fbe9befaa '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 179e2cb0c89d83236011ae517abed524b1a43062fb3adabc01ab56fc2b95db4e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n openldap-2.7.2

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
cd libraries/liblmdb
opt="-O2 -g -gdwarf-4 -arch arm64 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source"
%{__make} -j4 CC="$CC" AR=/usr/bin/ar OPT="$opt" LDFLAGS='-pthread -arch arm64' SOEXT=.dylib SOFULL=.1.0.dylib SOVER=liblmdb.1.dylib VERSION_OPT='-Wl,-install_name,%{_libdir}/liblmdb.1.dylib -Wl,-compatibility_version,1.0.0 -Wl,-current_version,1.0.3' prefix='%{_prefix}' libdir='%{_libdir}' includedir='%{_includedir}' all mtest_enc

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
cd libraries/liblmdb
/usr/bin/install -d '%{buildroot}%{_bindir}' '%{buildroot}%{_libdir}/pkgconfig' '%{buildroot}%{_includedir}' '%{buildroot}%{_mandir}/man1' '%{buildroot}%{_defaultdocdir}/packages/%{name}' '%{buildroot}%{_defaultlicensedir}/%{name}'
for f in mdb_stat mdb_copy mdb_dump mdb_load mdb_drop; do
  /usr/bin/install -m 0755 "$f" '%{buildroot}%{_bindir}/'
  /usr/bin/install -m 0644 "$f.1" '%{buildroot}%{_mandir}/man1/'
done
/usr/bin/install -m 0755 liblmdb.1.0.dylib '%{buildroot}%{_libdir}/'
ln -s liblmdb.1.0.dylib '%{buildroot}%{_libdir}/liblmdb.1.dylib'
ln -s liblmdb.1.dylib '%{buildroot}%{_libdir}/liblmdb.dylib'
/usr/bin/install -m 0644 liblmdb.a '%{buildroot}%{_libdir}/'
/usr/bin/install -m 0644 lmdb.h '%{buildroot}%{_includedir}/'
# Preserve upstream identity/version while advertising portable link/include paths.
/usr/bin/sed -e 's|^Cflags:.*|Cflags: -I${includedir} -pthread|' -e '/^Libs:/d' lmdb.pc > '%{buildroot}%{_libdir}/pkgconfig/lmdb.pc'
printf '%%s\n' 'Libs: -L${libdir} -llmdb' 'Libs.private: -ldl -pthread' >> '%{buildroot}%{_libdir}/pkgconfig/lmdb.pc'
/usr/bin/install -m 0644 CHANGES '%{buildroot}%{_defaultdocdir}/packages/%{name}/'
/usr/bin/install -m 0644 LICENSE COPYRIGHT '%{buildroot}%{_defaultlicensedir}/%{name}/'
/bin/sh '%{SOURCE99}' '%{buildroot}' '%{_prefix}' '%{debug_path}'

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
cd libraries/liblmdb
opt="-O2 -g -gdwarf-4 -arch arm64 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source"
# Original upstream default test and additional stock tests in separate databases.
%{__make} CC="$CC" AR=/usr/bin/ar OPT="$opt" LDFLAGS='-pthread -arch arm64' SOEXT=.dylib SOFULL=.1.0.dylib SOVER=liblmdb.1.dylib VERSION_OPT='-Wl,-install_name,%{_libdir}/liblmdb.1.dylib -Wl,-compatibility_version,1.0.0 -Wl,-current_version,1.0.3' prefix='%{_prefix}' libdir='%{_libdir}' includedir='%{_includedir}' test
src="$PWD"
for x in mtest2 mtest3 mtest4 mtest5 mtest_enc; do
 t=$(mktemp -d "$src/check-$x.XXXXXX")
 mkdir "$t/testdb"
 (cd "$t"; "$src/$x" > test.log 2>&1) || { cat "$t/test.log"; exit 1; }
 echo "$x PASS"
done
for f in '%{buildroot}%{_libdir}/liblmdb.1.0.dylib' '%{buildroot}%{_bindir}/mdb_stat' '%{buildroot}%{_bindir}/mdb_copy' '%{buildroot}%{_bindir}/mdb_dump' '%{buildroot}%{_bindir}/mdb_load' '%{buildroot}%{_bindir}/mdb_drop'; do
 test "$(/usr/bin/lipo -archs "$f")" = arm64
 /usr/bin/codesign --verify --strict "$f"
 /usr/bin/otool -L "$f"
done
'%{buildroot}%{_bindir}/mdb_stat' -V | grep -F 'LMDB %{version}'

%files
%defattr(-,root,wheel,-)
%{_bindir}/mdb_stat
%{_bindir}/mdb_copy
%{_bindir}/mdb_dump
%{_bindir}/mdb_load
%{_bindir}/mdb_drop
%{_libdir}/liblmdb.1.0.dylib
%{_libdir}/liblmdb.1.dylib
%{_mandir}/man1/mdb_*.1*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/CHANGES
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE
%license %{_defaultlicensedir}/%{name}/COPYRIGHT

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/lmdb.h
%{_libdir}/liblmdb.a
%{_libdir}/liblmdb.dylib
%{_libdir}/pkgconfig/lmdb.pc

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
