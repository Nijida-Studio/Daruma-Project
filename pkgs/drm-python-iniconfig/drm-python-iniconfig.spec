# SPEC file for drm-python-iniconfig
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
# ODTS Task: #112
#   https://github.com/Nijida-Studio/Daruma-Project/issues/112

Name:           drm-python-iniconfig
Version:        2.3.1
Release:        1
Summary:        Python INI configuration parser
License:        MIT
URL:            https://pypi.org/project/iniconfig/
Source0:        https://files.pythonhosted.org/packages/01/e1/2069291243c926a2ff1cd706c7f3eeb9b62144bf60f77c9fb9ff2fb26bd3/iniconfig-%{version}.tar.gz
# Source0 SHA256: 67f4b9c50da0dedf52af349e7749a80a9057a5031199791b906c3bb3ae878960
%global testsite %{_libdir}/daruma/python

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}

%description
The iniconfig module for the shared Daruma GCC test environment.

%prep
%setup -q -n iniconfig-%{version}
# ODTS #112: use the interpreter selected by the GCC test harness.
%{_bindir}/python3 -I -c 'import sys; assert sys.version_info >= (3, 10)'
%build
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-L%{_libdir}"
export CFLAGS="-O2 -std=gnu17"
# The pure Python release contains the generated sources and metadata.
grep -Fx 'Version: %{version}' PKG-INFO
%{_bindir}/python3 -I -X pycache_prefix="$PWD/.build-cache" -m compileall -q src/iniconfig

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
site="%{buildroot}%{testsite}"
meta="$site/iniconfig-%{version}.dist-info"
install -d "$meta" "%{buildroot}%{_defaultlicensedir}/%{name}"
cp -R src/iniconfig "$site/"
install -m 0644 PKG-INFO "$meta/METADATA"
install -m 0644 LICENSE* "%{buildroot}%{_defaultlicensedir}/%{name}/"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="%{buildroot}%{testsite}:%{testsite}"
cd "%{buildroot}"
%{_bindir}/python3 -P - <<'PY'
from importlib.metadata import version
from pathlib import Path
import iniconfig
assert Path(iniconfig.__file__).is_relative_to("%{buildroot}%{testsite}")
assert version("iniconfig") == "%{version}"
from iniconfig import IniConfig
assert IniConfig("test.ini", data="[test]\nvalue=42")["test"]["value"] == "42"
PY

%files
%defattr(-,root,wheel,-)
%{testsite}/iniconfig
%{testsite}/iniconfig-%{version}.dist-info/
%license %{_defaultlicensedir}/%{name}/
