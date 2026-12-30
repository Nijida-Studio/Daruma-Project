# SPEC file for drm-libgpg-error
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #250
# https://github.com/Nijida-Studio/Daruma-Project/issues/250
# Static development metadata follow-up: #256

Name:           drm-libgpg-error
Version:        1.62
Release:        2
Summary:        Native GnuPG runtime and error code library
License:        LGPL-2.1-or-later AND GPL-3.0-or-later
URL:            https://gnupg.org/related_software/libgpg-error/
Source0:        https://gnupg.org/ftp/gcrypt/libgpg-error/libgpg-error-%{version}.tar.bz2
# Published SHA256 plus two validated detached signatures, verified before staging.
# Werner Koch 6DAA6E64A76D2840571B4902528897B826403ADA
# Niibe Yutaka AC8E115BF73E2D8D47FA9908E98E9B2D19C6C8BD
Source1:        https://gnupg.org/ftp/gcrypt/libgpg-error/libgpg-error-%{version}.tar.bz2.sig
Source2:        https://gnupg.org/signature_key.asc#/libgpg-error-%{version}-gnupg-release-keys.asc
Source99:       daruma-dsym.sh

Requires:       daruma-skeleton
Requires:       drm-gettext
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-readline-devel
BuildRequires:  drm-ncurses-devel
BuildRequires:  drm-gawk
BuildRequires:  drm-libtool
BuildRequires:  drm-texinfo
BuildRequires:  drm-pkgconf
BuildRequires:  drm-bzip2
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       libgpg-error = %{version}-%{release}
Provides:       gpgrt = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Common error values, extended streams, runtime functions, threading and
other shared functionality used by GnuPG components.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-gettext-devel
Requires:       drm-libiconv-devel

%description devel
Public C headers, static library, shared-library link, build metadata,
configuration tools, documentation converter and Common Lisp definitions.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' d83366a8b18ed79fcd8225bf5711bf7091edde40728b6a490b8ad0a7c012efd7 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 6a1e96babef0c7a78a016246d9fcd8c4e2f25919202b587cb80aece60e09ba06 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 6f57d0e17fefd2238bd037aebf03efa960641629dd61dd9d47f122a829f6e375 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libgpg-error-%{version}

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
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
./configure --prefix="%{_prefix}" --bindir="%{_bindir}" --libdir="%{_libdir}" \
    --includedir="%{_includedir}" --datadir="%{_datadir}" --mandir="%{_mandir}" \
    --infodir="%{_datadir}/info" --sysconfdir="%{_sysconfdir}" \
    --enable-shared --enable-static --enable-threads=posix --enable-nls \
    --with-libintl-prefix="%{_prefix}" --with-libiconv-prefix="%{_prefix}" \
    --with-readline="%{_prefix}" --enable-install-gpg-error-config
# The native NLS-enabled Darwin archive needs the dependencies that configure
# detected for its shared library; libintl does not publish a .pc file.
# Publish these as private flags only. The framework options are single driver
# arguments: gpgrt-config otherwise deduplicates separate -framework tokens.
grep -E '^LIBINTL = .*(-lintl|libintl)' src/Makefile
grep -E '^LIBINTL = .*CoreFoundation' src/Makefile
grep -E '^LIBINTL = .*CoreServices' src/Makefile
grep -Fx 'Libs.private: ' src/gpg-error.pc
/usr/bin/sed -i '' 's|^Libs.private: $|Libs.private: -lintl -liconv -Wl,-framework,CoreFoundation -Wl,-framework,CoreServices|' src/gpg-error.pc
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libgpg-error.la" "%{buildroot}%{_datadir}/info/dir"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS AUTHORS THANKS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING COPYING.LIB "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
# Tests never invoke OpenPGP, but keep their environment separate regardless.
export GNUPGHOME="$PWD/daruma-check-gpg"
mkdir -m 0700 "$GNUPGHOME"
# Automake uses the original serial harness; no test-suite.log is generated.
%{__make} -j1 check > daruma-upstream-check.log 2>&1 || { cat daruma-upstream-check.log; exit 1; }
cat daruma-upstream-check.log
for test in gpg-error-config-test.sh t-version t-strerror t-syserror t-lock t-printf t-poll t-b64 t-argparse t-logging t-stringutils t-malloc t-spawn t-strlist t-name-value; do
    grep -Fx "PASS: $test" daruma-upstream-check.log
 done
# Upstream only schedules t-lock-single-posix for supported lock optimization
# (sys/single_threaded.h or GNU host). Darwin's normal POSIX lock suite runs.
if grep -E '^FAIL:|^SKIP:|^ERROR:' daruma-upstream-check.log; then exit 1; fi
# Validate the actual staged runtime, NLS, static and dynamic development interface.
for binary in "%{buildroot}%{_bindir}/gpg-error" "%{buildroot}%{_bindir}/yat2m" "%{buildroot}%{_libdir}/"libgpg-error*.dylib; do
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    /usr/bin/otool -L "$binary"
    if /usr/bin/otool -L "$binary" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
