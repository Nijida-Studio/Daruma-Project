# Daruma – a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: pending authorized issue creation
# Exact upstream release revision: ddabc934535081a5bf9ba7c9ca5b494aeaf8f665 (commit signature verified; source/test contents exact, setup.cfg generated formatting and egg_info only)
%global app /opt/daruma.opt/python
%global python %{app}/bin/python3
%global pythonsite %{app}/lib/python3.15/site-packages
%global testsite %{_libdir}/daruma/python
Name:           drm-python-pytest-timeout
Version:        2.4.0
Release:        1
Summary:        Timeout enforcement plugin for pytest
License:        MIT
URL:            https://github.com/pytest-dev/pytest-timeout
Source0:        https://files.pythonhosted.org/packages/ac/82/4c9ecabab13363e72d880f2fb504c5f750433b2b6f16e99f4ec21ada284c/pytest_timeout-2.4.0.tar.gz
# SHA256: 7e68e90b01f9eff71332b25001f85c75495fc4e3a836701876183c4bcfd0540a

Requires:       daruma-skeleton
Requires:       drm-python >= 3.15
Requires:       drm-python < 3.16
Requires:       drm-python-pytest >= 7
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-python >= 3.15
BuildRequires:  drm-python < 3.16
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
BuildRequires:  drm-python-pytest >= 7
BuildRequires:  drm-python-pytest-cov
BuildRequires:  drm-python-ipdb
BuildRequires:  drm-python-pytest-github-actions-annotate-failures
BuildRequires:  drm-python-pexpect
BuildRequires:  drm-python-ptyprocess

%description
Timeout enforcement plugin for pytest for native Daruma Python 3.15. Source release is pinned and
cross-compared against its official upstream release revision. Runtime
files are staged exclusively in the native Daruma Python installation.
The unchanged original test suite is part of package acceptance.

%prep
printf '%%s  %%s\n' 7e68e90b01f9eff71332b25001f85c75495fc4e3a836701876183c4bcfd0540a '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n pytest_timeout-2.4.0
%{python} -B -I -c 'import sys,sysconfig; assert sys.version_info[:2]==(3,15); assert sysconfig.get_path("purelib")=="%{pythonsite}"'

%build
export PATH="%{app}/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
unset PYTHONPATH PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{python} -I -X pycache_prefix="$PWD/.build-cache" -m compileall -q pytest_timeout.py

%install
site="%{buildroot}%{pythonsite}"
meta="$site/pytest_timeout-%{version}.dist-info"
install -d "$site" "$meta" "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 pytest_timeout.py "$site/"
install -m 0644 PKG-INFO "$meta/METADATA"
install -m 0644 pytest_timeout.egg-info/entry_points.txt "$meta/entry_points.txt"
install -m 0644 pytest_timeout.egg-info/top_level.txt "$meta/top_level.txt"
install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"

%check
export PATH="%{app}/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
export PYTHONPATH="%{buildroot}%{pythonsite}:%{testsite}"
unset PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
mkdir -p "$HOME" "$TMPDIR"
# Original ordinary pytest suite; pytester's spawn_pytest requires pexpect.
%{python} -B -P -c 'import pexpect,ptyprocess,pytest_cov,ipdb'
%{python} -B -P -m pytest
cd "$TMPDIR"
%{python} -B -P -c 'from pathlib import Path; import pytest_timeout,importlib.metadata; assert Path(pytest_timeout.__file__).is_relative_to("%{buildroot}%{pythonsite}"); assert importlib.metadata.version("pytest-timeout")=="%{version}"'
printf '%%s\n' 'def test_probe(): assert 6*7==42' > test_probe.py
%{python} -B -P -m pytest --timeout=2 -q test_probe.py

%files
%defattr(-,root,wheel,-)
%{pythonsite}/pytest_timeout.py
%{pythonsite}/pytest_timeout-%{version}.dist-info/
%license %{_defaultlicensedir}/%{name}/LICENSE
