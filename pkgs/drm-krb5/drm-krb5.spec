# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# ODTS Task: #308
# https://github.com/Nijida-Studio/Daruma-Project/issues/308
Name:           drm-krb5
Version:        1.22.5
Release:        1
Summary:        Native MIT Kerberos and GSSAPI libraries for Daruma
License:        MIT AND BSD-2-Clause AND BSD-3-Clause
URL:            https://web.mit.edu/kerberos/
Source0:        https://kerberos.org/dist/krb5/1.22/krb5-%{version}.tar.gz
Source1:        https://kerberos.org/dist/krb5/1.22/krb5-%{version}.tar.gz.asc
Source2:        krb5-1.22.5-release-key.asc
Source99:       daruma-dsym-gnu.sh
Patch0:         krb5-1.22.5-daruma-native-cache.patch
Requires:       daruma-skeleton
Requires:       drm-openssl
Requires:       drm-gettext
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-bison
BuildRequires:  drm-pkgconf
BuildRequires:  drm-openssl-devel
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-readline-devel
BuildRequires:  drm-lmdb-devel
BuildRequires:  drm-openldap-devel >= 2.7.2-2
BuildRequires:  drm-cyrus-sasl-devel
BuildRequires:  %{__patch}
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       krb5 = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native MIT Kerberos and GSSAPI client libraries using Daruma OpenSSL and
Daruma-specific configuration paths. No Apple Kerberos credential-cache bridge
or automatic service activation. Optional administration and server tools are
separate packages.

%package devel
Summary:        Native MIT Kerberos client development interfaces
Requires:       %{name} = %{version}-%{release}
%description devel
Client headers, linker aliases, compile_et, krb5-config and pkg-config data.

%package admin-libs
Summary:        Native MIT Kerberos administration libraries
Requires:       %{name} = %{version}-%{release}
%description admin-libs
Administration libraries shared by the client kinit program and optional
server tools; no daemon, account or credential configuration is installed.

%package tools
Summary:        Native MIT Kerberos client command-line programs
Requires:       %{name}-admin-libs = %{version}-%{release}
Requires:       drm-readline
%description tools
Client tools and remote administration CLI, with no system credential or
service configuration installed. The upstream ksu binary is not setuid.

%package server
Summary:        Optional MIT Kerberos server and local administration files
Requires:       %{name}-admin-libs = %{version}-%{release}
Requires:       drm-openldap >= 2.7.2-2
Requires:       drm-lmdb
Requires:       drm-readline
%description server
Optional KDC and administration binaries, server-side libraries and native
LDAP, LMDB and DB2 backends. Installation does not start or configure a service.

%package server-devel
Summary:        Server-side MIT Kerberos development interfaces
Requires:       %{name}-devel = %{version}-%{release}
Requires:       %{name}-server = %{version}-%{release}
%description server-devel
Server headers, linker aliases and package metadata for server-side software.

%package examples
Summary:        MIT Kerberos example applications and configuration templates
Requires:       %{name} = %{version}-%{release}
%description examples
Upstream example clients and servers, test plugin, and inert configuration
examples. No sample program or service is started by installation.

%package debug
Summary:        Native debug symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and source files from the same native build.

%prep
printf '%%s  %%s\n' b46a99a5e56ea8f027e9315dd0a149f37b72257d56c61d415d6293d43674f43d '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 48f68c4bec029bb63de792b002cf9e80c64627dcad5023bdab4fe46e0edecf94 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' f036414f20ac3bb570b1cb80f8e61f9ca04a4d4571eb98e8dace5a0dcc4bff67 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 179e2cb0c89d83236011ae517abed524b1a43062fb3adabc01ab56fc2b95db4e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n krb5-%{version}
%patch -P 0 -p1

%build
cd src
export PATH="%{_bindir}:/opt/daruma.opt/perl/bin:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)" PKG_CONFIG="%{_bindir}/pkg-config" PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export CFLAGS="-O2 -g -gdwarf-4 -arch arm64 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -Wa,-fdebug-prefix-map=$(/bin/pwd -P)=%{debug_path}/source -fdebug-prefix-map=$(/bin/pwd -P)=%{debug_path}/source"
export CPPFLAGS="-I%{_includedir}" LDFLAGS="-arch arm64 -L%{_libdir}"
export DEFCCNAME='FILE:/tmp/daruma-krb5cc_%%{uid}' DEFKTNAME='FILE:%{_sysconfdir}/krb5.keytab' DEFCKTNAME='FILE:/var/opt/daruma/krb5/user/%%{euid}/client.keytab'
# The private C-only acceptance scope does not use a non-Daruma Python.
export PYTHON=/usr/bin/false
./configure --prefix='%{_prefix}' --sysconfdir='%{_sysconfdir}' --localstatedir=/var/opt/daruma --runstatedir=/var/opt/daruma/run --with-krb5-config=no --with-ldap --with-lmdb --with-readline --with-crypto-impl=openssl --without-system-verto --disable-rpath
%{__make} -j4

