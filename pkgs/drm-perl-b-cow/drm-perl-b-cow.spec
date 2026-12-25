# SPEC file for drm-perl-b-cow
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #208
# https://github.com/Nijida-Studio/Daruma-Project/issues/208

Name:           drm-perl-b-cow
Version:        0.007
Release:        1
Summary:        Perl copy-on-write introspection
License:        Artistic-1.0-Perl OR GPL-1.0-or-later
URL:            https://metacpan.org/dist/B-COW
Source0:        https://cpan.metacpan.org/authors/id/A/AT/ATOOMIC/B-COW-0.007.tar.gz
# Source0 SHA256: 1290daf227e8b09889a31cf182e29106f1cf9f1a4e9bf7752f9de92ed1158b44
Source99:       daruma-dsym-gnu.sh
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}
Requires:       drm-perl = 5.44.0-1
BuildRequires:  drm-perl = 5.44.0-1
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-coreutils
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-perl-devel = 5.44.0-1
Provides:       perl(B::COW) = %{version}
%global perlbin /opt/daruma.opt/perl/bin/perl
%global vendor /opt/daruma.opt/perl/vendor

%description
Perl copy-on-write introspection in the Daruma Perl vendor tree.

%package debug
Summary:        B::COW Mach-O symbols and XS sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles, XS source and generated C for B::COW.

%prep
echo '1290daf227e8b09889a31cf182e29106f1cf9f1a4e9bf7752f9de92ed1158b44  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n B-COW-%{version}

%build
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_MB_OPT_DEFAULT PERL_MM_USE_DEFAULT
export HOME="$PWD/build-home" TMPDIR="$PWD/build-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{perlbin} Makefile.PL INSTALLDIRS=vendor NO_PACKLIST=1 NO_PERLLOCAL=1 OPTIMIZE="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source"
%{__make} -j4

%install
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_MB_OPT_DEFAULT PERL_MM_USE_DEFAULT
export HOME="$PWD/build-home" TMPDIR="$PWD/build-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
/usr/bin/install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 "LICENSE" "%{buildroot}%{_defaultlicensedir}/%{name}/"
# Each distribution owns only its own vendor files, never the entire shared tree.
test -d "%{buildroot}%{vendor}"
find "%{buildroot}%{vendor}" \( -type f -o -type l \) -print | LC_ALL=C sort | sed -E 's|^%{buildroot}||; s|(/man/man[13]/.*\.[13])$|\1*|' > perl.files
test -s perl.files
if grep -E '/(\.packlist|perllocal\.pod)$' perl.files; then exit 1; fi
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{vendor}" "%{debug_path}"
find . -type f -name '*.xs' | while IFS= read -r p; do
  install -d "%{buildroot}%{debug_path}/source/$(dirname "$p")"
  install -m 0644 "$p" "%{buildroot}%{debug_path}/source/$p"
done

%check
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_MB_OPT_DEFAULT PERL_MM_USE_DEFAULT
export HOME="$PWD/build-home" TMPDIR="$PWD/build-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} test

%files -f perl.files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
