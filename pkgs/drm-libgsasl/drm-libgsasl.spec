# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Tasks: #295, #309
Name:           drm-libgsasl
Version:        2.2.5
Release:        2
Summary:        Native GNU Simple Authentication and Security Layer library
License:        LGPL-2.1-or-later AND GPL-3.0-or-later AND GFDL-1.3-or-later
URL:            https://www.gnu.org/software/gsasl/
Source0:        https://ftp.gnu.org/gnu/gsasl/gsasl-%{version}.tar.gz
Source1:        https://ftp.gnu.org/gnu/gsasl/gsasl-%{version}.tar.gz.sig
Source2:        gsasl-%{version}-release-key.asc
Source99:       daruma-dsym.sh
# Official renewed Simon Josefsson key; primary B1D2BD1375BECB784CF4F8C4D73CF638C53C06BE
Requires:       daruma-skeleton
Requires:       drm-libidn
Requires:       drm-libntlm
Requires:       drm-libgcrypt
Requires:       drm-libgpg-error
Requires:       drm-gettext
Requires:       drm-libiconv
Requires:       drm-readline
Requires:       drm-krb5
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libidn-devel
BuildRequires:  drm-libntlm-devel
BuildRequires:  drm-libgcrypt-devel
BuildRequires:  drm-libgpg-error-devel
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-readline-devel
BuildRequires:  drm-krb5-devel
BuildRequires:  drm-pkgconf
BuildRequires:  drm-libtool
BuildRequires:  drm-texinfo
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       libgsasl = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native GNU SASL library and command-line utility, with native Libidn, Libntlm,
Libgcrypt and native MIT Kerberos GSSAPI. Optional command-line STARTTLS support
requires GnuTLS and is tracked separately in #296 and #297.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-libidn-devel
Requires:       drm-libntlm-devel
Requires:       drm-libgcrypt-devel
Requires:       drm-libgpg-error-devel
Requires:       drm-gettext-devel
Requires:       drm-libiconv-devel
Requires:       drm-krb5-devel
%description devel
Public headers, static library, shared-library development link, C API
manual pages and pkg-config metadata.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and sources from the same build.

%prep
printf '%%s  %%s\n' df945124890583b92d7d3b9703f2cfa9a7ee6c48118352a4009b5165f6216dbe '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' b433be1cffa6fb05e2a1cd28d9a786cfa682d9138208e79e92147304d75e78c9 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 5b709954ed0d1f2a34b020412b0c1537fc76ea84420017086f3d2c84aced4c8c '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n gsasl-%{version}
# Advertise the actual configure-derived static link dependencies as well.
/usr/bin/sed -i '' 's/^Libs.private: @LTLIBGCRYPT@ @LTLIBIDN@ @LTLIBNTLM@$/Libs.private: @LTLIBGCRYPT@ @LTLIBIDN@ @LTLIBNTLM@ @LTLIBINTL@ @LTLIBICONV@ @GSS_LIBS@/' lib/libgsasl.pc.in

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir}"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
unset KRB5_CONFIG
test "$(command -v krb5-config)" = "%{_bindir}/krb5-config"
# All SASL mechanisms retain native implementation. CLI STARTTLS is deferred.
./configure --prefix="%{_prefix}" --bindir="%{_bindir}" --libdir="%{_libdir}" --includedir="%{_includedir}" --mandir="%{_mandir}" \
  --enable-shared --enable-static --enable-nls --disable-rpath --with-libidn-prefix="%{_prefix}" --with-libntlm-prefix="%{_prefix}" \
  --with-gssapi-impl=mit --with-libgcrypt --with-libgcrypt-prefix="%{_prefix}" --with-libintl-prefix="%{_prefix}" --without-gnutls
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libgsasl.la" "%{buildroot}%{_datadir}/info/dir"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS AUTHORS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING COPYING.LESSER doc/fdl-1.3.texi "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset IMAP4D GSASL GNUGSS
# Restrict incidental Kerberos configuration to the build directory.
export KRB5_CONFIG="$PWD/daruma-krb5.conf" KRB5CCNAME="FILE:$PWD/daruma-krb5.ccache"
export KRB5_KTNAME="FILE:$PWD/daruma-krb5.keytab" KRB5_CLIENT_KTNAME="FILE:$PWD/daruma-krb5-client.keytab"
: > "$KRB5_CONFIG"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
# Preserve each original local test. Four server-based integration scripts
# require an isolated guest and are tracked in #297, not counted here.
%{__make} -C tests -j1 check TESTS='threadsafety.sh gsasl-scram-pbkdf2.sh version external cram-md5 digest-md5 md5file name errors suggest simple crypto scram scramplus symbols readnz gssapi gs2-krb5 saml20 openid20 scram-sha256 scram-simple scram-nopasswd scram-nopasswd2 startcb scram-incremental scram-exporter getsubopt-digestmd5 securid' > daruma-upstream-check.log 2>&1 || { cat daruma-upstream-check.log; exit 1; }
cat daruma-upstream-check.log
for f in "%{buildroot}%{_libdir}/libgsasl.18.dylib" "%{buildroot}%{_bindir}/gsasl"; do
 test "$(/usr/bin/lipo -archs "$f")" = arm64
 /usr/bin/otool -L "$f"
 if /usr/bin/otool -L "$f" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
