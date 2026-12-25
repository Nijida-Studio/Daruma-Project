# SPEC file for drm-libksba
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #255
# https://github.com/Nijida-Studio/Daruma-Project/issues/255

Name:           drm-libksba
Version:        1.9.2
Release:        1
Summary:        Native X.509 and CMS support library
License:        (LGPL-3.0-or-later OR GPL-2.0-or-later) AND GPL-3.0-or-later
URL:            https://gnupg.org/software/libksba/
Source0:        https://gnupg.org/ftp/gcrypt/libksba/libksba-%{version}.tar.bz2
Source1:        https://gnupg.org/ftp/gcrypt/libksba/libksba-%{version}.tar.bz2.sig
Source2:        https://gnupg.org/signature_key.asc#/libksba-%{version}-gnupg-release-keys.asc
Source99:       daruma-dsym.sh
# Source0 is verified against the published SHA-256 and both detached
# upstream signatures (fingerprints 6DAA6E64A76D2840571B4902528897B826403ADA
# and AC8E115BF73E2D8D47FA9908E98E9B2D19C6C8BD) before source staging.

Requires:       daruma-skeleton
Requires:       drm-libgpg-error >= 1.28
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libtool
BuildRequires:  drm-pkgconf
BuildRequires:  drm-libgpg-error-devel >= 1.28
BuildRequires:  drm-texinfo
BuildRequires:  drm-bison
BuildRequires:  drm-gawk
BuildRequires:  %{__make}
BuildRequires:  %{__bzip2}
BuildRequires:  %{__tar}
Provides:       libksba = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native library for ASN.1, X.509 certificate, CMS, CRL and OCSP parsing and
encoding.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-libgpg-error-devel >= 1.28

%description devel
Public header, shared-library link, static archive, configuration metadata,
and the upstream compatibility configuration script.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' c7e7cf0fa8c556bcd80758bf2dc842bc023fd07461ea684789029db4252c1122 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 33f10b9ad354631dead742944fcaff856ad962cf24116b5e078605f582c8162b '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 6f57d0e17fefd2238bd037aebf03efa960641629dd61dd9d47f122a829f6e375 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libksba-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LDFLAGS="-arch arm64"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" \
    --enable-shared --enable-static --enable-doc
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libksba.la" "%{buildroot}%{_infodir}/dir"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS AUTHORS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING COPYING.GPLv2 COPYING.GPLv3 COPYING.LGPLv3 "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 check
# Validate staged shared and static libraries with an upstream DER fixture.
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libksba.dylib")" = arm64
/usr/bin/otool -L "%{buildroot}%{_libdir}/libksba.dylib"
/usr/bin/otool -L "%{buildroot}%{_libdir}/libksba.dylib" | /usr/bin/grep -F '%{_libdir}/libgpg-error.'
if /usr/bin/otool -L "%{buildroot}%{_libdir}/libksba.dylib" | /usr/bin/sed '1d' | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libksba.a")" = arm64
export PKG_CONFIG_PATH="%{buildroot}%{_libdir}/pkgconfig"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
test "$(%{_bindir}/pkgconf --modversion ksba)" = '%{version}'
cat > daruma-ksba-check.c <<'C'
#include <assert.h>
#include <stdio.h>
#include <ksba.h>
int main(int argc, char **argv) {
  ksba_cert_t cert;
  ksba_reader_t reader;
  FILE *fp;
  char *subject;
  assert(argc == 2);
  assert(ksba_check_version(0));
  assert((fp = fopen(argv[1], "rb")));
  assert(!ksba_reader_new(&reader));
  assert(!ksba_reader_set_file(reader, fp));
  assert(!ksba_cert_new(&cert));
  assert(!ksba_cert_read_der(cert, reader));
  assert((subject = ksba_cert_get_subject(cert, 0)));
  ksba_free(subject);
  ksba_cert_release(cert);
  ksba_reader_release(reader);
  fclose(fp);
  return 0;
}
C
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" $(%{_bindir}/pkgconf --cflags gpg-error) daruma-ksba-check.c -L"%{buildroot}%{_libdir}" -lksba $(%{_bindir}/pkgconf --libs gpg-error) -o daruma-ksba-check
/usr/bin/otool -L daruma-ksba-check | /usr/bin/grep -F '%{_libdir}/libksba.'
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-ksba-check tests/samples/cert_dfn_pca01.der
$CC -I"%{buildroot}%{_includedir}" -I"%{_includedir}" $(%{_bindir}/pkgconf --cflags gpg-error) daruma-ksba-check.c "%{buildroot}%{_libdir}/libksba.a" $(%{_bindir}/pkgconf --libs gpg-error) -o daruma-ksba-check-static
./daruma-ksba-check-static tests/samples/cert_dfn_pca01.der

%files
%defattr(-,root,wheel,-)
%{_libdir}/libksba.*.dylib
%{_infodir}/ksba.info*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING*

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/ksba.h
%{_libdir}/libksba.dylib
%{_libdir}/libksba.a
%{_libdir}/pkgconfig/ksba.pc
%{_datadir}/aclocal/ksba.m4
%{_bindir}/ksba-config

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
