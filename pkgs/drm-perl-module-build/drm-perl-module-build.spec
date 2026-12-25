# SPEC file for drm-perl-module-build
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #204
# https://github.com/Nijida-Studio/Daruma-Project/issues/204

Name:           drm-perl-module-build
Version:        0.4234
Release:        1
Summary:        Build and install Perl modules
License:        Artistic-1.0-Perl OR GPL-1.0-or-later
URL:            https://metacpan.org/dist/Module-Build
Source0:        https://cpan.metacpan.org/authors/id/L/LE/LEONT/Module-Build-0.4234.tar.gz
# Source0 SHA256: 66aeac6127418be5e471ead3744648c766bd01482825c5b66652675f2bc86a8f
BuildArch:      noarch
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
Provides:       perl(Module::Build) = %{version}
%global perlbin /opt/daruma.opt/perl/bin/perl
%global vendor /opt/daruma.opt/perl/vendor

%description
Build and install Perl modules in the Daruma Perl vendor tree.

%prep
echo '66aeac6127418be5e471ead3744648c766bd01482825c5b66652675f2bc86a8f  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n Module-Build-%{version}

%build
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_MB_OPT_DEFAULT PERL_MM_USE_DEFAULT
export HOME="$PWD/build-home" TMPDIR="$PWD/build-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{perlbin} Build.PL --installdirs vendor --create_packlist 0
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
