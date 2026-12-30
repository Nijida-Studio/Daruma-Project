# SPEC file for drm-bibtexu
# Daruma - a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #349
Name:           drm-bibtexu
Version:        4.03
Release:        1
Summary:        Native Unicode BibTeX bibliography processor
License:        GPL-1.0-or-later AND LGPL-2.1-or-later AND LicenseRef-BibTeX-Standard-Style
URL:            https://tug.org/texlive/
%global tlrelease 20260301
Source0:        https://ftp.math.utah.edu/pub/tex/historic/systems/texlive/2026/texlive-%{tlrelease}-source.tar.xz
Source1:        https://ftp.math.utah.edu/pub/tex/historic/systems/texlive/2026/texlive-%{tlrelease}-source.tar.xz.sha512
Source2:        https://ftp.math.utah.edu/pub/tex/historic/systems/texlive/2026/texlive-%{tlrelease}-source.tar.xz.sha512.asc
Source3:        https://tug.org/texlive/files/texlive.asc
# The signed checksum was verified against official TeX Live primary fingerprint
# C78B82D8C79512F79CC0D7C80D5E5D9106BAB6BC in a private keyring.
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-icu-devel >= 79.1
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Requires:       daruma-skeleton
Requires:       drm-icu >= 79.1
Requires:       drm-gcc >= 16.2.0
Provides:       bibtexu = %{version}-%{release}
Provides:       bibtex = %{version}-%{release}
%global app /opt/daruma.opt/bibtexu
%global toolbin %{app}/bin/arm64-darwin
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native Unicode BibTeX using ICU and its private statically linked Kpathsea
component. Ships a standalone bibliography processor and a tested compatibility
command for UTF-8/ASCII bibliography workflows using BibTeX, without a TeX
engine or a complete TeX Live tree. Legacy non-UTF-8 inputs require conversion.

%package debug
Summary:        BibTeXu native debug symbols and matching sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Native Mach-O symbol bundles and matching BibTeXu and Kpathsea C sources.

%prep
printf '%%s  %%s\n' cb120d314d3ceb23ac608af17ddd2c623afcf02331f400a0f25eead5b8ac1d70 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 5437c47ae3188f1764e593ace93e9aa7d0ec5dc586f7d840e4eb617b1663e9f4 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 07989bad25f205ea1cc9d4d95bba8e703185f16af5a31efcd4c4870c1bb743ea '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' f9fd0e1a8fb8f06b260a256c88a86244cb1913348d962e63e0b238371be71c64 '%{SOURCE3}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' c2ea189fee82475e3013e5e6d7bdbbeef80fe33d3636b99b35bf7c8d0ff06b48dcc54d12f4c3959a0fc9e24b80f9c4878a417d4b55ef4880ff238aefbcf189a3 '%{SOURCE0}' | /usr/bin/shasum -a 512 -c -
%setup -q -n texlive-%{tlrelease}-source

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CXXFLAGS="$CFLAGS" CPPFLAGS="-I%{_includedir}" LDFLAGS="-arch arm64 -L%{_libdir}"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
mkdir native-build
cd native-build
../configure --prefix="%{app}" --bindir="%{toolbin}" --disable-native-texlive-build \
  --disable-all-pkgs --enable-bibtex-x --disable-bibtex8 --enable-bibtexu \
  --with-system-icu --disable-shared --enable-static --without-x
# Configure and build the selected private static Kpathsea first.
%{__make} recurse CONF_SUBDIRS=texk/kpathsea -j2
%{__make} -C texk CONF_SUBDIRS=bibtex-x -j2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
install -d "%{buildroot}%{toolbin}" "%{buildroot}%{_bindir}" "%{buildroot}%{_mandir}/man1" \
  "%{buildroot}%{app}/texmf-dist/web2c" "%{buildroot}%{app}/texmf-dist/bibtex/bst/base" \
  "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{debug_path}/symbols" "%{buildroot}%{debug_path}/source" \
  "%{buildroot}%{app}/share/doc"
