# SPEC file for drm-augeas
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #374
# https://github.com/Nijida-Studio/Daruma-Project/issues/374
Name:           drm-augeas
Version:        1.15.0
Release:        1
Summary:        Native Augeas configuration editing library and tools
License:        LGPL-2.1-or-later
URL:            https://augeas.net/
Source0:        https://github.com/hercules-team/augeas/releases/download/release-%{version}/augeas-%{version}.tar.gz
# Official release asset SHA-256 from the GitHub release API. Annotated
# release tag 0d449f46472648649d5ef0d73265a39565372db5 is verified by GitHub.
# Tagged commit: fe8af55366b67c6795bb86ba97dbdefda09593a6.
Source99:       daruma-dsym.sh
Requires:       daruma-skeleton
Requires:       drm-libxml2
Requires:       drm-readline
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libxml2-devel
BuildRequires:  drm-readline-devel
BuildRequires:  drm-bison
BuildRequires:  drm-flex
BuildRequires:  drm-gettext
BuildRequires:  drm-perl
BuildRequires:  drm-libtool
BuildRequires:  drm-pkgconf
BuildRequires:  drm-bash
BuildRequires:  drm-coreutils
BuildRequires:  drm-findutils
BuildRequires:  drm-diffutils
BuildRequires:  drm-grep
BuildRequires:  drm-sed
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}
Provides:       augeas = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native library and command-line tools for editing structured configuration
files while retaining their formatting, using the upstream Augeas lenses.
Includes libaugeas, libfa, augtool, augparse, augmatch and augprint.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-libxml2-devel
%description devel
Public headers, static libraries, shared library linker names and pkg-config data.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' 95b2b5c4c10c964024c694d6349024e8033dcfa1aaba88884ea09394908d30ff '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n augeas-%{version}

%build
export PATH="%{_bindir}:/opt/daruma.opt/perl/bin:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir}"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" --mandir="%{_mandir}" --enable-shared --enable-static --enable-gnulib-tests
%{__make} -j1

%install
export PATH="%{_bindir}:/opt/daruma.opt/perl/bin:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libaugeas.la" "%{buildroot}%{_libdir}/libfa.la"
# Test lenses are shipped in source/SRPM and run unchanged, not runtime assets.
rm -rf "%{buildroot}%{_datadir}/augeas/lenses/dist/tests"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 AUTHORS NEWS README "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/opt/daruma.opt/perl/bin:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
# Original upstream suite including bundled gnulib tests; Linux-only mount
# cases skip on Darwin by their own platform guards.
%{__make} -j1 check
for report in gnulib/tests/test-suite.log tests/test-suite.log; do test -f "$report" && cat "$report"; done

# Verify actual staged RPM payloads, native ABI, and ordinary C API and tools.
for binary in "%{buildroot}%{_libdir}/"libaugeas*.dylib "%{buildroot}%{_libdir}/"libfa*.dylib "%{buildroot}%{_bindir}/"augtool "%{buildroot}%{_bindir}/"augparse "%{buildroot}%{_bindir}/"augmatch "%{buildroot}%{_bindir}/"augprint "%{buildroot}%{_bindir}/"fadot; do
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    /usr/bin/otool -L "$binary"
    if /usr/bin/otool -L "$binary" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
done
for binary in "%{buildroot}%{_libdir}/libaugeas.a" "%{buildroot}%{_libdir}/libfa.a"; do test "$(/usr/bin/lipo -archs "$binary")" = arm64; done
export PKG_CONFIG_PATH="%{buildroot}%{_libdir}/pkgconfig"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
test "$(%{_bindir}/pkgconf --modversion augeas)" = '%{version}'
cat > daruma-augeas-check.c <<'C'
#include <assert.h>
#include <string.h>
#include <augeas.h>
int main(int argc, char **argv) {
  const char *value = 0;
  assert(argc == 3);
  augeas *a = aug_init(argv[1], argv[2], AUG_NO_STDINC);
  assert(a != 0);
  assert(aug_get(a, "/files/etc/hosts/1/canonical", &value) == 1);
  assert(strcmp(value, "localhost") == 0);
  assert(aug_set(a, "/files/etc/hosts/1/alias", "daruma.example") == 0);
  assert(aug_save(a) == 0);
  aug_close(a);
  return 0;
}
C
mkdir -p "$PWD/daruma-api-root/etc" "$PWD/daruma-cli-root/etc"
printf '127.0.0.1 localhost\n' > "$PWD/daruma-api-root/etc/hosts"
printf '127.0.0.1 localhost\n' > "$PWD/daruma-cli-root/etc/hosts"
LENSES="%{buildroot}%{_datadir}/augeas/lenses/dist"
$CC -I"%{buildroot}%{_includedir}" daruma-augeas-check.c -L"%{buildroot}%{_libdir}" $(%{_bindir}/pkgconf --libs augeas) -o daruma-augeas-check
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-augeas-check "$PWD/daruma-api-root" "$LENSES"
grep -F daruma.example "$PWD/daruma-api-root/etc/hosts"
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" "%{buildroot}%{_bindir}/augtool" --nostdinc -I "$LENSES" -r "$PWD/daruma-cli-root" <<'AUG'
set /files/etc/hosts/1/alias daruma.cli
save
AUG
grep -F daruma.cli "$PWD/daruma-cli-root/etc/hosts"

%files
%defattr(-,root,wheel,-)
%{_bindir}/augtool
%{_bindir}/augparse
%{_bindir}/augmatch
%{_bindir}/augprint
%{_bindir}/fadot
%{_libdir}/libaugeas.*.dylib
%{_libdir}/libfa.*.dylib
%{_datadir}/augeas
%{_datadir}/bash-completion/completions/augtool
%{_datadir}/bash-completion/completions/augmatch
%{_datadir}/bash-completion/completions/augprint
%{_datadir}/vim/vimfiles/ftdetect/augeas.vim
%{_datadir}/vim/vimfiles/syntax/augeas.vim
%{_mandir}/man1/augtool.1*
%{_mandir}/man1/augparse.1*
%{_mandir}/man1/augmatch.1*
%{_mandir}/man1/augprint.1*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/README
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/augeas.h
%{_includedir}/fa.h
%{_libdir}/libaugeas.dylib
%{_libdir}/libfa.dylib
%{_libdir}/libaugeas.a
%{_libdir}/libfa.a
%{_libdir}/pkgconfig/augeas.pc

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
