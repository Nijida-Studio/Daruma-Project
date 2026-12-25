# SPEC file for drm-texinfo
# Daruma — a Nijida Studio project
#
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
#
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
#
# -----------------------------------------------------------------------------
# ODTS Project Information:
# ODTS Task: #187
#   https://github.com/Nijida-Studio/Daruma-Project/issues/187
# ODTS Task: #190
#   https://github.com/Nijida-Studio/Daruma-Project/issues/190
# ODTS Task: #188
#   https://github.com/Nijida-Studio/Daruma-Project/issues/188
# ODTS Task: #189
#   https://github.com/Nijida-Studio/Daruma-Project/issues/189
# ODTS Task: #196
#   https://github.com/Nijida-Studio/Daruma-Project/issues/196
# ODTS Task: #197
#   https://github.com/Nijida-Studio/Daruma-Project/issues/197
# ODTS Task: #209
#   https://github.com/Nijida-Studio/Daruma-Project/issues/209
# ODTS Task: #210
#   https://github.com/Nijida-Studio/Daruma-Project/issues/210
# ODTS Task: #211
#   https://github.com/Nijida-Studio/Daruma-Project/issues/211
# ODTS Task: #212
#   https://github.com/Nijida-Studio/Daruma-Project/issues/212
# ODTS Task: #213
#   https://github.com/Nijida-Studio/Daruma-Project/issues/213
# ODTS Task: #214
#   https://github.com/Nijida-Studio/Daruma-Project/issues/214
# ODTS Task: #215
#   https://github.com/Nijida-Studio/Daruma-Project/issues/215
# ODTS Task: #180
#   https://github.com/Nijida-Studio/Daruma-Project/issues/180
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #19
#   https://github.com/Nijida-Studio/Daruma-Project/issues/19

Name:           drm-texinfo
Version:        7.3
Release:        8
Summary:        GNU documentation system and Info utilities
License:        GPL-3.0-or-later AND GFDL-1.3-no-invariants-or-later
URL:            https://www.gnu.org/software/texinfo/
Source0:        https://ftp.gnu.org/gnu/texinfo/texinfo-%{version}.tar.xz
# Source0 SHA256: 51f74eb0f51cfa9873b85264dfdd5d46e8957ec95b88f0fb762f63d9e164c72e
Source99:       daruma-dsym-gnu.sh
# Source99 SHA256: 179e2cb0c89d83236011ae517abed524b1a43062fb3adabc01ab56fc2b95db4e
# Prefer Daruma wide ncurses before the Apple SDK fallback; production configure only.
Patch0:         drm-texinfo-7.3-prefer-ncursesw.patch
# Patch0 SHA256: 0388dc8d7a7df93094d1c107ed9cfe66166a2e018ea4c2582bc93da2d2ce4f4a
# Pass a full unsigned long to both variadic Unicode escape formats on arm64.
Patch1:         drm-texinfo-7.3-unicode-format.patch
# Patch1 SHA256: f807acc7a1397f13ea9c9bf199269a685bf0c7567a1319421dc61fb22ebec067
# Match the documented U+FFFF boundary for pure Perl HTML identifiers.
Patch2:         drm-texinfo-7.3-perl-identifier-boundary.patch
# Patch2 SHA256: ad936b9a9370e4088d484bade564b7a4074ecb0eef6c465cbad8c0bbb075171b
# Keep the generated C line numbers for two unshipped gperf inputs.
Patch3:         drm-texinfo-7.3-generated-c-locations.patch
# Patch3 SHA256: 431250ea5409357ba9fa27f2e42844cfb16053fb8c74d45dc09bf3a9f89496cb
# Pass a full unsigned long to the CSS escape formatter.
Patch4:         drm-texinfo-7.3-css-accent-format.patch
# Patch4 SHA256: 074e42128c844fd072f503054facea7ac8f4ca67a7c7dfee01aaa0bce5b1cc84
# Pass full unsigned long arguments for both eight-bit accent formats.
Patch5:         drm-texinfo-7.3-eight-bit-format.patch
# Patch5 SHA256: e7f7d157cd12a3d191c8c49320540912fa5c1bb8431db88a7dd4f85855db151f
# Use the matching codepoint string from each eight-bit lookup table.
Patch6:         drm-texinfo-7.3-eight-bit-lookup.patch
# Patch6 SHA256: df9574edf2a41d0a64d4ab19a9d31eadd44896484e1b7fa370a270549c4a46d7
# Reserve the terminating byte for the native locale transform.
Patch7:         drm-texinfo-7.3-strxfrm-capacity.patch
# Patch7 SHA256: 904714e93a06efd5f2c54bc34a8b088755cfe2fadf04473637199ae92f438e90

