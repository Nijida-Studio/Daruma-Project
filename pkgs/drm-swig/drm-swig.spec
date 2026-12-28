# SPEC file for drm-swig
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #345
# https://github.com/Nijida-Studio/Daruma-Project/issues/345
Name:           drm-swig
Version:        4.5.1
Release:        1
Summary:        Simplified Wrapper and Interface Generator
License:        GPL-3.0-or-later AND LicenseRef-SWIG-Universities AND LicenseRef-SWIG-Library
URL:            https://www.swig.org/
Source0:        https://downloads.sourceforge.net/project/swig/swig/swig-%{version}/swig-%{version}.tar.gz
Source99:       daruma-dsym.sh
# SWIG 441dbf3deb1d8ea0ae0628d8c73994eb56be8742 (test files only)
Patch0:         swig-4.5.1-ruby41.patch
# Official 4.5.1 release, SHA256 and SHA1 matched Buildroot swig.hash.
# 4.5.x provides upstream Ruby 4.1 TypedData API compatibility.
Requires:       daruma-skeleton
Requires:       drm-pcre2
Requires:       drm-zlib
Requires:       drm-gcc >= 16.2.0
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-pcre2-devel
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-bison
BuildRequires:  drm-boost-devel
BuildRequires:  drm-perl-devel
BuildRequires:  drm-ruby-devel
BuildRequires:  drm-guile
BuildRequires:  drm-gmp-devel
BuildRequires:  drm-lua
BuildRequires:  drm-tcl-devel
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Provides:       swig = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native SWIG for Apple Silicon Daruma. Generates wrappers between C/C++ and
supported target languages, with all upstream generator libraries and its
optional specialised ccache-swig tool. Target language runtimes are needed
only for compiling and testing generated wrappers for those languages.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and source files from the same package build.

%prep
printf '%%s  %%s\n' 7fec50b27deddab5455a9633780b6341eddfb96215a7619e93a76eb27178f653 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
echo "77ef1ebdbd43993a4d8a83b38c196d95c0f46d2f6ff7df2657eff1ca6207b022  %{PATCH0}" | /usr/bin/shasum -a 256 -c -
%setup -q -n swig-%{version}
%patch -P 0 -p1

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export CPPFLAGS="-I%{_includedir}"
export CFLAGS="-O2 -g -gdwarf-4 -std=gnu17 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CXXFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LDFLAGS="-arch arm64 -L%{_libdir}"
export PCRE2_CONFIG="%{_bindir}/pcre2-config"
# Configure only installed native test runtimes, not system or Homebrew tools.
# All generator modules and all installed Lib language files remain enabled.
./configure --prefix="%{_prefix}" --bindir="%{_bindir}" --libdir="%{_libdir}" --datadir="%{_datadir}" --mandir="%{_mandir}" --with-swiglibdir="%{_datadir}/swig/%{version}" --with-pcre2-prefix="%{_prefix}" --enable-ccache --without-alllang --with-guile="%{_bindir}/guile" --with-guile-config="%{_bindir}/guile-config" --with-guile-cflags="-I%{_includedir} $(%{_bindir}/guile-config compile)" --with-lua="%{_bindir}/lua" --with-luaincl="%{_includedir}/lua5.4" --with-perl5="%{_bindir}/perl" --with-ruby="%{_bindir}/ruby" --with-tcl="%{_bindir}/tclsh" --with-tclconfig=/opt/daruma.opt/tcl/lib --with-tclincl=/opt/daruma.opt/tcl/include --with-tcllib=/opt/daruma.opt/tcl/lib
%{__make} -j2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{__make} install DESTDIR="%{buildroot}"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}/Manual" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README ANNOUNCE CHANGES CHANGES.current COPYRIGHT "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 LICENSE LICENSE-GPL LICENSE-UNIVERSITIES "%{buildroot}%{_defaultlicensedir}/%{name}/"
/usr/bin/install -m 0644 CCache/COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/CCache-COPYING"
/usr/bin/install -m 0644 CCache/README "%{buildroot}%{_defaultdocdir}/packages/%{name}/CCache-README"
/usr/bin/install -m 0644 CCache/README.swig "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 Doc/Manual/*.html Doc/Manual/*.css Doc/Manual/*.png Doc/Manual/*.pdf "%{buildroot}%{_defaultdocdir}/packages/%{name}/Manual/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
# Fail rather than report success if an installed test language silently drops out.
for language in c guile lua perl5 ruby tcl; do
  %{__make} "check-$language-enabled"
done
# Darwin C wrappers are dylibs, whereas other target-language modules use
# bundles. Avoid combining the incompatible upstream linker flags.
# No native JavaScript engine is configured: do not invoke its build
# preparation via the upstream empty ENGINE conditional.
%{__make} -j2 check ENGINE=none EXTRA_CPPFLAGS="-I%{_includedir}" EXTRA_LDFLAGS="-L%{_libdir}" 'C_LDSHARED=$(CC) -dynamiclib -undefined suppress -flat_namespace' 'CXX_LDSHARED=$(CXX) -dynamiclib -undefined suppress -flat_namespace'
# Verify native staged binaries and normal Python code generation, without
# pretending the not-yet-built native Python interpreter has been tested.
for binary in swig ccache-swig; do
  artifact="%{buildroot}%{_bindir}/$binary"
  test "$(/usr/bin/lipo -archs "$artifact")" = arm64
  /usr/bin/otool -L "$artifact"
  if /usr/bin/otool -L "$artifact" | sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
done
export SWIG_LIB="%{buildroot}%{_datadir}/swig/%{version}"
"%{buildroot}%{_bindir}/swig" -version | grep -F 'SWIG Version %{version}'
cat > daruma-swig-probe.i <<'PROBE'
%%module daruma_swig_probe
%%inline %%{
int daruma_add(int a, int b) { return a+b; }
%%}
PROBE
"%{buildroot}%{_bindir}/swig" -c++ -python -o daruma-swig-probe_wrap.cxx daruma-swig-probe.i
test -s daruma_swig_probe.py && test -s daruma-swig-probe_wrap.cxx
grep -q 'daruma_add' daruma-swig-probe_wrap.cxx

%files
%defattr(-,root,wheel,-)
%{_bindir}/swig
%{_bindir}/ccache-swig
%{_datadir}/swig/%{version}
%doc %{_defaultdocdir}/packages/%{name}
%license %{_defaultlicensedir}/%{name}

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
