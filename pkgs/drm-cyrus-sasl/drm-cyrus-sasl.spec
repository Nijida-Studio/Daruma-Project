# SPEC file for drm-cyrus-sasl
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #299, #310
# https://github.com/Nijida-Studio/Daruma-Project/issues/299

Name:           drm-cyrus-sasl
Version:        2.1.28
Release:        2
Summary:        Native Cyrus SASL library and mechanism plugins
License:        BSD-4-Clause
URL:            https://www.cyrusimap.org/sasl/
Source0:        https://github.com/cyrusimap/cyrus-sasl/releases/download/cyrus-sasl-%{version}/cyrus-sasl-%{version}.tar.gz
Source1:        https://github.com/cyrusimap/cyrus-sasl/releases/download/cyrus-sasl-%{version}/cyrus-sasl-%{version}.tar.gz.sig
Source2:        cyrus-sasl-%{version}-release-key.asc
Source99:       daruma-dsym-gnu.sh
Requires:       daruma-skeleton
Requires:       drm-openssl
Requires:       drm-lmdb >= 1.0.3
Requires:       drm-krb5 >= 1.22.5
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-openssl-devel
BuildRequires:  drm-lmdb-devel >= 1.0.3
BuildRequires:  drm-krb5-devel >= 1.22.5
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       cyrus-sasl = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native ARM64 Darwin Cyrus SASL library and upstream mechanism plugins with
Daruma OpenSSL, LMDB and native MIT Kerberos GSSAPI support. The Apple-provided SASL framework is not
replaced, and no authentication daemon or service is activated.

%package devel
Summary:        Headers, static libraries and development metadata for Cyrus SASL
Requires:       %{name} = %{version}-%{release}
Requires:       drm-openssl-devel
Requires:       drm-lmdb-devel >= 1.0.3
Requires:       drm-krb5-devel >= 1.22.5
%description devel
Public SASL headers, static libraries and pkg-config metadata.

%package tools
Summary:        Cyrus SASL administrative utilities
Requires:       %{name} = %{version}-%{release}
%description tools
Upstream plugin and local database administration utilities. Installation does
not configure, initialize or activate an authentication service.

%package debug
Summary:        Native symbols and matching source files for Cyrus SASL
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching native dSYM bundles and source files.

%prep
printf '%%s  %%s\n' 7ccfc6abd01ed67c1a0924b353e526f1b766b21f42d4562ee635a8ebfc5bb38c '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' e6169548f42234eb2b1af9719415016a57116835b8ea494596f52743b49971fd '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 85b1dd046fbe80598ceb2e56e4b1004a5912baef2158b5ca494522bb73cce25b '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 179e2cb0c89d83236011ae517abed524b1a43062fb3adabc01ab56fc2b95db4e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n cyrus-sasl-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG="%{_bindir}/pkg-config" PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
# Upstream release uses legacy C declarations; C17 preserves the intended language mode.
export CFLAGS="-std=gnu17 -O2 -g -gdwarf-4 -arch arm64 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir}"
./configure --prefix='%{_prefix}' --libdir='%{_libdir}' --sysconfdir='%{_sysconfdir}' --mandir='%{_mandir}' \
 --enable-shared --enable-static --disable-macos-framework \
 --with-dblib=lmdb --with-openssl='%{_prefix}' --with-plugindir='%{_libdir}/sasl2' \
 --with-configdir='%{_sysconfdir}/sasl2' --with-dbpath='%{_localstatedir}/sasl2/sasldb2' \
 --without-saslauthd --without-authdaemond --without-ldap --disable-ldapdb --disable-sql \
 --enable-gssapi=%{_prefix} --with-gss_impl=mit