# Match the Daruma Perl ABI used for XS, as in drm-perl-io-tty.
%global perl_build 5.44.0-1

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-perl = %{perl_build}
Requires:       drm-libunistring
Requires:       drm-gawk
Requires:       drm-coreutils
Requires:       drm-grep
# Both info and install-info call gzip for the packaged compressed manuals.
Requires:       drm-gzip
Requires:       drm-sed
Requires:       drm-gettext
Requires:       drm-libiconv
Requires:       drm-ncurses
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-perl = %{perl_build}
BuildRequires:  drm-perl-devel = %{perl_build}
BuildRequires:  drm-libunistring-devel
BuildRequires:  drm-coreutils
BuildRequires:  drm-diffutils
BuildRequires:  drm-findutils
BuildRequires:  drm-gawk
BuildRequires:  drm-grep
BuildRequires:  drm-sed
BuildRequires:  drm-patch
BuildRequires:  drm-gettext
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-ncurses-devel
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}
Provides:       texinfo = %{version}-%{release}
Provides:       %{_bindir}/makeinfo

BuildRequires:  drm-gcc >= 16.2.0

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

# Use the same native environment for configure, install and the test suite.
%define texinfo_env \
export PATH="$PWD/.daruma-tools:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" \
test "$(readlink "$(command -v tar)")" = "%{__tar}" \
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH \
unset PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH \
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_HASH_SEED PERL_PERTURB_KEYS \
unset TEXINFO_XS TEXINFO_XS_PARSER TEXINFO_XS_STRUCTURE TEXINFO_XS_CONVERT TEXINFO_DEV_SOURCE t2a_srcdir t2a_builddir \
%{daruma_compilers} \
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)" \
export PERL="%{_bindir}/perl" \
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"

# Use the native Perl module suffix after the standard RPM .la cleanup.
%define texinfo_make %{__make} XSLIBS_LDFLAGS='-avoid-version -module -shrext .bundle $(perl_conf_LIB_LDFLAGS)'

%description
GNU Texinfo converts documentation into Info, HTML and other formats.
It provides makeinfo (texi2any), the standalone Info reader, install-info,
and related tools required by GNU software builds.

Native Daruma Perl, wide ncurses and Gettext provide the terminal and
native-language capabilities. Perl XS acceleration is detected and tested.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and sources for native Texinfo programs and XS modules.

%prep
echo "51f74eb0f51cfa9873b85264dfdd5d46e8957ec95b88f0fb762f63d9e164c72e  %{SOURCE0}" | %{_bindir}/sha256sum --check -
echo "179e2cb0c89d83236011ae517abed524b1a43062fb3adabc01ab56fc2b95db4e  %{SOURCE99}" | %{_bindir}/sha256sum --check -
echo "0388dc8d7a7df93094d1c107ed9cfe66166a2e018ea4c2582bc93da2d2ce4f4a  %{PATCH0}" | %{_bindir}/sha256sum --check -
echo "f807acc7a1397f13ea9c9bf199269a685bf0c7567a1319421dc61fb22ebec067  %{PATCH1}" | %{_bindir}/sha256sum --check -
echo "ad936b9a9370e4088d484bade564b7a4074ecb0eef6c465cbad8c0bbb075171b  %{PATCH2}" | %{_bindir}/sha256sum --check -
echo "431250ea5409357ba9fa27f2e42844cfb16053fb8c74d45dc09bf3a9f89496cb  %{PATCH3}" | %{_bindir}/sha256sum --check -
echo "074e42128c844fd072f503054facea7ac8f4ca67a7c7dfee01aaa0bce5b1cc84  %{PATCH4}" | %{_bindir}/sha256sum --check -
echo "e7f7d157cd12a3d191c8c49320540912fa5c1bb8431db88a7dd4f85855db151f  %{PATCH5}" | %{_bindir}/sha256sum --check -
echo "df9574edf2a41d0a64d4ab19a9d31eadd44896484e1b7fa370a270549c4a46d7  %{PATCH6}" | %{_bindir}/sha256sum --check -
echo "904714e93a06efd5f2c54bc34a8b088755cfe2fadf04473637199ae92f438e90  %{PATCH7}" | %{_bindir}/sha256sum --check -
%setup -q -n texinfo-%{version}
# The production patch updates both configure.ac and its generated configure
# identically. Preserve the release archive's original generation ordering
# so make does not unnecessarily invoke the older Automake 1.18 maintainer tools.
touch -r configure.ac .daruma-configure-ac.mtime
touch -r configure .daruma-configure.mtime
%patch -P 0 -p1
touch -r .daruma-configure-ac.mtime configure.ac
touch -r .daruma-configure.mtime configure
rm -f .daruma-configure-ac.mtime .daruma-configure.mtime
%patch -P 1 -p1
%patch -P 2 -p1
%patch -P 3 -p1
%patch -P 4 -p1
%patch -P 5 -p1
%patch -P 6 -p1
%patch -P 7 -p1

