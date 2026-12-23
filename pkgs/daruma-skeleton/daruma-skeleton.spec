# SPEC file for daruma-skeleton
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
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #15
#   https://github.com/Nijida-Studio/Daruma-Project/issues/15

Name:           daruma-skeleton
Version:        0.1.0
Release:        3
Summary:        Daruma base filesystem layout
License:        MIT
BuildArch:      noarch

%description
Base filesystem hierarchy for the Daruma RPM-based system on macOS.

%prep
# Nothing to prepare.

%build
# Nothing to build.

%install
rm -rf %{buildroot}

mkdir -p %{buildroot}/opt/daruma.org/rpm/build/BUILD
mkdir -p %{buildroot}/opt/daruma.org/rpm/build/BUILDROOT
mkdir -p %{buildroot}/opt/daruma.org/rpm/build/RPMS
mkdir -p %{buildroot}/opt/daruma.org/rpm/build/SOURCES
mkdir -p %{buildroot}/opt/daruma.org/rpm/build/SPECS
mkdir -p %{buildroot}/opt/daruma.org/rpm/build/SRPMS
mkdir -p %{buildroot}/opt/daruma.org/tools
mkdir -p %{buildroot}/opt/daruma.org/logs

mkdir -p %{buildroot}/opt/daruma.opt

mkdir -p %{buildroot}/var/opt/daruma/rpm/db
mkdir -p %{buildroot}/var/opt/daruma/rpm/tmp
mkdir -p %{buildroot}/var/opt/daruma/cache
mkdir -p %{buildroot}/var/opt/daruma/logs

mkdir -p %{buildroot}/etc/opt/daruma.org.d/repos.d
mkdir -p %{buildroot}/etc/opt/daruma.org.d/macros.d
mkdir -p %{buildroot}/etc/opt/daruma.opt.d

mkdir -p %{buildroot}/usr/local
mkdir -p %{buildroot}/usr/local/bin
mkdir -p %{buildroot}/usr/local/etc
mkdir -p %{buildroot}/usr/local/games
mkdir -p %{buildroot}/usr/local/include
mkdir -p %{buildroot}/usr/local/lib
mkdir -p %{buildroot}/usr/local/man
mkdir -p %{buildroot}/usr/local/sbin
mkdir -p %{buildroot}/usr/local/share
mkdir -p %{buildroot}/usr/local/share/doc
mkdir -p %{buildroot}/usr/local/share/licenses
mkdir -p %{buildroot}/usr/local/share/man
mkdir -p %{buildroot}/usr/local/share/misc
mkdir -p %{buildroot}/usr/local/src

%files
%dir /opt/daruma.org
%dir /opt/daruma.org/rpm
%dir /opt/daruma.org/rpm/build
%dir /opt/daruma.org/rpm/build/BUILD
%dir /opt/daruma.org/rpm/build/BUILDROOT
%dir /opt/daruma.org/rpm/build/RPMS
%dir /opt/daruma.org/rpm/build/SOURCES
%dir /opt/daruma.org/rpm/build/SPECS
%dir /opt/daruma.org/rpm/build/SRPMS
%dir /opt/daruma.org/tools
%dir /opt/daruma.org/logs

%dir /opt/daruma.opt

%dir /var/opt/daruma
%dir /var/opt/daruma/rpm
%dir /var/opt/daruma/rpm/db
%dir /var/opt/daruma/rpm/tmp
%dir /var/opt/daruma/cache
%dir /var/opt/daruma/logs

%dir /etc/opt/daruma.org.d
%dir /etc/opt/daruma.org.d/repos.d
%dir /etc/opt/daruma.org.d/macros.d
%dir /etc/opt/daruma.opt.d

%attr(0755,root,wheel) %dir /usr/local
%attr(0755,root,wheel) %dir /usr/local/bin
%attr(0755,root,wheel) %dir /usr/local/etc
%attr(0755,root,wheel) %dir /usr/local/games
%attr(0755,root,wheel) %dir /usr/local/include
%attr(0755,root,wheel) %dir /usr/local/lib
%attr(0755,root,wheel) %dir /usr/local/man
%attr(0755,root,wheel) %dir /usr/local/sbin
%attr(0755,root,wheel) %dir /usr/local/share
%attr(0755,root,wheel) %dir /usr/local/share/doc
%attr(0755,root,wheel) %dir /usr/local/share/licenses
%attr(0755,root,wheel) %dir /usr/local/share/man
%attr(0755,root,wheel) %dir /usr/local/share/misc
%attr(0755,root,wheel) %dir /usr/local/src
