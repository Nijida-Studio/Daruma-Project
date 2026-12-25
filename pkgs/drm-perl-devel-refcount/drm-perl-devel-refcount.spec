# SPEC file for drm-perl-devel-refcount
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #200
# https://github.com/Nijida-Studio/Daruma-Project/issues/200

Name:           drm-perl-devel-refcount
Version:        0.10
Release:        1
Summary:        Inspect Perl reference counts
License:        Artistic-1.0-Perl OR GPL-1.0-or-later
URL:            https://metacpan.org/dist/Devel-Refcount
Source0:        https://cpan.metacpan.org/authors/id/P/PE/PEVANS/Devel-Refcount-0.10.tar.gz
# Source0 SHA256: b654d46963d1a881426ba15994f28f52eb839b0d135bf239b4d1bf38b1caca4a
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
BuildRequires:  drm-perl-module-build
BuildRequires:  drm-perl-test-fatal
Provides:       perl(Devel::Refcount) = %{version}
%global perlbin /opt/daruma.opt/perl/bin/perl
%global vendor /opt/daruma.opt/perl/vendor

%description
Inspect Perl reference counts in the Daruma Perl vendor tree.

%package debug
Summary:        Devel::Refcount Mach-O symbols and XS sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles, XS source and generated C for Devel::Refcount.

%prep
echo 'b654d46963d1a881426ba15994f28f52eb839b0d135bf239b4d1bf38b1caca4a  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n Devel-Refcount-%{version}

%build
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_MB_OPT_DEFAULT PERL_MM_USE_DEFAULT
export HOME="$PWD/build-home" TMPDIR="$PWD/build-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{perlbin} Build.PL --installdirs vendor --create_packlist 0 --extra_compiler_flags "-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source"
%{perlbin} Build

%install
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_MB_OPT_DEFAULT PERL_MM_USE_DEFAULT
export HOME="$PWD/build-home" TMPDIR="$PWD/build-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{perlbin} Build install --destdir "%{buildroot}" --create_packlist 0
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
%{perlbin} Build test

%files -f perl.files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