# Upstream uses bare tar to unpack its non-ASCII test fixtures.
# Retain the original command and use the declared Daruma archive provider.
%{_bindir}/mkdir .daruma-tools
%{_bindir}/ln -s "%{__tar}" .daruma-tools/tar

%build
%{texinfo_env}
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64 -std=gnu17"
export CXXFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64 -std=gnu++17"
export CPPFLAGS="-I%{_includedir}/ncursesw -I%{_includedir}"
export LDFLAGS="-L%{_libdir} -arch arm64"
# XS flags inherit Daruma compiler and debug source mapping, not host Perl.
export PERL_EXT_CFLAGS="$CFLAGS"
export PERL_EXT_CPPFLAGS="$CPPFLAGS"
export PERL_EXT_LDFLAGS="$LDFLAGS"
test "$(command -v perl)" = "%{_bindir}/perl"
"$PERL" -V:version -V:archname -V:cc -V:dlext
test "$("$PERL" -MConfig -e 'print $Config{dlext}')" = bundle
"%{_bindir}/rpm" -qf "%{_bindir}/perl" "%{__tar}" "%{_bindir}/msgfmt" "%{_libdir}/libncursesw.dylib" \
    "%{_includedir}/unitypes.h" "%{_libdir}/libunistring.dylib" "%{_bindir}/awk"

test "$(%{_bindir}/uname -m)" = arm64

./configure \
    --prefix="%{_prefix}" \
    --bindir="%{_bindir}" \
    --libdir="%{_libdir}" \
    --datadir="%{_datadir}" \
    --mandir="%{_mandir}" \
    --infodir="%{_datadir}/info" \
    --docdir="%{_defaultdocdir}/packages/%{name}" \
    --with-libintl-prefix="%{_prefix}" \
    --with-libiconv-prefix="%{_prefix}" \
    --enable-nls

%{texinfo_make} -j4

%install
%{texinfo_env}
%{texinfo_make} install DESTDIR="%{buildroot}"

# Info's shared index must not be owned or overwritten by this package.
rm -f "%{buildroot}%{_datadir}/info/dir"

%{_bindir}/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
%{_bindir}/install -m 0644 README NEWS \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
%{_bindir}/install -m 0644 COPYING \
    "%{buildroot}%{_defaultlicensedir}/%{name}/"

# Require native XS and both application and document translations.
test -f "%{buildroot}%{_libdir}/texi2any/XS_extension/Parsetexi.bundle"
test -f "%{buildroot}%{_libdir}/texi2any/lib/libtexinfo.1.dylib"
test -f "%{buildroot}%{_datadir}/locale/de/LC_MESSAGES/texinfo.mo"
test -f "%{buildroot}%{_datadir}/locale/de/LC_MESSAGES/texinfo_document.mo"
# Own only the package catalogs in shared locale directories.
find "%{buildroot}%{_datadir}/locale" -type f -name 'texinfo*.mo' \
    | sed 's|^%{buildroot}||' > texinfo-extra.files
test -s texinfo-extra.files

/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

# The compiler's line tables reference the original XS as well as generated C.
find tta/perl/XSTexinfo -type f -name '*.xs' -print > .daruma-texinfo-xs
test -s .daruma-texinfo-xs
%{__tar} -cf .daruma-texinfo-xs.tar -T .daruma-texinfo-xs
%{__tar} -xf .daruma-texinfo-xs.tar -C "%{buildroot}%{debug_path}/source"

# The generated gnulib casing table maps data back to its shipped gperf input.
casing_table=tta/gnulib/lib/unicase/special-casing-table.gperf
%{_bindir}/install -m 0644 "$casing_table" "%{buildroot}%{debug_path}/source/$casing_table"
%{_bindir}/cmp "$casing_table" "%{buildroot}%{debug_path}/source/$casing_table"

