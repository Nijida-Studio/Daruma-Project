# SPEC file for drm-openldap
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #298
# https://github.com/Nijida-Studio/Daruma-Project/issues/298

Name:           drm-openldap
Version:        2.7.2
Release:        2
Summary:        Native OpenLDAP client libraries and command-line utilities
License:        OLDAP-2.8
URL:            https://www.openldap.org/
Source0:        https://www.openldap.org/software/download/OpenLDAP/openldap-release/openldap-%{version}.tgz
Source1:        https://www.openldap.org/software/download/OpenLDAP/openldap-release/openldap-%{version}.tgz.asc
Source2:        openldap-%{version}-release-key.asc
Source99:       daruma-dsym-gnu.sh
Requires:       daruma-skeleton
Requires:       drm-openssl
Requires:       drm-cyrus-sasl >= 2.1.28
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-openssl-devel
BuildRequires:  drm-cyrus-sasl-devel >= 2.1.28
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       openldap = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native ARM64 OpenLDAP client and BER libraries, with Daruma OpenSSL and Cyrus
SASL. The macOS LDAP framework is not replaced. No directory server is installed
or enabled by this client package.

%package devel
Summary:        OpenLDAP public headers, static libraries and development metadata
Requires:       %{name} = %{version}-%{release}
Requires:       drm-openssl-devel
Requires:       drm-cyrus-sasl-devel >= 2.1.28
%description devel
Public LDAP and BER APIs, static archives, manual pages and pkg-config metadata.

%package tools
Summary:        OpenLDAP command-line client utilities
Requires:       %{name} = %{version}-%{release}
%description tools
Upstream client utilities; no directory service is installed or activated.

%package debug
Summary:        Matching native OpenLDAP debug symbols and source files
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Native dSYM bundles and associated source files.

%prep
printf '%%s  %%s\n' aad731aa22118ff327b9b4ddfc4b6f18ef9476586205da88a532e90940b523d2 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 9c620abd08e9a49dd70e8f3332667c60ed5211541afd5b7257023b93f2c8cf8b '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 24a64d58467923ede12ed5dbc551d8a252a8a29719c5fa3a2a01908fbe9befaa '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 179e2cb0c89d83236011ae517abed524b1a43062fb3adabc01ab56fc2b95db4e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n openldap-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG="%{_bindir}/pkg-config" PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export CFLAGS="-std=gnu17 -O2 -g -gdwarf-4 -arch arm64 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -Wa,-fdebug-prefix-map=$(/bin/pwd -P)=%{debug_path}/source -fdebug-prefix-map=$(/bin/pwd -P)=%{debug_path}/source"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir}"
./configure --prefix='%{_prefix}' --libdir='%{_libdir}' --sysconfdir='%{_sysconfdir}' --mandir='%{_mandir}' --localstatedir='%{_localstatedir}/openldap' \
 --enable-shared --enable-static --enable-dynamic --with-tls=openssl --with-cyrus-sasl --without-systemd --disable-slapd --disable-balancer
%{__make} -j4 depend
# The Darwin client dylibs must bind to their declared providers, even when
# an SDK framework loads a different SASL implementation into the process.
# Use Libtool's ordinary no-undefined option for the standalone libraries.
%{__make} -j4 'UNIX_LTFLAGS_LIB=-no-undefined $(LTVERSION) -rpath $(libdir)'

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
# Preserve DWARF object mappings for the separate debug package.
%{__make} install 'UNIX_LTFLAGS_LIB=-no-undefined $(LTVERSION) -rpath $(libdir)' STRIP_OPTS= DESTDIR='%{buildroot}'
/usr/bin/find '%{buildroot}%{_libdir}' -type f -name '*.la' -delete
# Upstream installs server-only manuals even for client-only builds.
/usr/bin/find '%{buildroot}%{_mandir}/man5' -name 'slap*' -delete
/usr/bin/find '%{buildroot}%{_mandir}/man5' -name 'lloadd*' -delete
/usr/bin/find '%{buildroot}%{_mandir}/man8' \( -type f -o -type l \) -delete
/usr/bin/install -d '%{buildroot}%{_defaultdocdir}/packages/%{name}' '%{buildroot}%{_defaultlicensedir}/%{name}'
/usr/bin/install -m 0644 README ANNOUNCEMENT CHANGES '%{buildroot}%{_defaultdocdir}/packages/%{name}/'
/usr/bin/install -m 0644 LICENSE COPYRIGHT '%{buildroot}%{_defaultlicensedir}/%{name}/'
/bin/sh '%{SOURCE99}' '%{buildroot}' '%{_prefix}' '%{debug_path}'

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
# Client-only upstream check: server/MDB and load-balancer tests are not executed.
%{__make} check
root='%{buildroot}%{_prefix}'
for f in "$root/lib/libldap.2.dylib" "$root/lib/liblber.2.dylib" "$root/bin/ldapsearch"; do
 test "$(/usr/bin/lipo -archs "$f")" = arm64
 /usr/bin/codesign --verify --strict "$f"
 /usr/bin/otool -L "$f"
 /usr/bin/otool -hv "$f" | grep -q TWOLEVEL
