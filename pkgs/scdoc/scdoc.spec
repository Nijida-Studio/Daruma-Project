# Daruma — a Nijida Studio project
# Stage 6 migration pilot:
# Package Epic #398: https://github.com/Nijida-Studio/Daruma-Project/issues/398
# Documentation Item #399: https://github.com/Nijida-Studio/Daruma-Project/issues/399
# SPEC Work Task #400: https://github.com/Nijida-Studio/Daruma-Project/issues/400
# Completed bootstrap #367: https://github.com/Nijida-Studio/Daruma-Project/issues/367
# Candidate; clean-VM migration pending.
Name:           scdoc
Version:        1.11.5
Release:        2
Summary:        Simple manual page generator
License:        MIT
URL:            https://git.sr.ht/~sircmpwn/scdoc
Source0:        https://git.sr.ht/~sircmpwn/scdoc/archive/%{version}.tar.gz#/scdoc-%{version}.tar.gz
Source99:       daruma-dsym.sh
Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       drm-scdoc = %{version}-%{release}
Obsoletes:      drm-scdoc < %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
A small native manual page generator which converts the scdoc markup
language to roff. It supplies the mandatory RPM 6 manual-page build tool.

%package debug
Summary:        Matching Mach-O debug symbols for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
Provides:       drm-scdoc-debug = %{version}-%{release}
Obsoletes:      drm-scdoc-debug < %{version}-%{release}
%description debug
Matching ARM64 dSYM bundle from the same scdoc build.

%package debugsrc
Summary:        Matching source files for %{name} debugging
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debugsrc
The C sources and headers corresponding to this scdoc build, under the
remapped compiler debug source path. Install with the matching debug package
when source-level debugging is needed.

%prep
# All 32 files and executable modes match upstream tagged commit
# 24be30ef17d5ca0162f11b35258c8fa2413d556a (tag object 1ed7454466a55bd0d50ab547aec109c335b15096).
printf '%%s  %%s\n' 98780bbdf16c1bce89ef3a8c0f537ac6e4ea77087b609e7698857614488a2a62 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n scdoc-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LDFLAGS="-arch arm64"
%{__make} -j1 CC="$CC" PREFIX="%{_prefix}" MANDIR="%{_mandir}" PCDIR="%{_datadir}/pkgconfig"

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{__make} -j1 install DESTDIR="%{buildroot}" PREFIX="%{_prefix}" MANDIR="%{_mandir}" PCDIR="%{_datadir}/pkgconfig"
/usr/bin/install -d "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{_defaultdocdir}/packages/%{name}"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
/usr/bin/install -m 0644 README.md "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{__make} -j1 check > daruma-upstream-check.log 2>&1 || { cat daruma-upstream-check.log; exit 1; }
cat daruma-upstream-check.log
# Upstream's check helper prints failures without a nonzero exit; enforce all
# original results and ensure the nine existing scripts and 56 cases ran.
test "$(grep -c '^== test/' daruma-upstream-check.log)" = 9
test "$(grep -cE '[[:space:]]OK$' daruma-upstream-check.log)" = 56
if grep -qE '[[:space:]]FAIL$' daruma-upstream-check.log; then exit 1; fi
STAGED="%{buildroot}%{_bindir}/scdoc"
test "$(/usr/bin/lipo -archs "$STAGED")" = arm64
/usr/bin/otool -L "$STAGED"
if /usr/bin/otool -L "$STAGED" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
DEBUG="%{buildroot}%{debug_path}"
test "$(/usr/bin/dwarfdump --uuid "$STAGED" | awk '{print $2}')" = "$(/usr/bin/dwarfdump --uuid "$DEBUG/symbols/scdoc.dSYM" | awk '{print $2}')"
for src in src/*.c include/*.h; do
    /usr/bin/cmp "$src" "$DEBUG/source/$src"
done
# Preserve actual compiler remapping evidence; source lookup outside the build
# tree is independently verified in a clean VM, not asserted here.
/usr/bin/dwarfdump --debug-info "$DEBUG/symbols/scdoc.dSYM" > daruma-dwarf.log
grep -F "%{debug_path}/source" daruma-dwarf.log
"$STAGED" < scdoc.1.scd > daruma-staged-scdoc.1
/usr/bin/cmp scdoc.1 daruma-staged-scdoc.1
"$STAGED" < scdoc.5.scd > daruma-staged-scdoc.5
/usr/bin/cmp scdoc.5 daruma-staged-scdoc.5

%files
%defattr(-,root,wheel,-)
%{_bindir}/scdoc
%{_mandir}/man1/scdoc.1*
%{_mandir}/man5/scdoc.5*
%{_datadir}/pkgconfig/scdoc.pc
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md

%files debug
%defattr(-,root,wheel,-)
%dir %{debug_path}
%{debug_path}/symbols

%files debugsrc
%defattr(-,root,wheel,-)
%dir %{debug_path}
%{debug_path}/source
