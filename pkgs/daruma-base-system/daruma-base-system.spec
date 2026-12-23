# SPEC file for daruma-base-system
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
# ODTS Task: #12
#   https://github.com/Nijida-Studio/Daruma-Project/issues/12

%global daruma_host_tools %{shrink: \
    /bin/sh /bin/bash /usr/bin/env \
    /usr/bin/awk /usr/bin/sed /usr/bin/grep \
    /usr/bin/make /usr/bin/install /usr/bin/tar /usr/bin/gzip \
    /usr/bin/cmp /usr/bin/find /usr/bin/perl /usr/bin/uname \
    /usr/bin/clang /usr/bin/clang++ /usr/bin/xcrun \
    /usr/bin/lipo /usr/bin/otool \
    /usr/sbin/dseditgroup /usr/sbin/sysctl \
    /bin/chmod /bin/cp /bin/ln /bin/mkdir /bin/mv /bin/rm \
    /usr/bin/mktemp \
}

Name:           daruma-base-system
Version:        0.1.0
Release:        3
Summary:        macOS host capabilities for Daruma
License:        Apache-2.0
BuildArch:      noarch

Requires:       daruma-skeleton
Provides:       %{daruma_host_tools}

%description
Records the macOS host tools required by Daruma packages as RPM capabilities.
This package installs and owns no files.

%check
for tool in %{daruma_host_tools}; do
    if [ ! -x "$tool" ]; then
        printf 'Missing macOS host tool: %s\n' "$tool" >&2
        exit 1
    fi
done

%files
