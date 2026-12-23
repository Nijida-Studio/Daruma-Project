# SPEC file for daruma-rpm-config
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
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #103
#   https://github.com/Nijida-Studio/Daruma-Project/issues/103
# ODTS Task: #18
#   https://github.com/Nijida-Studio/Daruma-Project/issues/18

Name:           daruma-rpm-config
Version:        0.1.0
Release:        7
Summary:        Daruma RPM configuration
License:        Apache-2.0
BuildArch:      noarch
Source0:        macros.daruma

Requires:       daruma-skeleton

%description
Central RPM macros for the Daruma build environment.

%install
/usr/bin/install -d "%{buildroot}%{etcroot}/macros.d"
/usr/bin/install -m 0644 "%{SOURCE0}" "%{buildroot}%{etcroot}/macros.d/macros.daruma"

%files
%defattr(-,root,wheel,-)
%config(noreplace) %{etcroot}/macros.d/macros.daruma