done
cat > client-smoke.c <<'C'
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <ldap.h>
#include <lber.h>
int main(void) {
 LDAPAPIInfo info = {0}; info.ldapai_info_version = LDAP_API_INFO_VERSION;
 assert(ldap_get_option(NULL, LDAP_OPT_API_INFO, &info) == LDAP_SUCCESS);
 assert(info.ldapai_vendor_version == 20702); puts(info.ldapai_vendor_name);
 ldap_memfree(info.ldapai_vendor_name); ldap_memvfree((void **) info.ldapai_extensions);
 LDAPURLDesc *url = NULL;
 assert(ldap_url_parse("ldap://example.invalid/dc=example,dc=invalid", &url) == LDAP_URL_SUCCESS);
 assert(!strcmp(url->lud_host, "example.invalid")); ldap_free_urldesc(url);
 BerElement *ber = ber_alloc_t(LBER_USE_DER); struct berval *value = NULL;
 assert(ber != NULL); assert(ber_printf(ber, "i", 42) != -1);
 assert(ber_flatten(ber, &value) == 0); assert(value->bv_len == 3);
 ber_bvfree(value); ber_free(ber, 1); return 0;
}
C
"$CC" -I"$root/include" client-smoke.c -L"$root/lib" -lldap -llber -o client-shared
"$CC" -I"$root/include" client-smoke.c "$root/lib/libldap.a" "$root/lib/liblber.a" -L%{_libdir} -lsasl2 -lssl -lcrypto -lresolv -o client-static
mkdir -p "$PWD/private-home"
env -i HOME="$PWD/private-home" LDAPNOINIT=1 DYLD_LIBRARY_PATH="$root/lib" ./client-shared
# Verify native SASL imports are bound to their specific Mach-O dependency.
/usr/bin/nm -m "$root/lib/libldap.2.dylib" | grep -E "_sasl_version.*\(from libsasl2\)"
env -i HOME="$PWD/private-home" LDAPNOINIT=1 ./client-static
env -i HOME="$PWD/private-home" LDAPNOINIT=1 DYLD_LIBRARY_PATH="$root/lib" "$root/bin/ldapsearch" -VV

%files
%defattr(-,root,wheel,-)
%{_libdir}/libldap.2.dylib
%{_libdir}/liblber.2.dylib
%dir %{_sysconfdir}/openldap
%config(noreplace) %{_sysconfdir}/openldap/ldap.conf
%{_sysconfdir}/openldap/ldap.conf.default
%{_mandir}/man5/ldap.conf.5*
%{_mandir}/man5/ldif.5*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/*
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/*

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/lber*.h
%{_includedir}/ldap*.h
%{_includedir}/ldif.h
%{_includedir}/openldap.h
%{_libdir}/libldap.dylib
%{_libdir}/libldap.a
%{_libdir}/liblber.dylib
%{_libdir}/liblber.a
%{_libdir}/pkgconfig/ldap.pc
%{_libdir}/pkgconfig/lber.pc
%{_mandir}/man3/*

%files tools
%defattr(-,root,wheel,-)
%{_bindir}/ldap*
%{_mandir}/man1/ldap*.1*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