done
for dep in libidn libntlm libgcrypt libgpg-error libintl; do
 /usr/bin/otool -L "%{buildroot}%{_libdir}/libgsasl.18.dylib" | grep -F "%{_libdir}/$dep."
done
# libintl can transitively load SDK security frameworks; check the direct
# dependency and Mach-O two-level GSS symbol bindings, not the dyld image list.
lib="%{buildroot}%{_libdir}/libgsasl.18.dylib"
/usr/bin/otool -L "$lib" | grep -F "%{_libdir}/libgssapi_krb5."
if /usr/bin/otool -L "$lib" | grep -Eq '/System/Library/Frameworks/(GSS|Kerberos)\.framework/'; then exit 1; fi
/usr/bin/otool -hv "$lib" | grep -w TWOLEVEL
/usr/bin/nm -m -u "$lib" | grep -E 'external _+([gG][sS][sS])_' > daruma-gss-imports.log
cat daruma-gss-imports.log
test -s daruma-gss-imports.log
if grep -v '(from libgssapi_krb5)' daruma-gss-imports.log; then exit 1; fi

export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig:%{_libdir}/pkgconfig"
test "$(pkgconf --modversion libgsasl)" = '%{version}'
cat > daruma-check.c <<'C'
#include <assert.h>
#include <gsasl.h>
int main(void) { Gsasl *ctx=0; assert(gsasl_check_version("2.2.5")); assert(gsasl_init(&ctx)==GSASL_OK); assert(gsasl_client_support_p(ctx,"SCRAM-SHA-256")); assert(gsasl_client_support_p(ctx,"GSSAPI")); assert(gsasl_server_support_p(ctx,"GSSAPI")); assert(gsasl_client_support_p(ctx,"GS2-KRB5")); assert(gsasl_server_support_p(ctx,"GS2-KRB5")); gsasl_done(ctx); return 0; }
C
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-check.c -L"%{buildroot}%{_libdir}" -lgsasl -o daruma-check
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-check
flags="$(pkgconf --static --libs libgsasl)"
printf '%%s\n' "$flags"
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" daruma-check.c "%{buildroot}%{_libdir}/libgsasl.a" $(printf '%%s\n' "$flags" | /usr/bin/sed 's/-lgsasl//g') -o daruma-check-static
./daruma-check-static

%files
%defattr(-,root,wheel,-)
%{_bindir}/gsasl
%{_libdir}/libgsasl.[0-9]*.dylib
%{_mandir}/man1/gsasl.1*
%{_datadir}/info/gsasl.info*
%{_datadir}/locale/*/LC_MESSAGES/gsasl.mo
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
%license %{_defaultlicensedir}/%{name}/COPYING.LESSER
%license %{_defaultlicensedir}/%{name}/fdl-1.3.texi

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/gsasl*.h
%{_libdir}/libgsasl.dylib
%{_libdir}/libgsasl.a
%{_libdir}/pkgconfig/libgsasl.pc
%{_mandir}/man3/gsasl*.3*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
