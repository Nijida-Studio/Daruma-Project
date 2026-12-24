# SPEC file for drm-perl-expect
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
# ODTS Task: #156
#   https://github.com/Nijida-Studio/Daruma-Project/issues/156

Name:           drm-perl-expect
Version:        1.38
Release:        1
Summary:        Interactive process control for Perl
License:        Artistic-1.0-Perl OR GPL-1.0-or-later
URL:            https://metacpan.org/dist/Expect
Source0:        https://cpan.metacpan.org/authors/id/J/JA/JACOBY/Expect-1.38.tar.gz
# Source0 SHA256: 7b1048335f327958903867cea079dc072ea07f4eafae1b40c2e6f25db21686c0
BuildArch:      noarch
Requires:       drm-perl-io-tty >= 1.11
BuildRequires:  drm-perl-io-tty >= 1.11
Requires:       drm-perl = 5.44.0-1
BuildRequires:  drm-perl = 5.44.0-1
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-coreutils
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
%global perlbin /opt/daruma.opt/perl/bin/perl
%global vendor /opt/daruma.opt/perl/vendor

%description
Interactive process control for Perl in the Daruma Perl vendor tree.

%prep
echo '7b1048335f327958903867cea079dc072ea07f4eafae1b40c2e6f25db21686c0  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n Expect-%{version}

%build
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_MB_OPT_DEFAULT PERL_MM_USE_DEFAULT
export HOME="$PWD/build-home" TMPDIR="$PWD/build-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{perlbin} -MConfig -e 'print "$^X $^V $Config{vendorarch} $Config{vendorlib}\n"'
%{perlbin} Makefile.PL INSTALLDIRS=vendor NO_PACKLIST=1 NO_PERLLOCAL=1
%{__make} -j4

%install
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_MB_OPT_DEFAULT PERL_MM_USE_DEFAULT
export HOME="$PWD/build-home" TMPDIR="$PWD/build-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{__make} install DESTDIR="%{buildroot}"
install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/"

%check
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_MB_OPT_DEFAULT PERL_MM_USE_DEFAULT
export HOME="$PWD/build-home" TMPDIR="$PWD/build-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{__make} test

%files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/
%{vendor}/lib/vendor_perl/5.44.0/Expect.pm
%{vendor}/man/man3/Expect.3*
