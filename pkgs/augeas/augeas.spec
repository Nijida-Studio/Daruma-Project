# SPEC file for augeas
# Daruma — a Nijida Studio project
# Copyright (c) 2027 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #374
# https://github.com/Nijida-Studio/Daruma-Project/issues/374
Name:           augeas
Version:        1.15.0
Release:        4
Summary:        Native Augeas configuration editing library and tools
License:        LGPL-2.1-or-later
URL:            https://augeas.net/
Source0:        https://github.com/hercules-team/augeas/releases/download/release-%{version}/augeas-%{version}.tar.gz
# Official release asset SHA-256 from the GitHub release API. Annotated
# release tag 0d449f46472648649d5ef0d73265a39565372db5 is verified by GitHub.
# Tagged commit: fe8af55366b67c6795bb86ba97dbdefda09593a6.
Source99:       daruma-dsym.sh
# gnulib 8ebd5a9aa7e24dce4ac2fd4f5074b43b00759d54, release configure + C implementation
Patch0:         augeas-1.15.0-gnulib-darwin-nl-langinfo.patch
BuildRequires:  /usr/local/bin/patch
Requires:       daruma-skeleton
# Mach-O binaries use @rpath/libgcc_s.1.1.dylib from the GCC 16 runtime.
Requires:       drm-gcc >= 16.2.0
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
Provides:       drm-augeas = %{version}-%{release}
Obsoletes:      drm-augeas < %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native library and command-line tools for editing structured configuration
files while retaining their formatting, using the upstream Augeas lenses.
Includes libaugeas, libfa, augtool, augparse, augmatch and augprint.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-libxml2-devel
Provides:       drm-augeas-devel = %{version}-%{release}
Obsoletes:      drm-augeas-devel < %{version}-%{release}
%description devel
Public headers, shared library linker names and pkg-config data.

%package debug
Summary:        Mach-O symbols for %{name}
Requires:       %{name} = %{version}-%{release}
Provides:       drm-augeas-debug = %{version}-%{release}
Obsoletes:      drm-augeas-debug < %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles from the same build of %{name}.

%package static-devel
Summary:        Static archives for libaugeas and libfa
Requires:       %{name}-devel = %{version}-%{release}
%description static-devel
The two native archives for linking with the Daruma XML library.

%package debugsrc
Summary:        Patched and generated sources for Augeas debugging
Requires:       %{name}-debug = %{version}-%{release}
AutoReqProv:    no
%description debugsrc
Source files matching the debug paths embedded in the dSYM bundles.

%package doc
Summary:        Upstream Augeas documentation and credits
Requires:       %{name} = %{version}-%{release}
%description doc
Upstream README, release notes and credits.

%prep
printf '%%s  %%s\n' 95b2b5c4c10c964024c694d6349024e8033dcfa1aaba88884ea09394908d30ff '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n augeas-%{version}
printf '%%s  %%s\n' 4b40d1dee02e7ae6c64e60eb8f55c2298bc6a040eb9148ddd5a330001ecda640 '%{PATCH0}' | /usr/bin/shasum -a 256 -c -
/usr/local/bin/patch -p1 -F 0 < '%{PATCH0}'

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
grep -Fx '#define NL_LANGINFO_MTSAFE 0' config.h
grep -Fx '#define REPLACE_NL_LANGINFO 1' config.h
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
$CC -I"%{buildroot}%{_includedir}" $(%{_bindir}/pkgconf --cflags augeas) daruma-augeas-check.c -L"%{buildroot}%{_libdir}" $(%{_bindir}/pkgconf --libs augeas) -o daruma-augeas-check
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-augeas-check "$PWD/daruma-api-root" "$LENSES"
grep -F daruma.example "$PWD/daruma-api-root/etc/hosts"
mkdir -p "$PWD/daruma-static-root/etc"
printf '127.0.0.1 localhost\n' > "$PWD/daruma-static-root/etc/hosts"
$CC -I"%{buildroot}%{_includedir}" $(%{_bindir}/pkgconf --cflags augeas) daruma-augeas-check.c "%{buildroot}%{_libdir}/libaugeas.a" "%{buildroot}%{_libdir}/libfa.a" $(%{_bindir}/pkgconf --libs libxml-2.0) -o daruma-static-check
./daruma-static-check "$PWD/daruma-static-root" "$LENSES"
grep -F daruma.example "$PWD/daruma-static-root/etc/hosts"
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
%{_libdir}/libaugeas.0.dylib
%{_libdir}/libfa.1.dylib
%dir %{_datadir}/augeas
%dir %{_datadir}/augeas/lenses
%dir %{_datadir}/augeas/lenses/dist
# Complete shipped runtime lens set after removing the separate test tree.
%{_datadir}/augeas/lenses/dist/*.aug
%{_datadir}/bash-completion/completions/augtool
%{_datadir}/bash-completion/completions/augmatch
%{_datadir}/bash-completion/completions/augprint
%{_datadir}/vim/vimfiles/ftdetect/augeas.vim
%{_datadir}/vim/vimfiles/syntax/augeas.vim
%{_mandir}/man1/augtool.1*
%{_mandir}/man1/augparse.1*
%{_mandir}/man1/augmatch.1*
%{_mandir}/man1/augprint.1*
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/augeas.h
%{_includedir}/fa.h
%{_libdir}/libaugeas.dylib
%{_libdir}/libfa.dylib
%{_libdir}/pkgconfig/augeas.pc

%files static-devel
%defattr(-,root,wheel,-)
%{_libdir}/libaugeas.a
%{_libdir}/libfa.a

%files debug
%defattr(-,root,wheel,-)
%dir %{debug_path}
%{debug_path}/symbols/

%files debugsrc
%defattr(-,root,wheel,-)
%{debug_path}/source/

%files doc
%defattr(-,root,wheel,-)
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/README
