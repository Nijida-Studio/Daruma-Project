# SPEC file for drm-perl-test-fatal
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #206
# https://github.com/Nijida-Studio/Daruma-Project/issues/206

Name:           drm-perl-test-fatal
Version:        0.019
Release:        1
Summary:        Test code that throws exceptions
License:        Artistic-1.0-Perl OR GPL-1.0-or-later
URL:            https://metacpan.org/dist/Test-Fatal
Source0:        https://cpan.metacpan.org/authors/id/R/RJ/RJBS/Test-Fatal-0.019.tar.gz
# Source0 SHA256: d8f6b6c87bb399a7d60c295a94a4b741a85b23889cfd6b72f1ff62f0c55cf70b
BuildArch:      noarch
Requires:       drm-perl = 5.44.0-1
BuildRequires:  drm-perl = 5.44.0-1
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-coreutils
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Requires:       drm-perl-try-tiny >= 0.07
BuildRequires:  drm-perl-try-tiny >= 0.07
Provides:       perl(Test::Fatal) = %{version}
%global perlbin /opt/daruma.opt/perl/bin/perl
%global vendor /opt/daruma.opt/perl/vendor

%description
Test code that throws exceptions in the Daruma Perl vendor tree.

%prep
echo 'd8f6b6c87bb399a7d60c295a94a4b741a85b23889cfd6b72f1ff62f0c55cf70b  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n Test-Fatal-%{version}

%build
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_MB_OPT_DEFAULT PERL_MM_USE_DEFAULT
export HOME="$PWD/build-home" TMPDIR="$PWD/build-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{perlbin} Makefile.PL INSTALLDIRS=vendor NO_PACKLIST=1 NO_PERLLOCAL=1
%{__make} -j4

%install
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_MB_OPT_DEFAULT PERL_MM_USE_DEFAULT
export HOME="$PWD/build-home" TMPDIR="$PWD/build-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{__make} install DESTDIR="%{buildroot}"
/usr/bin/install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 "LICENSE" "%{buildroot}%{_defaultlicensedir}/%{name}/"
# Each distribution owns only its own vendor files, never the entire shared tree.
test -d "%{buildroot}%{vendor}"
find "%{buildroot}%{vendor}" \( -type f -o -type l \) -print | LC_ALL=C sort | sed -E 's|^%{buildroot}||; s|(/man/man[13]/.*\.[13])$|\1*|' > perl.files
test -s perl.files
if grep -E '/(\.packlist|perllocal\.pod)$' perl.files; then exit 1; fi

%check
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_MB_OPT_DEFAULT PERL_MM_USE_DEFAULT
export HOME="$PWD/build-home" TMPDIR="$PWD/build-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{__make} test

%files -f perl.files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/