%check
%{texinfo_env}
%{texinfo_make} check

# Check the same bare-name lookup used by Texinfo::XSLoader without .la files.
xsdir="%{buildroot}%{_libdir}/texi2any/XS_extension"
"$PERL" -MDynaLoader -e '
    my $dir = shift;
    local @DynaLoader::dl_library_path = ($dir);
    die "expected twelve XS bundles\n" unless @ARGV == 12;
    for my $file (@ARGV) {
        (my $module = $file) =~ s{.*/}{};
        $module =~ s/\.bundle$// or die "unexpected suffix: $file\n";
        my ($found) = DynaLoader::dl_findfile($module);
        die "cannot resolve $module in $dir\n" unless defined($found) && $found eq $file;
        print "$module => $found\n";
    }
' "$xsdir" "$xsdir"/*.bundle

# Exercise both identifier implementations after the original suite (#187, #190).
# Use the in-tree converter so an installed older version cannot satisfy the check.
cat > daruma-identifiers.texi <<'EOF'
\input texinfo
@documentencoding UTF-8
@setfilename check.info
@settitle Identifier checks
@node Top
@top Identifier checks
@anchor{Texinfo@asis{::}Daruma $ä😀}
@ref{Texinfo@asis{::}Daruma $ä😀}.
@bye
EOF
for mode in required omit; do
    TEXINFO_DEV_SOURCE=1 t2a_srcdir="$PWD/tta" t2a_builddir="$PWD/tta" TEXINFO_XS="$mode" \
        "$PERL" tta/perl/texi2any.pl --html --no-split -o "daruma-$mode.html" daruma-identifiers.texi
    grep -F 'id="Texinfo_003a_003aDaruma-_0024_00e4__01f600"' "daruma-$mode.html"
    grep -F 'href="#Texinfo_003a_003aDaruma-_0024_00e4__01f600"' "daruma-$mode.html"
done

# Keep native and pure Perl CSS escapes identical for simple and stacked accents.
cat > daruma-accents.texi <<'EOF'
\input texinfo
@setfilename accent.info
@documentencoding UTF-8
@settitle Accent conversion
@node Top
@top Accent conversion
@itemize @~e
@item item
@end itemize
@itemize @~{e}
@item item
@end itemize
@itemize @ringaccent a
@item item
@end itemize
@itemize @tieaccent{@aa{}@^e}
@item item @tieaccent{@aa{}@^e}
@end itemize
ASCII A. Mapped @ringaccent{a}, @'{e}, @^e. Other @~{e}, @ubaraccent{a}. Multiple @'{@ringaccent{a}}, @={@,{@~{n}}}.
@bye
EOF
for mode in required omit; do
    out="daruma-css-$mode.html"
    TEXINFO_DEV_SOURCE=1 t2a_srcdir="$PWD/tta" t2a_builddir="$PWD/tta" TEXINFO_XS="$mode" \
        "$PERL" tta/perl/texi2any.pl --html --no-split -o "$out" daruma-accents.texi
    grep -aE '^<ul .*list-style-type:|^<p>ASCII' "$out" > "$out.markers"
    test "$(wc -l < "$out.markers")" -eq 5
    test "$(grep -Fc "'\1EBD '" "$out.markers")" -eq 2
    grep -F "'\00E5 '" "$out.markers"
    grep -F "'\00E5 \0361 \00EA '" "$out.markers"
done
cmp daruma-css-required.html.markers daruma-css-omit.html.markers

# Check mapped bytes, combining marks and fallback in every eight-bit table.
for enc in iso-8859-1 iso-8859-15 iso-8859-2 koi8-r koi8-u; do
    for mode in required omit; do
        out="daruma-$enc-$mode.html"
        TEXINFO_DEV_SOURCE=1 t2a_srcdir="$PWD/tta" t2a_builddir="$PWD/tta" TEXINFO_XS="$mode" \
            "$PERL" tta/perl/texi2any.pl --html --no-split -c OUTPUT_CHARACTERS=1 \
                -c "OUTPUT_ENCODING_NAME=$enc" -o "$out" daruma-accents.texi
        grep -aE '^<ul .*list-style-type:|^<p>ASCII' "$out" > "$out.markers"
        test "$(wc -l < "$out.markers")" -eq 5
    done
    cmp "daruma-$enc-required.html.markers" "daruma-$enc-omit.html.markers"
done
"$PERL" -0777 -ne 'die "Latin-1 accent conversion failed\n" unless /Mapped \xe5, \xe9, \xea\. Other &#7869;, a&#818;\./' \
    daruma-iso-8859-1-required.html.markers

