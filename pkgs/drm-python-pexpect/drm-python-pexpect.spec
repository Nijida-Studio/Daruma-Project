# Daruma – a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: pending
# Official PyPI sdist and upstream tag 4.9 at aa989594e1e413f45c18b26ded1783f7d5990fe5; module and test source files match byte for byte.
%global app /opt/daruma.opt/python
%global python %{app}/bin/python3
%global pythonsite %{app}/lib/python3.15/site-packages
%global testsite %{_libdir}/daruma/python
Name:           drm-python-pexpect
Version:        4.9.0
Release:        1
Summary:        Python interface to interactive console applications
License:        ISC
URL:            https://pexpect.readthedocs.io/
Source0:        https://files.pythonhosted.org/packages/42/92/cc564bf6381ff43ce1f4d06852fc19a2f11d180f23dc32d9588bee2f149d/pexpect-%{version}.tar.gz
# SHA256: ee7d41123f3c9911050ea2c2dac107568dc43b2d3b0c7557a33212c398ead30f

Requires:       daruma-skeleton
Requires:       drm-python >= 3.15
Requires:       drm-python < 3.16
Requires:       drm-python-ptyprocess >= 0.5
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-python >= 3.15
BuildRequires:  drm-python < 3.16
BuildRequires:  drm-python-pytest
BuildRequires:  drm-python-ptyprocess >= 0.5
BuildRequires:  drm-bash
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}

%description
Pexpect is a pure Python module for interacting with console applications
through a pseudo-terminal, using ptyprocess. This package supplies the native
Daruma Python 3.15 installation and the Python testing toolchain. Original
source files and original tests are preserved.

%prep
printf '%%s  %%s\n' ee7d41123f3c9911050ea2c2dac107568dc43b2d3b0c7557a33212c398ead30f '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n pexpect-%{version}
%{python} -B -I -c 'import sys,sysconfig; assert sys.version_info[:2]==(3,15); assert sysconfig.get_path("purelib")=="%{pythonsite}"'

%build
export PATH="%{app}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
unset PYTHONPATH PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{python} -I -X pycache_prefix="$PWD/.build-cache" -m compileall -q pexpect

%install
site="%{buildroot}%{pythonsite}"
meta="$site/pexpect-%{version}.dist-info"
install -d "$site/pexpect" "$meta" "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 pexpect/*.py pexpect/bashrc.sh "$site/pexpect/"
install -m 0644 PKG-INFO "$meta/METADATA"
install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"

%check
export PATH="%{app}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
export PYTHONPATH="%{buildroot}%{pythonsite}:%{testsite}"
unset PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{python} -B -P -c 'from pathlib import Path; import pexpect,ptyprocess; assert Path(pexpect.__file__).is_relative_to("%{buildroot}%{pythonsite}"); assert Path(ptyprocess.__file__).is_relative_to("%{pythonsite}")'
# Upstream tests/README specifies pytest; coverage upload is a separate CI concern.
%{python} -B -P -m pytest -v tests
cd "$TMPDIR"
%{python} -B -P - <<'PY'
import sys
from pathlib import Path
from importlib.metadata import version
import pexpect,ptyprocess
assert Path(pexpect.__file__).is_relative_to("%{buildroot}%{pythonsite}")
assert Path(ptyprocess.__file__).is_relative_to("%{pythonsite}")
assert version("pexpect")=="%{version}"
p=pexpect.spawn(sys.executable,["-c","print(42)"],encoding="utf-8")
p.expect_exact("42")
p.expect(pexpect.EOF)
p.close()
assert p.exitstatus==0
PY

%files
%defattr(-,root,wheel,-)
%{pythonsite}/pexpect/
%{pythonsite}/pexpect-%{version}.dist-info/
%license %{_defaultlicensedir}/%{name}/LICENSE
