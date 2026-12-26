# SPEC file for drm-shtool
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #170
Name:           drm-shtool
Version:        2.0.8
Release:        1
Summary:        GNU portable shell tool
License:        GPL-2.0-or-later
URL:            https://www.gnu.org/software/shtool/
Source0:        https://ftp.gnu.org/gnu/shtool/shtool-%{version}.tar.gz
Source1:        https://ftp.gnu.org/gnu/shtool/shtool-%{version}.tar.gz.sig
Source2:        shtool-%{version}-gnu-release-key.asc
Patch0:         drm-shtool-2.0.8-darwin-arx.patch
BuildArch:      noarch
Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-perl
Requires:       drm-coreutils
Requires:       drm-sed
Requires:       drm-gawk
Requires:       drm-grep
Requires:       drm-diffutils
Requires:       drm-findutils
Requires:       drm-gzip
Requires:       drm-libarchive
Requires:       drm-file
BuildRequires:  daruma-base-system
BuildRequires:  drm-perl
BuildRequires:  drm-coreutils
BuildRequires:  drm-sed
BuildRequires:  drm-gawk
BuildRequires:  drm-grep
BuildRequires:  drm-diffutils
BuildRequires:  drm-findutils
BuildRequires:  drm-gzip
BuildRequires:  drm-libarchive
BuildRequires:  drm-file
BuildRequires:  drm-patch
BuildRequires:  %{__make}
Provides:       shtool = %{version}-%{release}
%description
GNU portable shell utilities and modular script generator, using native Daruma
GNU utilities and Perl. Architecture-independent shell and Perl scripts.

%prep
printf '%%s  %%s\n' 1298a549416d12af239e9f4e787e6e6509210afb49d5cf28eb6ec4015046ae19 '%{SOURCE0}' | %{_bindir}/sha256sum -c -
printf '%%s  %%s\n' ae407640e11539ff68f3750fb24df93126b0603b41928b0778979886a7aa05dd '%{SOURCE1}' | %{_bindir}/sha256sum -c -
printf '%%s  %%s\n' 8c23c21799a991e9c9e4697a5fa38f45545bb24421602cc52d9a242cc74873d8 '%{SOURCE2}' | %{_bindir}/sha256sum -c -
printf '%%s  %%s\n' a74bbc7471331e0c26dd1afe3fb0430dd7046f1f37f81aa1b40bf70ecfe0f824 '%{PATCH0}' | %{_bindir}/sha256sum -c -
%setup -q -n shtool-%{version}
%{__patch} --batch --fuzz=0 -p1 < '%{PATCH0}'
# Prefer the native Daruma libarchive tar provider.
/usr/bin/sed -i '' 's/tar:gtar,tar/tar:gtar,bsdtar,tar/' sh.tarball

%build
export PATH="%{_bindir}:/opt/daruma.opt/perl/bin:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset PERL5LIB PERL5OPT DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
./configure --prefix="%{_prefix}" --bindir="%{_bindir}" --datadir="%{_datadir}" --mandir="%{_mandir}"
grep -F 'POD2MAN     = /opt/daruma.opt/perl/bin/pod2man' Makefile
%{__make} -j1

%install
export PATH="%{_bindir}:/opt/daruma.opt/perl/bin:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{__make} -j1 install DESTDIR="%{buildroot}"
install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 README NEWS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"

%check
export PATH="%{_bindir}:/opt/daruma.opt/perl/bin:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{__make} -j1 check > daruma-upstream-check.log 2>&1 || { cat daruma-upstream-check.log; exit 1; }
cat daruma-upstream-check.log
# Upstream test.sh always exits zero; enforce its original reported result.
grep -Fx 'OK: passed: 19/19' daruma-upstream-check.log
test "$(grep -c 'ok$' daruma-upstream-check.log)" = 19
if grep -F FAILED daruma-upstream-check.log; then exit 1; fi
"%{buildroot}%{_bindir}/shtool" --version | grep -F 2.0.8
test "$(head -n1 "%{buildroot}%{_bindir}/shtoolize")" = '#!%{_bindir}/perl'

%files
%defattr(-,root,wheel,-)
%{_bindir}/shtool
%{_bindir}/shtoolize
%{_mandir}/man1/shtool*.1*
%{_datadir}/aclocal/shtool.m4
%{_datadir}/shtool/
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
