# Daruma — a Nijida Studio project
# Copyright (c) 2027 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Package Epic: https://github.com/Nijida-Studio/Daruma-Project/issues/401
# Stage 6 catalog Item: https://github.com/Nijida-Studio/Daruma-Project/issues/402
# Default-language Item: https://github.com/Nijida-Studio/Daruma-Project/issues/431
# Default-language Work task: https://github.com/Nijida-Studio/Daruma-Project/issues/432
# SPEC and build Work task: https://github.com/Nijida-Studio/Daruma-Project/issues/403
# Patch documentation: https://github.com/Nijida-Studio/Daruma-Project/issues/412
# Previous bootstrap: https://github.com/Nijida-Studio/Daruma-Project/issues/98 https://github.com/Nijida-Studio/Daruma-Project/issues/104 https://github.com/Nijida-Studio/Daruma-Project/issues/15
# Preserve drm-popt 1.19-4 history.
Name:           popt
Version:        1.19
Release:        6
Summary:        Command-line option parsing library
License:        MIT
URL:            https://github.com/rpm-software-management/popt
Source0:        https://ftp.osuosl.org/pub/rpm/popt/releases/popt-1.x/popt-%{version}.tar.gz
# Source0 SHA256: c25a4838fc8e4c1c8aacb8bd620edb3084a3d63bf8987fdad3ca2758c63240f9
Patch0:         popt-1.19-pkgconfig-libiconv.patch
# Patch0 SHA256: bab2e77d43eb69218120dbbb2d0cfdc4e407506c4680de7be554b856b730378d
Patch1:         popt-1.19-pkgconfig-libintl.patch
# Patch1 SHA256: 6a3b554034032b14b3603927b0d81e8becc6f8473bc6a299c4f74d11ed5c4683
Source99:       daruma-popt-debug.sh
# Source99 SHA256: d1c367fe2ac378e8c516628078e9c6336d8cd4b9c59bd8df26e76124cbebee28
Requires:       daruma-skeleton
Requires:       drm-libiconv
Requires:       drm-gettext
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-gettext
BuildRequires:  drm-pkgconf
BuildRequires:  drm-patch
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}
# Retain the old provider name during the Stage 6 transition (installed RPM6 requires it).
Provides:       drm-popt = %{version}-%{release}
Provides:       libpopt = %{version}-%{release}
Obsoletes:      drm-popt < %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Popt is a command-line option parsing library for native Apple Silicon macOS.
This package supplies the shared library, license and default Daruma languages:
English (source-language fallback), German and Japanese. Header, linker and
pkg-config files, static archive, documentation, additional translations, and
matching Darwin debug information are packaged independently.

%package devel
Summary:        Development headers, linker and pkg-config files for popt
Requires:       %{name} = %{version}-%{release}
%description devel
Development interface for native software linking to the shared Popt library.

%package static-devel
Summary:        Popt static archive and its development dependencies
Requires:       %{name}-devel = %{version}-%{release}
Requires:       drm-libiconv-devel
Requires:       drm-gettext-devel
%description static-devel
The native Popt static archive. Static Popt linking is supported with the
existing native shared libiconv and libintl development providers; no wholly
static dependency closure or macOS executable is promised.

%package debug
Summary:        Matching Darwin debug symbols for popt
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
The dSYM bundle corresponding to the packaged native Popt dynamic library.

%package debugsrc
Summary:        Exact corresponding Popt compiled source files
Requires:       %{name}-debug = %{version}-%{release}
AutoReqProv:    no
%description debugsrc
Compiled and included Popt source and matching generated configuration,
installed at the debug path embedded in the dSYM.

%package doc
Summary:        Upstream Popt documentation
Requires:       %{name} = %{version}-%{release}
%description doc
The upstream README, credits and original Popt PDF manual.

%package lang
Summary:        Popt message translations
Requires:       %{name} = %{version}-%{release}
%description lang
Additional upstream gettext message catalogs beyond the default Daruma languages.

%prep
printf '%%s  %%s\n' c25a4838fc8e4c1c8aacb8bd620edb3084a3d63bf8987fdad3ca2758c63240f9 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' bab2e77d43eb69218120dbbb2d0cfdc4e407506c4680de7be554b856b730378d '%{PATCH0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 6a3b554034032b14b3603927b0d81e8becc6f8473bc6a299c4f74d11ed5c4683 '%{PATCH1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' d1c367fe2ac378e8c516628078e9c6336d8cd4b9c59bd8df26e76124cbebee28 '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n popt-%{version}
%{__patch} --fuzz=0 -p1 < '%{PATCH0}'
%{__patch} --fuzz=0 -p1 < '%{PATCH1}'

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -arch arm64 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir}"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
./configure --prefix="%{_prefix}" --bindir="%{_bindir}" --libdir="%{_libdir}" --includedir="%{_includedir}" --datadir="%{_datadir}" --mandir="%{_mandir}" --sysconfdir="%{_sysconfdir}" --with-libiconv-prefix="%{_prefix}" --with-libintl-prefix="%{_prefix}" --enable-shared --enable-static --enable-nls --disable-ld-version-script
%{__make} -j1

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j1 install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libpopt.la"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m0644 README CREDITS popt.pdf "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' '%{buildroot}' '%{debug_path}'
%find_lang popt
test -s popt.lang
# Daruma default languages: EN, DE, JA. Match the actual locale directory,
# preserving find_lang's original language annotations and file-only ownership.
# Popt 1.19 has no English catalog: native source strings supply that locale.
: > popt.default.lang
: > popt.optional.lang
/usr/bin/awk '
    { n = split($2, path, "/"); locale = path[n-2] }
    NF != 2 || path[n-3] != "locale" || locale == "" || path[n-1] != "LC_MESSAGES" || path[n] != "popt.mo" { exit 1 }
    locale ~ /^(en|de|ja)([_@.-].*)?$/ { print > "popt.default.lang"; next }
    { print > "popt.optional.lang" }
