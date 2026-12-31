# Daruma – a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #358
#   https://github.com/Nijida-Studio/Daruma-Project/issues/358
# Exact upstream release revision: 3895f9829fc0e51882981773a823a658eb1d1636 (signed tag and commit, verified; 516 shared source files exact)
%global app /opt/daruma.opt/python
%global python %{app}/bin/python3
%global pythonsite %{app}/lib/python3.15/site-packages
%global testsite %{_libdir}/daruma/python
Name:           drm-python-setuptools
Version:        84.2.1
Release:        1
Summary:        Python package build backend and native extension builder
License:        MIT AND Apache-2.0 AND LGPL-3.0-or-later
URL:            https://setuptools.pypa.io/
Source0:        https://files.pythonhosted.org/packages/70/b3/c19426f783614d625699a4b247faf628ea9ab1db228674491767b417f9e1/setuptools-84.2.1.tar.gz
# SHA256: 3ff8b3b5492a0aa66960f4419365a86b84e013070d4313e4d4a6894f5d64d6bc

Requires:       daruma-skeleton
Requires:       drm-python >= 3.15
Requires:       drm-python < 3.16
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-python >= 3.15
BuildRequires:  drm-python < 3.16
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
BuildRequires:  drm-python-pytest >= 6
BuildRequires:  drm-python-packaging >= 26.3
BuildRequires:  drm-python-virtualenv
BuildRequires:  drm-python-wheel >= 0.44
BuildRequires:  drm-python-jaraco-envs >= 2.2
BuildRequires:  drm-python-jaraco-path >= 3.7.2
BuildRequires:  drm-python-path
BuildRequires:  drm-python-jaraco-test >= 5.5
BuildRequires:  drm-python-jaraco-develop >= 7.21
BuildRequires:  drm-python-pytest-xdist >= 3
BuildRequires:  drm-python-build >= 1.0.3
BuildRequires:  drm-python-filelock >= 3.4
BuildRequires:  drm-python-ini2toml >= 0.14
BuildRequires:  drm-python-tomli-w >= 1
BuildRequires:  drm-python-pytest-timeout
BuildRequires:  drm-python-pytest-perf
BuildRequires:  drm-python-pytest-home >= 0.5
BuildRequires:  drm-python-pytest-subprocess
BuildRequires:  drm-python-pyproject-hooks
BuildRequires:  drm-python-coverage

%description
Python package build backend and native extension builder for native Daruma Python 3.15. Source release is pinned and
cross-compared against its official upstream release revision. Runtime
files are staged exclusively in the native Daruma Python installation.
The unchanged original test suite is part of package acceptance.

%prep
printf '%%s  %%s\n' 3ff8b3b5492a0aa66960f4419365a86b84e013070d4313e4d4a6894f5d64d6bc '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n setuptools-84.2.1
%{python} -B -I -c 'import sys,sysconfig; assert sys.version_info[:2]==(3,15); assert sysconfig.get_path("purelib")=="%{pythonsite}"'

%build
export PATH="%{app}/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
unset PYTHONPATH PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# Use the actual self-contained, original PEP 517 backend from source (build-system.requires=[]).
mkdir -p "$PWD/.daruma-wheel"
PYTHONPATH="$PWD" %{python} -B -P -c 'from pathlib import Path; import setuptools; from setuptools.build_meta import build_wheel; assert Path(setuptools.__file__).is_relative_to(Path.cwd()); print(build_wheel(str(Path(".daruma-wheel").resolve())))'

%install
# Wheel is locally built from the hash-pinned source, not a downloaded binary.
site="%{buildroot}%{pythonsite}"
install -d "$site" "%{buildroot}%{_defaultlicensedir}/%{name}"
%{python} -B -I -m zipfile -e ".daruma-wheel/setuptools-%{version}-py3-none-any.whl" "$site"
install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"

%check
export PATH="%{app}/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
export PYTHONPATH="%{buildroot}%{pythonsite}:%{testsite}"
unset PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
mkdir -p "$HOME" "$TMPDIR"
# Upstream's original default pytest config imports coverage.exceptions and
# the fixtures require jaraco.path, path, build, virtualenv and the test extras.
# Current missing providers are intentional hard acceptance blockers.
export PRE_BUILT_SETUPTOOLS_WHEEL="$PWD/.daruma-wheel/setuptools-%{version}-py3-none-any.whl"
export PRE_BUILT_SETUPTOOLS_SDIST="%{SOURCE0}"
%{python} -B -P -m pytest
cd "$TMPDIR"
%{python} -B -S -c 'import site,sys; site.addsitedir("%{buildroot}%{pythonsite}"); from pathlib import Path; import setuptools,setuptools.build_meta; assert Path(setuptools.__file__).is_relative_to("%{buildroot}%{pythonsite}"); assert setuptools.__version__=="%{version}"'

%files
%defattr(-,root,wheel,-)
%{pythonsite}/setuptools/
%{pythonsite}/_distutils_hack/
%{pythonsite}/distutils-precedence.pth
%{pythonsite}/setuptools-%{version}.dist-info/
%license %{_defaultlicensedir}/%{name}/LICENSE
