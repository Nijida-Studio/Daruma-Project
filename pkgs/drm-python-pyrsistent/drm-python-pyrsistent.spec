# SPEC file for drm-python-pyrsistent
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
# ODTS Task: #117
#   https://github.com/Nijida-Studio/Daruma-Project/issues/117

Name:           drm-python-pyrsistent
Version:        0.20.0
Release:        1
Summary:        Persistent collections for Python
License:        MIT
URL:            https://pypi.org/project/pyrsistent/
Source0:        https://files.pythonhosted.org/packages/ce/3a/5031723c09068e9c8c2f0bc25c3a9245f2b1d1aea8396c787a408f2b95ca/pyrsistent-%{version}.tar.gz
# Source0 SHA256: 4c48f78f62ab596c679086084d0dd13254ae4f3d6c72a83ffdf5ebdef8f265a4
%global testsite %{_libdir}/daruma/python

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}

%description
The pyrsistent module for the shared Daruma GCC test environment.

%prep
%setup -q -n pyrsistent-%{version}
# ODTS #117: use the interpreter selected by the GCC test harness.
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
%{_bindir}/python3 -I -X pycache_prefix="$PWD/.build-cache" -m compileall -q pyrsistent _pyrsistent_version.py

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
site="%{buildroot}%{testsite}"
meta="$site/pyrsistent-%{version}.dist-info"
install -d "$meta" "%{buildroot}%{_defaultlicensedir}/%{name}"
cp -R pyrsistent _pyrsistent_version.py "$site/"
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
import pyrsistent
assert Path(pyrsistent.__file__).is_relative_to("%{buildroot}%{testsite}")
assert version("pyrsistent") == "%{version}"
v = pyrsistent.pvector([1])
assert v.append(2) == [1, 2] and list(v) == [1]
PY

%files
%defattr(-,root,wheel,-)
%{testsite}/pyrsistent
%{testsite}/_pyrsistent_version.py
%{testsite}/pyrsistent-%{version}.dist-info/
%license %{_defaultlicensedir}/%{name}/