# This prevents upstream's unconditional framework symlink installation hook.
grep -Eq '^INSTALLOSX = *$' Makefile
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
%{__make} install DESTDIR='%{buildroot}'
test ! -e '%{buildroot}/Library/Frameworks'
/usr/bin/find '%{buildroot}%{_libdir}' -type f -name '*.la' -delete
# Static plugin dependencies are not advertised by upstream's .pc template.
pc='%{buildroot}%{_libdir}/pkgconfig/libsasl2.pc'
/usr/bin/sed -e '/^Libs.private:/d' "$pc" > "$pc.tmp"
printf '%%s\n' 'Requires.private: libcrypto, lmdb, mit-krb5-gssapi, mit-krb5' 'Libs.private: -ldl -lresolv' >> "$pc.tmp"
mv "$pc.tmp" "$pc"
/usr/bin/install -d '%{buildroot}%{_sysconfdir}/sasl2' '%{buildroot}%{_localstatedir}/sasl2' '%{buildroot}%{_defaultdocdir}/packages/%{name}' '%{buildroot}%{_defaultlicensedir}/%{name}'
/usr/bin/install -m 0644 README AUTHORS '%{buildroot}%{_defaultdocdir}/packages/%{name}/'
/usr/bin/install -m 0644 COPYING '%{buildroot}%{_defaultlicensedir}/%{name}/'
/bin/sh '%{SOURCE99}' '%{buildroot}' '%{_prefix}' '%{debug_path}'

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
# Original check target; the optional interactive testsuite requires an isolated
# guest with synthetic authentication data and Kerberos tickets, not the host.
%{__make} check
root='%{buildroot}%{_prefix}'
mkdir -p "$PWD/private-config" "$PWD/private-home"
for f in '%{buildroot}%{_libdir}/libsasl2.3.dylib' '%{buildroot}%{_libdir}/sasl2/'*.3.so '%{buildroot}%{_sbindir}/pluginviewer' '%{buildroot}%{_sbindir}/sasldblistusers2' '%{buildroot}%{_sbindir}/saslpasswd2'; do
 test "$(/usr/bin/lipo -archs "$f")" = arm64
 /usr/bin/codesign --verify --strict "$f"
 /usr/bin/otool -L "$f"
done
cat > version-smoke.c <<'C'
#include <sasl/sasl.h>
#include <assert.h>
#include <stdio.h>
#include <string.h>
int main(void) {
 const char *implementation=NULL,*version=NULL; int ma=0,mi=0,step=0,patch=0;
 sasl_version_info(&implementation,&version,&ma,&mi,&step,&patch);
 assert(ma==2 && mi==1 && step==28); puts(version);
 assert(sasl_client_init(NULL)==SASL_OK);
 const char **p=sasl_global_listmech(); int scram=0,gssapi=0;
 for(;p && *p;++p){puts(*p); if(strstr(*p,"SCRAM-SHA-")!=NULL) scram=1; if(strcmp(*p,"GSSAPI")==0) gssapi=1; }
 assert(scram && gssapi); assert(sasl_client_done()==SASL_OK); return 0;
}
C
"$CC" -I"$root/include" version-smoke.c -L"$root/lib" -lsasl2 -o version-shared
"$CC" -I"$root/include" version-smoke.c "$root/lib/libsasl2.a" -L%{_libdir} -lcrypto -llmdb -lgssapi_krb5 -lkrb5 -lk5crypto -lcom_err -ldl -lresolv -o version-static
env -i HOME="$PWD/private-home" SASL_PATH="$root/lib/sasl2" SASL_CONF_PATH="$PWD/private-config" DYLD_LIBRARY_PATH="$root/lib" ./version-shared
env -i HOME="$PWD/private-home" SASL_PATH="$root/lib/sasl2" SASL_CONF_PATH="$PWD/private-config" ./version-static

%files
%defattr(-,root,wheel,-)
%{_libdir}/libsasl2.3.dylib
%dir %{_libdir}/sasl2
%{_libdir}/sasl2/*.so
%dir %{_sysconfdir}/sasl2
%dir %attr(0750,root,wheel) %{_localstatedir}/sasl2
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/sasl/
%{_libdir}/libsasl2.dylib
%{_libdir}/libsasl2.a
%{_libdir}/sasl2/*.a
%{_libdir}/pkgconfig/libsasl2.pc
%{_mandir}/man3/sasl*.3*

%files tools
%defattr(-,root,wheel,-)
%{_sbindir}/pluginviewer
%{_sbindir}/sasldblistusers2
%{_sbindir}/saslpasswd2
%{_mandir}/man8/pluginviewer.8*
%{_mandir}/man8/sasldblistusers2.8*
%{_mandir}/man8/saslpasswd2.8*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
