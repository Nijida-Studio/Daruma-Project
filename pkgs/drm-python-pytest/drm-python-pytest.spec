# SPEC file for drm-python-pytest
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
# ODTS Task: #106
#   https://github.com/Nijida-Studio/Daruma-Project/issues/106

Name:           drm-python-pytest
Version:        9.2.0
Release:        1
Summary:        Python test runner for GCC gcov
License:        MIT
URL:            https://pypi.org/project/pytest/
Source0:        https://files.pythonhosted.org/packages/79/42/bb4641652e58dedeac2ec51abc1f8cae4fee4ec63899a0999016229a0f2a/pytest-%{version}.tar.gz
# Source0 SHA256: 97c4f3b1f3c7414aa36465e09b8220f1d03627993bd51b1282e193753c80557b
%global testsite %{_libdir}/daruma/python

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Requires:       drm-python-iniconfig >= 2
BuildRequires:  drm-python-iniconfig >= 2
Requires:       drm-python-packaging >= 24
BuildRequires:  drm-python-packaging >= 24
Requires:       drm-python-pluggy >= 1.6
BuildRequires:  drm-python-pluggy >= 1.6
Requires:       drm-python-pluggy < 2
BuildRequires:  drm-python-pluggy < 2
Requires:       drm-python-pygments >= 2.15
BuildRequires:  drm-python-pygments >= 2.15

%description
The pytest module for the shared Daruma GCC test environment.

%prep
%setup -q -n pytest-%{version}
# ODTS #106: use the interpreter selected by the GCC test harness.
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
%{_bindir}/python3 -I -X pycache_prefix="$PWD/.build-cache" -m compileall -q src/pytest src/_pytest src/py.py

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
site="%{buildroot}%{testsite}"
meta="$site/pytest-%{version}.dist-info"
install -d "$meta" "%{buildroot}%{_defaultlicensedir}/%{name}"
cp -R src/pytest src/_pytest src/py.py "$site/"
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
import pytest
assert Path(pytest.__file__).is_relative_to("%{buildroot}%{testsite}")
assert version("pytest") == "%{version}"
assert pytest.__version__ == "%{version}"
PY
printf "%%s\n" "def test_probe(): assert 6 * 7 == 42" > test_probe.py
%{_bindir}/python3 -m pytest -p no:cacheprovider -q test_probe.py
rm -f test_probe.py

%files
%defattr(-,root,wheel,-)
%{testsite}/pytest
%{testsite}/_pytest
%{testsite}/py.py
%{testsite}/pytest-%{version}.dist-info/
%license %{_defaultlicensedir}/%{name}/