%install
cd src
export PATH="%{_bindir}:/opt/daruma.opt/perl/bin:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
%{__make} install INSTALL_SETUID='/usr/local/bin/install -c -m 0755' DESTDIR='%{buildroot}'
# Preserve normal executable permissions; never install ksu setuid.
/bin/chmod 0755 '%{buildroot}%{_bindir}/ksu'
/usr/bin/install -d '%{buildroot}%{_defaultdocdir}/packages/%{name}' '%{buildroot}%{_defaultlicensedir}/%{name}'
/usr/bin/install -m 0644 ../README '%{buildroot}%{_defaultdocdir}/packages/%{name}/'
/usr/bin/install -m 0644 ../NOTICE '%{buildroot}%{_defaultlicensedir}/%{name}/'
/bin/sh '%{SOURCE99}' '%{buildroot}' '%{_prefix}' '%{debug_path}'
# Bison renames y.tab.c to getdate.c; preserve exact generated debugger aliases.
for dir in kadmin/cli plugins/kdb/ldap/ldap_util; do
 /usr/bin/install -m 0644 "$dir/getdate.c" '%{buildroot}%{debug_path}/source/'"$dir/y.tab.c"
done
# Source aliases in this directory are symlinks to the real Unicode sources.
for name in ucdata.c ucdata.h uctable.h; do
 /usr/bin/install -m 0644 "lib/krb5/unicode/$name" '%{buildroot}%{debug_path}/source/lib/krb5/unicode/'"$name"
done

%check
cd src
export PATH="%{_bindir}:/opt/daruma.opt/perl/bin:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
mkdir -m 700 "$PWD/private-home"
export HOME="$PWD/private-home" KRB5CCNAME="FILE:$PWD/private-home/test.ccache" KRB5_KTNAME="FILE:$PWD/private-home/test.keytab"
# Original offline C unit suites; server/realm/Python integration is separate.
for subdir in util/support util/et util/profile lib/crypto/crypto_tests lib/gssapi/generic; do
  echo "Daruma upstream check-unix: $subdir"
  %{__make} -C "$subdir" check-unix
 done
root='%{buildroot}%{_prefix}'
for f in "$root/lib/libkrb5.3.3.dylib" "$root/lib/libgssapi_krb5.2.2.dylib"; do
 test "$(/usr/bin/lipo -archs "$f")" = arm64
 /usr/bin/otool -hv "$f" | grep -q TWOLEVEL
 /usr/bin/otool -L "$f"
 if /usr/bin/otool -L "$f" | grep -E 'Kerberos.framework|GSS.framework|/opt/homebrew/'; then exit 1; fi
 done
cat > daruma-krb5-smoke.c <<'C'
#include <krb5.h>
#include <gssapi/gssapi.h>
#include <stdio.h>
int main(void) {
 krb5_context ctx = NULL;
 OM_uint32 minor = 0;
 gss_OID_set mechs = GSS_C_NO_OID_SET;
 if (krb5_init_context(&ctx)) return 1;
 krb5_free_context(ctx);
 if (gss_indicate_mechs(&minor, &mechs) != GSS_S_COMPLETE || !mechs || !mechs->count) return 2;
 gss_release_oid_set(&minor, &mechs);
 puts("Native MIT Kerberos and GSSAPI initialization PASS");
 return 0;
}
C
"$CC" -I"$root/include" daruma-krb5-smoke.c -L"$root/lib" -lkrb5 -lgssapi_krb5 -o daruma-krb5-smoke
env -i HOME="$HOME" KRB5_CONFIG="$HOME/absent.conf" KRB5CCNAME="FILE:$HOME/test.ccache" DYLD_LIBRARY_PATH="$root/lib" ./daruma-krb5-smoke

