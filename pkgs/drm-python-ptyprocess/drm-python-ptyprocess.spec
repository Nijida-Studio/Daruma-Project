# Daruma – a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: pending
# Official PyPI sdist and upstream tag 0.7.0 at ee54ae2ee6bdd1e9f040dac79d799ae5b178e8fe; module and test source files match byte for byte.
%global app /opt/daruma.opt/python
%global python %{app}/bin/python3
%global pythonsite %{app}/lib/python3.15/site-packages
%global testsite %{_libdir}/daruma/python
Name:           drm-python-ptyprocess
Version:        0.7.0
Release:        1
Summary:        Python subprocess interface for pseudo-terminals
License:        ISC
URL:            https://github.com/pexpect/ptyprocess
Source0:        https://files.pythonhosted.org/packages/20/e5/16ff212c1e452235a90aeb09066144d0c5a6a8c0834397e03f5224495c4e/ptyprocess-%{version}.tar.gz
# SHA256: 5c5d0a3b48ceee0b48485e0c26037c0acd7d29765ca3fbb5cb3831d347423220
Patch0:         ptyprocess-a443129.patch
# SHA256: 17c362f27b2f6a8020ea64b6de7e1c2c2e95e83932c1683aa78cd973e184777e

Requires:       daruma-skeleton
Requires:       drm-python >= 3.15
Requires:       drm-python < 3.16
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-python >= 3.15
BuildRequires:  drm-python < 3.16
BuildRequires:  drm-python-pytest
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}

%description
Ptyprocess provides a Python interface to run a subprocess in a pseudo-terminal.
This package supplies the native Daruma Python 3.15 installation and the
Pexpect test toolchain. Original sources and original tests are preserved.

%prep
printf '%%s  %%s\n' 5c5d0a3b48ceee0b48485e0c26037c0acd7d29765ca3fbb5cb3831d347423220 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n ptyprocess-%{version}
printf '%%s  %%s\n' 17c362f27b2f6a8020ea64b6de7e1c2c2e95e83932c1683aa78cd973e184777e '%{PATCH0}' | /usr/bin/shasum -a 256 -c -
%patch -P 0 -p1 -F0
%{python} -B -I -c 'import sys,sysconfig; assert sys.version_info[:2]==(3,15); assert sysconfig.get_path("purelib")=="%{pythonsite}"'

%build
export PATH="%{app}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
unset PYTHONPATH PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{python} -I -X pycache_prefix="$PWD/.build-cache" -m compileall -q ptyprocess

%install
site="%{buildroot}%{pythonsite}"
meta="$site/ptyprocess-%{version}.dist-info"
install -d "$site/ptyprocess" "$meta" "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 ptyprocess/*.py "$site/ptyprocess/"
install -m 0644 PKG-INFO "$meta/METADATA"
install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"

%check
export PATH="%{app}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
export PYTHONPATH="%{buildroot}%{pythonsite}:%{testsite}"
unset PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{python} -B -P -c 'import ptyprocess; from pathlib import Path; assert Path(ptyprocess.__file__).is_relative_to("%{buildroot}%{pythonsite}")'
# Unchanged upstream CI test suite.
%{python} -B -P -m pytest -v tests
cd "$TMPDIR"
%{python} -B -P - <<'PY'
import sys
from pathlib import Path
from importlib.metadata import version
import ptyprocess
assert Path(ptyprocess.__file__).is_relative_to("%{buildroot}%{pythonsite}")
assert version("ptyprocess") == "%{version}"
p=ptyprocess.PtyProcessUnicode.spawn([sys.executable,"-c","print(42)"])
assert p.readline().strip()=="42"
p.wait()
assert p.exitstatus==0
PY

%files
%defattr(-,root,wheel,-)
%{pythonsite}/ptyprocess/
%{pythonsite}/ptyprocess-%{version}.dist-info/
%license %{_defaultlicensedir}/%{name}/LICENSE