' popt.lang
test "$(/usr/bin/wc -l < popt.lang | /usr/bin/tr -d '[:space:]')" = 36
test "$(/usr/bin/wc -l < popt.default.lang | /usr/bin/tr -d '[:space:]')" = 2
test "$(/usr/bin/wc -l < popt.optional.lang | /usr/bin/tr -d '[:space:]')" = 34
/usr/bin/grep -F '/locale/de/LC_MESSAGES/popt.mo' popt.default.lang
/usr/bin/grep -F '/locale/ja/LC_MESSAGES/popt.mo' popt.default.lang
LC_ALL=C /usr/bin/sort popt.lang > popt.all.sorted
/bin/cat popt.default.lang popt.optional.lang | LC_ALL=C /usr/bin/sort > popt.partition.sorted
/usr/bin/cmp popt.all.sorted popt.partition.sorted
/usr/bin/awk '{ if (seen[$2]++) exit 1 }' popt.partition.sorted
echo 'Daruma Popt locale partition: 2 default, 34 optional (36 total, disjoint)'

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} -j1 check
# Validate actual generated pkg-config metadata and two native consumers.
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig:%{_libdir}/pkgconfig"
unset PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR
flags="$(%{_bindir}/pkgconf --static --cflags --libs popt)"
printf '%%s\n' "$flags"
if printf '%%s\n' "$flags" | /usr/bin/grep -Eq '(^|[[:space:]])-R[^[:space:]]+'; then
    echo "libtool-only -R leaked into compiler flags" >&2
    exit 1
fi
cat > daruma-popt-consumer.c <<'EOF'
#include <popt.h>
#include <assert.h>
int main(void) {
    int value = 0;
    const char *args[] = {"test", "--value", "42", 0};
    struct poptOption opts[] = {
        {"value", 'v', POPT_ARG_INT, &value, 1, 0, 0},
        POPT_TABLEEND
    };
    poptContext ctx = poptGetContext("test", 3, args, opts, 0);
    assert(ctx && poptGetNextOpt(ctx) == 1 && value == 42);
    assert(poptGetNextOpt(ctx) == -1);
    poptFreeContext(ctx);
    return 0;
}
EOF
"$CC" -I"%{buildroot}%{_includedir}" -L"%{buildroot}%{_libdir}" daruma-popt-consumer.c $(%{_bindir}/pkgconf --cflags --libs popt) -o daruma-popt-consumer
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" DYLD_PRINT_LIBRARIES=1 ./daruma-popt-consumer >daruma-dynamic.log 2>&1
cat daruma-dynamic.log
grep -F '%{buildroot}%{_libdir}/libpopt.0.dylib' daruma-dynamic.log
# Replace only the -lpopt selector with the exact staged archive; preserve actual
# raw dependency flags. libiconv/libintl remain dynamic on this host.
static_flags="$(printf '%%s\n' "$flags" | awk '{for(i=1;i<=NF;i++) if($i!="-lpopt") printf "%%s ",$i}')"
"$CC" -I"%{buildroot}%{_includedir}" daruma-popt-consumer.c "%{buildroot}%{_libdir}/libpopt.a" $static_flags -o daruma-popt-static-consumer
./daruma-popt-static-consumer
if /usr/bin/otool -L daruma-popt-static-consumer | grep -F 'libpopt.'; then exit 1; fi
/usr/bin/otool -L daruma-popt-static-consumer
echo 'Daruma shared and static-archive Popt consumers PASS'
# Confirm actual native ABI and dependencies, with no build paths or Homebrew.
library="%{buildroot}%{_libdir}/libpopt.0.dylib"
test "$(/usr/bin/lipo -archs "$library")" = arm64
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libpopt.a")" = arm64
linked_libraries="$(/usr/bin/otool -L "$library" | /usr/bin/sed '1d')"
printf '%%s\n' "$linked_libraries"
printf '%%s\n' "$linked_libraries" | /usr/bin/grep -F '%{_libdir}/libiconv.'
printf '%%s\n' "$linked_libraries" | /usr/bin/grep -F '%{_libdir}/libintl.'
if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/'; then exit 1; fi
# NLS: validate a real compiled catalog (and all original catalog files are packaged).
%{_bindir}/msgunfmt "%{buildroot}%{_datadir}/locale/de/LC_MESSAGES/popt.mo" | /usr/bin/grep -F 'msgstr'

%files -f popt.default.lang
%defattr(-,root,wheel,-)
%{_libdir}/libpopt.[0-9]*.dylib
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files devel
%defattr(-,root,wheel,-)
%{_libdir}/libpopt.dylib
%{_libdir}/pkgconfig/popt.pc
%{_includedir}/popt.h
%{_mandir}/man3/popt.3*

%files static-devel
%defattr(-,root,wheel,-)
%{_libdir}/libpopt.a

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
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/CREDITS
%doc %{_defaultdocdir}/packages/%{name}/popt.pdf

%files lang -f popt.optional.lang
%defattr(-,root,wheel,-)
