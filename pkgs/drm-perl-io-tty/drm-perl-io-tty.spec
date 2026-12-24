# SPEC file for drm-perl-io-tty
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
# ODTS Task: #155
#   https://github.com/Nijida-Studio/Daruma-Project/issues/155

Name:           drm-perl-io-tty
Version:        1.31
Release:        1
Summary:        Perl interfaces to pseudo-terminals
License:        Artistic-1.0-Perl OR GPL-1.0-or-later
URL:            https://metacpan.org/dist/IO-Tty
Source0:        https://cpan.metacpan.org/authors/id/T/TO/TODDR/IO-Tty-1.31.tar.gz
# Source0 SHA256: d597af221628571cbecf35b44520148c44798dfc8a9867774e60453f79d25ff7
Source99:       daruma-dsym-gnu.sh
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-perl-devel = 5.44.0-1
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}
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
Perl interfaces to pseudo-terminals in the Daruma Perl vendor tree.

%package debug
Summary:        IO::Tty Mach-O symbols and XS sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching debug information, XS source and generated C for IO::Tty.

%prep
echo 'd597af221628571cbecf35b44520148c44798dfc8a9867774e60453f79d25ff7  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n IO-Tty-%{version}

%build
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_MB_OPT_DEFAULT PERL_MM_USE_DEFAULT
export HOME="$PWD/build-home" TMPDIR="$PWD/build-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{perlbin} -MConfig -e 'print "$^X $^V $Config{vendorarch} $Config{vendorlib}\n"'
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
install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{vendor}" "%{debug_path}"
install -m 0644 Tty.xs "%{buildroot}%{debug_path}/source/"

%check
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_MB_OPT_DEFAULT PERL_MM_USE_DEFAULT
export HOME="$PWD/build-home" TMPDIR="$PWD/build-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} test

%files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/
%{vendor}/

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
