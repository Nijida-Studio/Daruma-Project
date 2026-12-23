# SPEC file for drm-python-ruamel-yaml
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
# ODTS Task: #118
#   https://github.com/Nijida-Studio/Daruma-Project/issues/118

Name:           drm-python-ruamel-yaml
Version:        0.17.32
Release:        1
Summary:        YAML parser for schema validation
License:        MIT
URL:            https://pypi.org/project/ruamel.yaml/
Source0:        https://files.pythonhosted.org/packages/63/dd/b4719a290e49015536bd0ab06ab13e3b468d8697bec6c2f668ac48b05661/ruamel.yaml-%{version}.tar.gz
# Source0 SHA256: ec939063761914e14542972a5cba6d33c23b0859ab6342f61cf070cfc600efc2
%global testsite %{_libdir}/daruma/python

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}

%description
The ruamel.yaml module for the shared Daruma GCC test environment.

%prep
%setup -q -n ruamel.yaml-%{version}
# ODTS #118: use the interpreter selected by the GCC test harness.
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
%{_bindir}/python3 -I -X pycache_prefix="$PWD/.build-cache" -m compileall -q *.py

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
site="%{buildroot}%{testsite}"
meta="$site/ruamel_yaml-%{version}.dist-info"
install -d "$meta" "%{buildroot}%{_defaultlicensedir}/%{name}"
install -d "$site/ruamel/yaml"
for f in *.py py.typed; do
    if test "$f" != setup.py; then install -m 0644 "$f" "$site/ruamel/yaml/"; fi
done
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
import ruamel.yaml
assert Path(ruamel.yaml.__file__).is_relative_to("%{buildroot}%{testsite}")
assert version("ruamel.yaml") == "%{version}"
from ruamel.yaml import YAML
assert YAML(typ="safe").load("x: 42") == {"x":42}
PY

%files
%defattr(-,root,wheel,-)
%{testsite}/ruamel/yaml
%{testsite}/ruamel_yaml-%{version}.dist-info/
%license %{_defaultlicensedir}/%{name}/
