# Daruma – a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #359
#   https://github.com/Nijida-Studio/Daruma-Project/issues/359
# Exact upstream release revision: 9313ece783ba2bd565eb1a2a8a71be441af56199 (commit signature verified; all common source/test files identical)
%global app /opt/daruma.opt/python
%global python %{app}/bin/python3
%global pythonsite %{app}/lib/python3.15/site-packages
%global testsite %{_libdir}/daruma/python
Name:           drm-python-execnet
Version:        2.1.2
Release:        1
Summary:        Python subprocess and gateway communication helper
License:        MIT
URL:            https://execnet.readthedocs.io/
Source0:        https://files.pythonhosted.org/packages/bf/89/780e11f9588d9e7128a3f87788354c7946a9cbb1401ad38a48c4db9a4f07/execnet-2.1.2.tar.gz
# SHA256: 63d83bfdd9a23e35b9c6a3261412324f964c2ec8dcd8d3c6916ee9373e0befcd

Requires:       daruma-skeleton
Requires:       drm-python >= 3.15
Requires:       drm-python < 3.16
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-python >= 3.15
BuildRequires:  drm-python < 3.16
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
BuildRequires:  drm-python-pytest
BuildRequires:  drm-python-pytest-timeout

%description
Python subprocess and gateway communication helper for native Daruma Python 3.15. Source release is pinned and
cross-compared against its official upstream release revision. Runtime
files are staged exclusively in the native Daruma Python installation.
The unchanged original test suite is part of package acceptance.

%prep
printf '%%s  %%s\n' 63d83bfdd9a23e35b9c6a3261412324f964c2ec8dcd8d3c6916ee9373e0befcd '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n execnet-2.1.2
%{python} -B -I -c 'import sys,sysconfig; assert sys.version_info[:2]==(3,15); assert sysconfig.get_path("purelib")=="%{pythonsite}"'

%build
export PATH="%{app}/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
unset PYTHONPATH PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# Upstream sdist already contains generated version.py, pure Python modules and py.typed.
%{python} -I -X pycache_prefix="$PWD/.build-cache" -m compileall -q src/execnet

%install
site="%{buildroot}%{pythonsite}"
meta="$site/execnet-%{version}.dist-info"
install -d "$site" "$meta" "%{buildroot}%{_defaultlicensedir}/%{name}"
cp -R src/execnet "$site/"
install -m 0644 PKG-INFO "$meta/METADATA"
install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"

%check
export PATH="%{app}/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
export PYTHONPATH="%{buildroot}%{pythonsite}:%{testsite}"
unset PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
mkdir -p "$HOME" "$TMPDIR"
# Original tox command: python -m pytest testing; timeout plugin is upstream dependency.
%{python} -B -P -c 'import pytest_timeout'
%{python} -B -P -m pytest testing
cd "$TMPDIR"
%{python} -B -P -c 'from pathlib import Path; import execnet; assert Path(execnet.__file__).is_relative_to("%{buildroot}%{pythonsite}"); assert execnet.__version__=="%{version}"; g=execnet.makegateway("popen//python=%{python}"); c=g.remote_exec("channel.send(6*7)"); assert c.receive()==42; g.exit()'

%files
%defattr(-,root,wheel,-)
%{pythonsite}/execnet/
%{pythonsite}/execnet-%{version}.dist-info/
%license %{_defaultlicensedir}/%{name}/LICENSE
