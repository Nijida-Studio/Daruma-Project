# SPEC file for drm-perl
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
# ODTS Task: #154
#   https://github.com/Nijida-Studio/Daruma-Project/issues/154

Name:           drm-perl
Version:        5.44.0
Release:        1
Summary:        Perl interpreter and standard modules
License:        Artistic-1.0-Perl OR GPL-1.0-or-later
URL:            https://www.cpan.org/src/5.0/
Source0:        https://www.cpan.org/src/5.0/perl-5.44.0.tar.xz
# Source0 SHA256: 505cf43912e9480495c344c70260452e32aa2a73c546a026b3f100053b23ce91
Source99:       daruma-dsym-gnu.sh
BuildRequires:  drm-gcc >= 16.2.0
Requires:       daruma-base-system
Requires:       daruma-skeleton
Requires:       drm-zlib
Requires:       drm-bzip2
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  drm-coreutils
BuildRequires:  drm-sed
BuildRequires:  drm-grep
BuildRequires:  drm-gawk
BuildRequires:  %{__xz}
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-bzip2-devel

%global app /opt/daruma.opt/perl
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}
%description
Perl interpreter and standard modules for Daruma on Apple Silicon.

%package devel
Summary:        Development files for perl
Requires:       %{name} = %{version}-%{release}
%description devel
Headers and development interfaces for perl.

%package debug
Summary:        Debug symbols and sources for perl
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching Mach-O symbols and sources for perl.

%prep
echo '505cf43912e9480495c344c70260452e32aa2a73c546a026b3f100053b23ce91  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n perl-%{version}

%build
%{daruma_compilers}
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CPPFLAGS="-I/usr/local/include"
export LDFLAGS="-arch arm64 -L/usr/local/lib"
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT
export HOME="$PWD/test-home" TMPDIR="$PWD/test-tmp"
mkdir -p "$HOME" "$TMPDIR"
# Map the generated and XS sources to the debug package.

/bin/sh Configure -des -Dprefix=%{app} -Dsiteprefix=%{app}/site -Dvendorprefix=%{app}/vendor \
  -Dcc="$CC" -Dld="$CC" -Dmake="%{__make}" -Duseshrplib -Dusethreads -Duse64bitint \
  -Dman1dir=%{app}/man/man1 -Dman3dir=%{app}/man/man3 -Doptimize="$CFLAGS" \
  -Dlocincpth=/usr/local/include -Dloclibpth=/usr/local/lib -Uinstallusrbinperl
grep -Fx "cc='$CC'" config.sh
%{__make} -j8

%install
%{daruma_compilers}
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"

unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT
export HOME="$PWD/test-home" TMPDIR="$PWD/test-tmp"
%{__make} install DESTDIR="%{buildroot}"
install -d "%{buildroot}%{_bindir}" "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m644 Artistic Copying "%{buildroot}%{_defaultlicensedir}/%{name}/"
for name in perl perldoc cpan prove h2xs xsubpp; do
  test -x "%{buildroot}%{app}/bin/$name"
  ln -s "%{app}/bin/$name" "%{buildroot}%{_bindir}/$name"
done
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{app}" "%{debug_path}"

# Include original XS lines referenced by generated C debug information.
find . -type f \( -name '*.xs' -o -name '*.xsh' -o -name '*.inc' \) -print > .daruma-xs
%{__tar} -cf .daruma-xs.tar -T .daruma-xs
%{__tar} -xf .daruma-xs.tar -C "%{buildroot}%{debug_path}/source"
# Compiler maps are local to this build, not options for future XS builds.
cfg=$(find "%{buildroot}%{app}/lib" -name Config_heavy.pl -type f)
test -f "$cfg"
sed -i "s| -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source||g" "$cfg"
if grep -F "$PWD" "$cfg"; then exit 1; fi

%check
%{daruma_compilers}
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"

unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT
export HOME="$PWD/test-home" TMPDIR="$PWD/test-tmp" TEST_JOBS=6
%{__make} test_harness

%files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/
%{_bindir}/perl
%{_bindir}/perldoc
%{_bindir}/cpan
%{_bindir}/prove
%{_bindir}/h2xs
%{_bindir}/xsubpp
%{app}/
%exclude %{app}/lib/*/*/CORE/*.h

%files devel
%defattr(-,root,wheel,-)
%{app}/lib/*/*/CORE/*.h

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
