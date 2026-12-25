# SPEC file for drm-perl-file-find-rule
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #201
# https://github.com/Nijida-Studio/Daruma-Project/issues/201

Name:           drm-perl-file-find-rule
Version:        0.35
Release:        1
Summary:        Rule-based file discovery in Perl
License:        Artistic-1.0-Perl OR GPL-1.0-or-later
URL:            https://metacpan.org/dist/File-Find-Rule
Source0:        https://cpan.metacpan.org/authors/id/R/RC/RCLAMP/File-Find-Rule-0.35.tar.gz
# Source0 SHA256: 2bd556289a6d44ad2ee74803258bb0b0050d246f1e81caab0b263c303acf0c82
BuildArch:      noarch
Requires:       drm-perl = 5.44.0-1
BuildRequires:  drm-perl = 5.44.0-1
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-coreutils
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Requires:       drm-perl-number-compare
BuildRequires:  drm-perl-number-compare
Requires:       drm-perl-text-glob >= 0.07
BuildRequires:  drm-perl-text-glob >= 0.07
Provides:       perl(File::Find::Rule) = %{version}
%global perlbin /opt/daruma.opt/perl/bin/perl
%global vendor /opt/daruma.opt/perl/vendor

%description
Rule-based file discovery in Perl in the Daruma Perl vendor tree.

%prep
echo '2bd556289a6d44ad2ee74803258bb0b0050d246f1e81caab0b263c303acf0c82  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n File-Find-Rule-%{version}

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
/usr/bin/install -m 0644 "lib/File/Find/Rule.pm" "%{buildroot}%{_defaultlicensedir}/%{name}/"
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