# Preserve complete native sort keys in both indices of the GNU fixture.
LC_ALL=C TEXINFO_DEV_SOURCE=1 t2a_srcdir="$PWD/tta" t2a_builddir="$PWD/tta" TEXINFO_XS=required \
    "$PERL" tta/perl/texi2any.pl --plaintext -c XS_STRXFRM_COLLATION_LOCALE=C \
        -o daruma-c-index.txt tta/tests/other/index_collation_test.texi
"$PERL" -e '
    my @expected = ("c d ! a-b", "c e", "cdab", "e", "z", "\xc3\xa9", "\xc3\xb6");
    my @entries;
    while (<>) {
        push @entries, $1 if /^\* ([^:]+): +Chapter\./;
    }
    die "incomplete or misordered C-locale index\n"
        unless @entries == 14 && join("\n", @entries) eq join("\n", @expected, @expected);
' daruma-c-index.txt

# texindex is a shell wrapper for the AWK implementation.
# Check every native tool, library and bundle while the build objects exist.
find "%{buildroot}%{_libdir}/texi2any" -type f \
    \( -name '*.dylib' -o -name '*.so' -o -name '*.bundle' \) > .daruma-texinfo-native
test -s .daruma-texinfo-native
printf '%%s\n' "%{buildroot}%{_bindir}/info" "%{buildroot}%{_bindir}/install-info" >> .daruma-texinfo-native
while IFS= read -r binary; do
    bundle="%{buildroot}%{debug_path}/symbols/${binary##*/}.dSYM"
    test -d "$bundle"
    /usr/bin/dwarfdump --debug-info "$bundle" | grep -q -F "%{debug_path}/source"
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    linked_libraries="$(/usr/bin/otool -L "$binary" | %{_bindir}/sed '1d')"
    printf '%%s\n' "$linked_libraries"
    if printf '%%s\n' "$linked_libraries" | %{_bindir}/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/'; then
        echo "Unexpected external bootstrap or build directory dependency" >&2
        exit 1
    fi
done < .daruma-texinfo-native
test -x "%{buildroot}%{_bindir}/makeinfo"
%{_bindir}/head -n 1 "%{buildroot}%{_bindir}/texi2any" | %{_bindir}/grep -F "%{_bindir}/perl"
/usr/bin/otool -L "%{buildroot}%{_bindir}/info" | %{_bindir}/grep -F "%{_libdir}/libncursesw"
/usr/bin/otool -L "%{buildroot}%{_bindir}/install-info" | %{_bindir}/grep -F "%{_libdir}/libintl"
test -x "%{buildroot}%{_bindir}/texindex"
%{_bindir}/grep -F 'awk_binary="%{_bindir}/awk"' "%{buildroot}%{_bindir}/texindex"
%{_bindir}/head -n 1 "%{buildroot}%{_bindir}/pod2texi" | %{_bindir}/grep -F "%{_bindir}/perl"
/usr/bin/otool -L "%{buildroot}%{_libdir}/texi2any/lib/libtexinfo.1.dylib" | %{_bindir}/grep -F "%{_libdir}/libunistring"

%files -f texinfo-extra.files
%defattr(-,root,wheel,-)
%{_bindir}/info
%{_bindir}/install-info
%{_bindir}/makeinfo
%{_bindir}/pdftexi2dvi
%{_bindir}/pod2texi
%{_bindir}/texi2any
%{_bindir}/texi2dvi
%{_bindir}/texi2pdf
%{_bindir}/texindex
%{_datadir}/texinfo/
%{_datadir}/texi2any/
%{_libdir}/texi2any/
%{_datadir}/info/info*.info*
%{_datadir}/info/texinfo.info*
%{_datadir}/info/texi2any_api.info*
%{_datadir}/info/texi2any_internals.info*
%{_mandir}/man1/info.1*
%{_mandir}/man1/install-info.1*
%{_mandir}/man1/makeinfo.1*
%{_mandir}/man1/pdftexi2dvi.1*
%{_mandir}/man1/pod2texi.1*
%{_mandir}/man1/texi2any.1*
%{_mandir}/man1/texi2dvi.1*
%{_mandir}/man1/texi2pdf.1*
%{_mandir}/man1/texindex.1*
%{_mandir}/man5/info.5*
%{_mandir}/man5/texinfo.5*
%doc %{_defaultdocdir}/packages/%{name}/
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
