# Daruma – a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #361
#   https://github.com/Nijida-Studio/Daruma-Project/issues/361
# Exact upstream release revision: aab3a1e8f899584b9b31a56daf9f61cdc206a088 (unsigned commit; source/test bytes exact, sdist setup.cfg has generated egg_info metadata only)
%global app /opt/daruma.opt/python
%global python %{app}/bin/python3
%global pythonsite %{app}/lib/python3.15/site-packages
%global testsite %{_libdir}/daruma/python
Name:           drm-python-pytest-instafail
Version:        0.5.0
Release:        1
Summary:        Immediate failure report plugin for pytest
License:        BSD-3-Clause
URL:            https://github.com/pytest-dev/pytest-instafail
Source0:        https://files.pythonhosted.org/packages/86/bd/e0ba6c3cd20b9aa445f0af229f3a9582cce589f083537978a23e6f14e310/pytest-instafail-0.5.0.tar.gz
# SHA256: 33a606f7e0c8e646dc3bfee0d5e3a4b7b78ef7c36168cfa1f3d93af7ca706c9e

Requires:       daruma-skeleton
Requires:       drm-python >= 3.15
Requires:       drm-python < 3.16
Requires:       drm-python-pytest >= 5
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-python >= 3.15
BuildRequires:  drm-python < 3.16
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
BuildRequires:  drm-python-pytest >= 5
BuildRequires:  drm-python-pytest-xdist
BuildRequires:  drm-python-pexpect
BuildRequires:  drm-python-ptyprocess

%description
Immediate failure report plugin for pytest for native Daruma Python 3.15. Source release is pinned and
cross-compared against its official upstream release revision. Runtime
files are staged exclusively in the native Daruma Python installation.
The unchanged original test suite is part of package acceptance.

%prep
printf '%%s  %%s\n' 33a606f7e0c8e646dc3bfee0d5e3a4b7b78ef7c36168cfa1f3d93af7ca706c9e '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n pytest-instafail-0.5.0
%{python} -B -I -c 'import sys,sysconfig; assert sys.version_info[:2]==(3,15); assert sysconfig.get_path("purelib")=="%{pythonsite}"'

%build
export PATH="%{app}/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
unset PYTHONPATH PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{python} -I -X pycache_prefix="$PWD/.build-cache" -m compileall -q pytest_instafail.py

%install
site="%{buildroot}%{pythonsite}"
meta="$site/pytest_instafail-%{version}.dist-info"
install -d "$site" "$meta" "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 pytest_instafail.py "$site/"
install -m 0644 PKG-INFO "$meta/METADATA"
install -m 0644 pytest_instafail.egg-info/entry_points.txt "$meta/entry_points.txt"
install -m 0644 pytest_instafail.egg-info/top_level.txt "$meta/top_level.txt"
install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"

%check
export PATH="%{app}/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
export PYTHONPATH="%{buildroot}%{pythonsite}:%{testsite}"
unset PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
mkdir -p "$HOME" "$TMPDIR"
# Original ordinary pytest suite; pytester's spawn_pytest requires pexpect.
%{python} -B -P -c 'import pexpect,ptyprocess,xdist'
%{python} -B -P -m pytest
cd "$TMPDIR"
%{python} -B -P -c 'from pathlib import Path; import pytest_instafail,importlib.metadata; assert Path(pytest_instafail.__file__).is_relative_to("%{buildroot}%{pythonsite}"); assert importlib.metadata.version("pytest-instafail")=="%{version}"'
printf '%%s\n' 'def test_probe(): assert 6*7==42' > test_probe.py
%{python} -B -P -m pytest --instafail -q test_probe.py

%files
%defattr(-,root,wheel,-)
%{pythonsite}/pytest_instafail.py
%{pythonsite}/pytest_instafail-%{version}.dist-info/
%license %{_defaultlicensedir}/%{name}/LICENSE