install -m 0755 native-build/texk/bibtex-x/bibtexu "%{buildroot}%{toolbin}/bibtexu"
ln -s ../../../opt/daruma.opt/bibtexu/bin/arm64-darwin/bibtexu "%{buildroot}%{_bindir}/bibtexu"
ln -s bibtexu "%{buildroot}%{_bindir}/bibtex"
install -m 0644 texk/bibtex-x/bibtexu.1 "%{buildroot}%{_mandir}/man1/bibtexu.1"
install -m 0644 texk/kpathsea/texmf.cnf "%{buildroot}%{app}/texmf-dist/web2c/texmf.cnf"
install -m 0644 texk/tests/texmf/plain.bst "%{buildroot}%{app}/texmf-dist/bibtex/bst/base/plain.bst"
# Upstream Kpathsea tree database, containing only the shipped standalone tree.
(cd "%{buildroot}%{app}/texmf-dist"; printf '%%%% ls-R -- filename database for kpathsea; do not change this line.\n\n'; /bin/ls -R .) > "%{buildroot}%{app}/texmf-dist/ls-R"
install -m 0644 texk/bibtex-x/COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/COPYING"
install -m 0644 texk/kpathsea/COPYING.LESSERv2 "%{buildroot}%{_defaultlicensedir}/%{name}/COPYING.Kpathsea"
install -m 0644 texk/bibtex-x/01bibtexu-doc/README "%{buildroot}%{app}/share/doc/README"
/usr/bin/dsymutil "%{buildroot}%{toolbin}/bibtexu" -o "%{buildroot}%{debug_path}/symbols/bibtexu.dSYM"
test "$(/usr/bin/dwarfdump --uuid "%{buildroot}%{toolbin}/bibtexu" | awk '{print $2}')" = "$(/usr/bin/dwarfdump --uuid "%{buildroot}%{debug_path}/symbols/bibtexu.dSYM" | awk '{print $2}')"
/usr/bin/dwarfdump --debug-info "%{buildroot}%{debug_path}/symbols/bibtexu.dSYM" | grep -q DW_TAG_compile_unit
find texk/bibtex-x texk/kpathsea native-build/texk/bibtex-x native-build/texk/kpathsea -type f \( -name '*.c' -o -name '*.h' -o -name '*.inc' \) > daruma-source-files
%{_bindir}/bsdtar -cf daruma-sources.tar -T daruma-source-files
%{_bindir}/bsdtar -xf daruma-sources.tar -C "%{buildroot}%{debug_path}/source"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH PKG_CONFIG_PATH
%{__make} -C native-build/texk/kpathsea -j1 check
%{__make} -C native-build/texk/bibtex-x -j1 check
# All original BibTeXu groups must pass. Check native linking and a simple
# staged bibliography with the upstream plain style and compatibility name.
p="%{buildroot}%{toolbin}/bibtexu"
test "$(/usr/bin/lipo -archs "$p")" = arm64
/usr/bin/otool -L "$p"
/usr/bin/otool -L "$p" | sed '1d' | grep -q '/usr/local/lib/libicu'
if /usr/bin/otool -L "$p" | sed '1d' | grep -Eq '/opt/homebrew/|/Library/TeX/|/rpm/build/|/usr/lib/libicucore'; then exit 1; fi
mkdir -p native-build/daruma-bib-check/home
cd native-build/daruma-bib-check
unset TEXMFCNF TEXMF TEXMFROOT TEXMFDIST TEXMFHOME BIBINPUTS BSTINPUTS
export HOME="$PWD/home" LC_ALL=C.UTF-8
cat > sample.aux <<'AUX'
\relax
\citation{nihon,second,first}
\bibstyle{plain}
\bibdata{sample}
AUX
cat > sample.bib <<'BIB'
@book{nihon, author={Yamada, Hana}, title={日本語}, publisher={Nijida}, year={2026}}
@book{second, author={い}, title={二}, publisher={Nijida}, year={2026}}
@book{first, author={あ}, title={一}, publisher={Nijida}, year={2026}}
BIB
"%{buildroot}%{_bindir}/bibtex" -o ja sample
[ -s sample.bbl ]
grep -q '日本語' sample.bbl
awk '/bibitem\{first\}/{a=NR} /bibitem\{second\}/{b=NR} END{exit !(a&&b&&a<b)}' sample.bbl
echo 'Japanese UTF-8 bibliography and kana collation passed'

%files
%defattr(-,root,wheel,-)
%{app}/
%{_bindir}/bibtexu
%{_bindir}/bibtex
%{_mandir}/man1/bibtexu.1*
%license %{_defaultlicensedir}/%{name}/COPYING*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}/