%files
%defattr(-,root,wheel,-)
%{_libdir}/libcom_err.[0-9]*.dylib
%{_libdir}/libgssapi_krb5.[0-9]*.dylib
%{_libdir}/libgssrpc.[0-9]*.dylib
%{_libdir}/libk5crypto.[0-9]*.dylib
%{_libdir}/libkadm5clnt_mit.[0-9]*.dylib
%{_libdir}/libkrb5.[0-9]*.dylib
%{_libdir}/libkrb5support.[0-9]*.dylib
%dir %{_libdir}/krb5
%dir %{_libdir}/krb5/plugins
%dir %{_libdir}/krb5/plugins/preauth
%dir %{_libdir}/krb5/plugins/tls
%{_libdir}/krb5/plugins/preauth/pkinit.so
%{_libdir}/krb5/plugins/preauth/spake.so
%{_libdir}/krb5/plugins/tls/k5tls.so
%{_datadir}/locale/*/LC_MESSAGES/mit-krb5.mo
%{_mandir}/man5/krb5.conf.5*
%{_mandir}/man7/kerberos.7*
%doc %{_defaultdocdir}/packages/%{name}/README
%license %{_defaultlicensedir}/%{name}/NOTICE

%files devel
%{_bindir}/compile_et
%{_bindir}/krb5-config
%{_includedir}/com_err.h
%{_includedir}/gssapi.h
%{_includedir}/gssapi/
%{_includedir}/gssrpc/
%{_includedir}/kadm5/
%{_includedir}/krb5.h
%{_includedir}/krb5/
%{_includedir}/profile.h
%{_libdir}/libcom_err.dylib
%{_libdir}/libgssapi_krb5.dylib
%{_libdir}/libgssrpc.dylib
%{_libdir}/libk5crypto.dylib
%{_libdir}/libkadm5clnt.dylib
%{_libdir}/libkadm5clnt_mit.dylib
%{_libdir}/libkrb5.dylib
%{_libdir}/libkrb5support.dylib
%{_libdir}/pkgconfig/gssrpc.pc
%{_libdir}/pkgconfig/kadm-client.pc
%{_libdir}/pkgconfig/krb5*.pc
%{_libdir}/pkgconfig/mit-krb5*.pc
%{_datadir}/et/
%{_mandir}/man1/compile_et.1*
%{_mandir}/man1/krb5-config.1*

%files admin-libs
%{_libdir}/libkadm5srv_mit.[0-9]*.dylib
%{_libdir}/libkdb5.[0-9]*.dylib

%files tools
%{_bindir}/k5srvutil
%{_bindir}/kadmin
%{_bindir}/kdestroy
%{_bindir}/kinit
%{_bindir}/klist
%{_bindir}/kpasswd
%{_bindir}/ksu
%{_bindir}/kswitch
%{_bindir}/ktutil
%{_bindir}/kvno
%{_mandir}/man1/k5srvutil.1*
%{_mandir}/man1/kadmin.1*
%{_mandir}/man1/kdestroy.1*
%{_mandir}/man1/kinit.1*
%{_mandir}/man1/klist.1*
%{_mandir}/man1/kpasswd.1*
%{_mandir}/man1/ksu.1*
%{_mandir}/man1/kswitch.1*
%{_mandir}/man1/ktutil.1*
%{_mandir}/man1/kvno.1*
%{_mandir}/man5/.k5identity.5*
%{_mandir}/man5/.k5login.5*
%{_mandir}/man5/k5identity.5*
%{_mandir}/man5/k5login.5*

%files server
%{_sbindir}/kadmin.local
%{_sbindir}/kadmind
%{_sbindir}/kdb5_ldap_util
%{_sbindir}/kdb5_util
%{_sbindir}/kprop
%{_sbindir}/kpropd
%{_sbindir}/kproplog
%{_sbindir}/krb5-send-pr
%{_sbindir}/krb5kdc
%{_libdir}/libkdb_ldap.[0-9]*.dylib
%{_libdir}/libkrad.[0-9]*.dylib
%{_libdir}/libverto.[0-9]*.dylib
%{_libdir}/krb5/plugins/kdb/
%{_libdir}/krb5/plugins/preauth/otp.so
%{_mandir}/man5/kadm5.acl.5*
%{_mandir}/man5/kdc.conf.5*
%{_mandir}/man8/kadmin.local.8*
%{_mandir}/man8/kadmind.8*
%{_mandir}/man8/kdb5_ldap_util.8*
%{_mandir}/man8/kdb5_util.8*
%{_mandir}/man8/kprop.8*
%{_mandir}/man8/kpropd.8*
%{_mandir}/man8/kproplog.8*
%{_mandir}/man8/krb5kdc.8*

%files server-devel
%{_includedir}/kdb.h
%{_includedir}/krad.h
%{_includedir}/verto.h
%{_includedir}/verto-module.h
%{_libdir}/libkadm5srv.dylib
%{_libdir}/libkadm5srv_mit.dylib
%{_libdir}/libkdb5.dylib
%{_libdir}/libkdb_ldap.dylib
%{_libdir}/libkrad.dylib
%{_libdir}/libverto.dylib
%{_libdir}/pkgconfig/kadm-server.pc
%{_libdir}/pkgconfig/kdb.pc

%files examples
%{_bindir}/gss-client
%{_bindir}/sclient
%{_bindir}/sim_client
%{_bindir}/uuclient
%{_sbindir}/gss-server
%{_sbindir}/sim_server
%{_sbindir}/sserver
%{_sbindir}/uuserver
%{_libdir}/krb5/plugins/preauth/test.so
%{_datadir}/examples/krb5/
%{_mandir}/man1/sclient.1*
%{_mandir}/man8/sserver.8*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
