# Daruma – a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #362
#   https://github.com/Nijida-Studio/Daruma-Project/issues/362
# Exact upstream release revision: 51accc17ffb9857a88f90238c633e3d97a695f09 (signed tag and commit verified; common source/test files byte-identical)
%global app /opt/daruma.opt/python
%global python %{app}/bin/python3
%global pythonsite %{app}/lib/python3.15/site-packages
%global testsite %{_libdir}/daruma/python
Name:           drm-python-psleak
Version:        0.1.7
Release:        1
Summary:        Python memory-leak regression test helper
License:        BSD-3-Clause
URL:            https://github.com/giampaolo/psleak
Source0:        https://files.pythonhosted.org/packages/94/cc/a122e88bb5c48956fa39d09736313d063caf2b87ec92fdcd85a110359901/psleak-0.1.7.tar.gz
# SHA256: d5fb759816c0cb5f7cfc607dc9e446c4d369e834cebef0a0fe3d94fa412a0366

Requires:       daruma-skeleton
Requires:       drm-python >= 3.15
Requires:       drm-python < 3.16
Requires:       drm-python-psutil >= 7.2.1
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-python >= 3.15
BuildRequires:  drm-python < 3.16
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
BuildRequires:  drm-python-devel >= 3.15
BuildRequires:  drm-llvm21
BuildRequires:  drm-python-psutil >= 7.2.1
BuildRequires:  drm-python-setuptools >= 61
BuildRequires:  drm-python-pytest
BuildRequires:  drm-python-pytest-instafail

%description
Python memory-leak regression test helper for native Daruma Python 3.15. Source release is pinned and
cross-compared against its official upstream release revision. Runtime
files are staged exclusively in the native Daruma Python installation.
The unchanged original test suite is part of package acceptance.

%prep
printf '%%s  %%s\n' d5fb759816c0cb5f7cfc607dc9e446c4d369e834cebef0a0fe3d94fa412a0366 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n psleak-0.1.7
%{python} -B -I -c 'import sys,sysconfig; assert sys.version_info[:2]==(3,15); assert sysconfig.get_path("purelib")=="%{pythonsite}"'

%build
export PATH="%{app}/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
unset PYTHONPATH PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{python} -I -X pycache_prefix="$PWD/.build-cache" -m compileall -q psleak.py

%install
site="%{buildroot}%{pythonsite}"
meta="$site/psleak-%{version}.dist-info"
install -d "$site" "$meta" "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 psleak.py "$site/"
install -m 0644 PKG-INFO "$meta/METADATA"
install -m 0644 psleak.egg-info/top_level.txt "$meta/top_level.txt"
install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"

%check
export PATH="%{app}/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
export PYTHONPATH="%{buildroot}%{pythonsite}:%{testsite}"
unset PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
mkdir -p "$HOME" "$TMPDIR"
# The complete psleak upstream suite requires its own test-only native extension.
# psutil #357 uses psleak for its suite, so bootstrap the actual native psutil module privately
# before psleak checks; do not waive tests or claim acceptance of the bootstrap.
export CC=/opt/daruma.opt/llvm21/bin/clang SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PYTHONWARNINGS=always PYTHONUNBUFFERED=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 PYTHONMALLOC=malloc
%{python} -B tests/build_ext.py build_ext --inplace
%{python} -B -c 'import test_ext'
%{python} -B -P -m pytest
cd "$TMPDIR"
%{python} -B -P -c 'from pathlib import Path; import psleak,importlib.metadata; assert Path(psleak.__file__).is_relative_to("%{buildroot}%{pythonsite}"); assert importlib.metadata.version("psleak")=="%{version}"'

%files
%defattr(-,root,wheel,-)
%{pythonsite}/psleak.py
%{pythonsite}/psleak-%{version}.dist-info/
%license %{_defaultlicensedir}/%{name}/LICENSE