done
/usr/bin/otool -L "%{buildroot}%{_libdir}/libgpg-error.dylib" | grep -F '%{_libdir}/libintl.'
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libgpg-error.a")" = arm64
export DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}"
"%{buildroot}%{_bindir}/gpg-error" --version
"%{buildroot}%{_bindir}/gpg-error" GPG_ERR_GENERAL | grep -F GPG_ERR_GENERAL
unset DYLD_LIBRARY_PATH
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig"
export PKG_CONFIG_SYSROOT_DIR="%{buildroot}"
test "$(%{_bindir}/pkgconf --modversion gpg-error)" = '%{version}'
test "$("%{buildroot}%{_bindir}/gpgrt-config" --libdir="%{buildroot}%{_libdir}" gpg-error --version)" = '%{version}'
cat > daruma-gpgrt-check.c <<'C'
#include <assert.h>
#include <errno.h>
#include <string.h>
#include <gpg-error.h>
int main(void) {
  GPGRT_LOCK_DEFINE(lock);
  gpg_error_t err = gpg_err_make(GPG_ERR_SOURCE_USER_1, GPG_ERR_GENERAL);
  assert(gpg_err_code(err) == GPG_ERR_GENERAL);
  assert(gpg_err_source(err) == GPG_ERR_SOURCE_USER_1);
  assert(gpg_error_check_version("1.62") != 0);
  assert(gpg_err_code_to_errno(gpg_err_code_from_errno(EINVAL)) == EINVAL);
  assert(strlen(gpg_strerror(err)) != 0);
  assert(!gpgrt_lock_lock(&lock));
  assert(!gpgrt_lock_unlock(&lock));
  assert(!gpgrt_lock_destroy(&lock));
  return 0;
}
C
# Read the candidate metadata without a sysroot: the dependencies are native
# libraries in the installed Daruma prefix. Explicitly prepend the staged
# include/library paths, and select the staged archive for static consumers.
# No manually supplied dependency flags may hide incomplete metadata.
unset PKG_CONFIG_SYSROOT_DIR
pc="%{_bindir}/pkgconf"
gpgrt="%{buildroot}%{_bindir}/gpgrt-config"
for provider in pkgconf gpgrt-config; do
    if test "$provider" = pkgconf; then
        cflags="$($pc --cflags gpg-error)"
        shared="$($pc --libs gpg-error)"
        static="$($pc --static --libs gpg-error)"
    else
        cflags="$("$gpgrt" --libdir="%{buildroot}%{_libdir}" gpg-error --cflags)"
        shared="$("$gpgrt" --libdir="%{buildroot}%{_libdir}" gpg-error --libs)"
        static="$("$gpgrt" --libdir="%{buildroot}%{_libdir}" gpg-error --static --libs)"
    fi
    printf '%%s shared: %%s\n%%s static: %%s\n' "$provider" "$shared" "$provider" "$static"
    test "$shared" = '-L%{_libdir} -lgpg-error' || test "$shared" = '-lgpg-error'
    for flag in -lgpg-error -lintl -liconv -Wl,-framework,CoreFoundation -Wl,-framework,CoreServices; do
        echo " $static " | grep -F -- " $flag "
    done
    $CC -I"%{buildroot}%{_includedir}" $cflags daruma-gpgrt-check.c -L"%{buildroot}%{_libdir}" $shared -o "daruma-gpgrt-$provider-shared"
    /usr/bin/otool -L "daruma-gpgrt-$provider-shared" | grep -F '%{_libdir}/libgpg-error.'
    DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" "./daruma-gpgrt-$provider-shared"
    set --
    for arg in $static; do
        if test "$arg" = -lgpg-error; then
            arg="%{buildroot}%{_libdir}/libgpg-error.a"
        fi
        set -- "$@" "$arg"
    done
    $CC -I"%{buildroot}%{_includedir}" $cflags daruma-gpgrt-check.c "$@" -o "daruma-gpgrt-$provider-static"
    if /usr/bin/otool -L "daruma-gpgrt-$provider-static" | grep -F 'libgpg-error.'; then exit 1; fi
    /usr/bin/otool -L "daruma-gpgrt-$provider-static" | grep -F '%{_libdir}/libintl.'
    test "$(/usr/bin/lipo -archs "daruma-gpgrt-$provider-static")" = arm64
    "./daruma-gpgrt-$provider-static"
    echo "PASS: Daruma $provider shared and static archive consumers"
done

%files
%defattr(-,root,wheel,-)
%{_bindir}/gpg-error
%{_libdir}/libgpg-error.[0-9]*.dylib
%{_datadir}/locale/*/LC_MESSAGES/libgpg-error.mo
%{_datadir}/info/gpgrt.info*
%dir %{_datadir}/libgpg-error
%{_datadir}/libgpg-error/errorref.txt
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%doc %{_defaultdocdir}/packages/%{name}/THANKS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
%license %{_defaultlicensedir}/%{name}/COPYING.LIB

%files devel
%defattr(-,root,wheel,-)
%{_bindir}/gpgrt-config
%{_bindir}/gpg-error-config
%{_bindir}/yat2m
%{_includedir}/gpg-error.h
%{_includedir}/gpgrt.h
%{_libdir}/libgpg-error.dylib
%{_libdir}/libgpg-error.a
%{_libdir}/pkgconfig/gpg-error.pc
%{_datadir}/aclocal/gpg-error.m4
%{_datadir}/aclocal/gpgrt.m4
%{_datadir}/common-lisp/source/gpg-error/
%{_mandir}/man1/gpgrt-config.1*
%{_mandir}/man1/gpg-error-config.1*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
