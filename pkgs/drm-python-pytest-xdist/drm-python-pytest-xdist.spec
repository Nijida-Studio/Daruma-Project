# Daruma – a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #360
#   https://github.com/Nijida-Studio/Daruma-Project/issues/360
# Exact upstream release revision: eae98fc024afc71960898c68f69fd5f39d6662e1 (unsigned tag and commit; source/test bytes match, only archival metadata generated)
%global app /opt/daruma.opt/python
%global python %{app}/bin/python3
%global pythonsite %{app}/lib/python3.15/site-packages
%global testsite %{_libdir}/daruma/python
Name:           drm-python-pytest-xdist
Version:        3.9.0
Release:        1
Summary:        Distributed pytest plugin
License:        MIT
URL:            https://pytest-xdist.readthedocs.io/
Source0:        https://files.pythonhosted.org/packages/c4/b3/4ffa3bf16345aa32a161d0cc68de837fb9a01824e37d855d6bedbe5ee57c/pytest_xdist-3.9.0.tar.gz
# SHA256: be6fc4abb8221993f209b7b10ff02a00c98c42b14cf891b917bd56910ac2d1c8

Requires:       daruma-skeleton
Requires:       drm-python >= 3.15
Requires:       drm-python < 3.16
Requires:       drm-python-pytest >= 7
Requires:       drm-python-pluggy >= 1.2
Requires:       drm-python-execnet >= 2.1
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-python >= 3.15
BuildRequires:  drm-python < 3.16
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
BuildRequires:  drm-python-pytest >= 7
BuildRequires:  drm-python-pluggy >= 1.2
BuildRequires:  drm-python-execnet >= 2.1
BuildRequires:  drm-python-filelock

%description
Distributed pytest plugin for native Daruma Python 3.15. Source release is pinned and
cross-compared against its official upstream release revision. Runtime
files are staged exclusively in the native Daruma Python installation.
The unchanged original test suite is part of package acceptance.

%prep
printf '%%s  %%s\n' be6fc4abb8221993f209b7b10ff02a00c98c42b14cf891b917bd56910ac2d1c8 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n pytest_xdist-3.9.0
%{python} -B -I -c 'import sys,sysconfig; assert sys.version_info[:2]==(3,15); assert sysconfig.get_path("purelib")=="%{pythonsite}"'

%build
export PATH="%{app}/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
unset PYTHONPATH PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# Source release contains upstream setuptools-scm generated _version.py.
%{python} -I -X pycache_prefix="$PWD/.build-cache" -m compileall -q src/xdist

%install
site="%{buildroot}%{pythonsite}"
meta="$site/pytest_xdist-%{version}.dist-info"
install -d "$site" "$meta" "%{buildroot}%{_defaultlicensedir}/%{name}"
cp -R src/xdist "$site/"
install -m 0644 PKG-INFO "$meta/METADATA"
install -m 0644 src/pytest_xdist.egg-info/entry_points.txt "$meta/entry_points.txt"
install -m 0644 src/pytest_xdist.egg-info/top_level.txt "$meta/top_level.txt"
install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"

%check
export PATH="%{app}/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
export PYTHONPATH="%{buildroot}%{pythonsite}:%{testsite}"
unset PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
mkdir -p "$HOME" "$TMPDIR"
# Original ordinary pytest suite; test-only filelock is a hard provider.
# Optional psutil-specific selection remains a separately recorded follow-up.
%{python} -B -P -c 'import filelock'
%{python} -B -P -m pytest
cd "$TMPDIR"
%{python} -B -P -c 'from pathlib import Path; import xdist,importlib.metadata; assert Path(xdist.__file__).is_relative_to("%{buildroot}%{pythonsite}"); assert importlib.metadata.version("pytest-xdist")=="%{version}"'
printf '%%s\n' 'def test_probe(): assert 6*7==42' > test_probe.py
%{python} -B -P -m pytest -n 1 -q test_probe.py

%files
%defattr(-,root,wheel,-)
%{pythonsite}/xdist/
%{pythonsite}/pytest_xdist-%{version}.dist-info/
%license %{_defaultlicensedir}/%{name}/LICENSE
