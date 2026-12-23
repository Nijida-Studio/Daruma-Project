# SPEC file for drm-python-requests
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
# ODTS Task: #120
#   https://github.com/Nijida-Studio/Daruma-Project/issues/120

Name:           drm-python-requests
Version:        2.34.2
Release:        1
Summary:        Python HTTP library for the schema loader
License:        Apache-2.0
URL:            https://pypi.org/project/requests/
Source0:        https://files.pythonhosted.org/packages/ac/c3/e2a2b89f2d3e2179abd6d00ebd70bff6273f37fb3e0cc209f48b39d00cbf/requests-%{version}.tar.gz
# Source0 SHA256: f288924cae4e29463698d6d60bc6a4da69c89185ad1e0bcc4104f584e960b9ed
%global testsite %{_libdir}/daruma/python

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Requires:       drm-python-certifi >= 2023.5.7
BuildRequires:  drm-python-certifi >= 2023.5.7
Requires:       drm-python-idna >= 2.5
BuildRequires:  drm-python-idna >= 2.5
Requires:       drm-python-idna < 4
BuildRequires:  drm-python-idna < 4
Requires:       drm-python-urllib3 >= 1.26
BuildRequires:  drm-python-urllib3 >= 1.26
Requires:       drm-python-urllib3 < 3
BuildRequires:  drm-python-urllib3 < 3
Requires:       drm-python-charset-normalizer >= 2
BuildRequires:  drm-python-charset-normalizer >= 2
Requires:       drm-python-charset-normalizer < 4
BuildRequires:  drm-python-charset-normalizer < 4

%description
The requests module for the shared Daruma GCC test environment.

%prep
%setup -q -n requests-%{version}
# ODTS #120: use the interpreter selected by the GCC test harness.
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
%{_bindir}/python3 -I -X pycache_prefix="$PWD/.build-cache" -m compileall -q src/requests

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
site="%{buildroot}%{testsite}"
meta="$site/requests-%{version}.dist-info"
install -d "$meta" "%{buildroot}%{_defaultlicensedir}/%{name}"
cp -R src/requests "$site/"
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
import requests
assert Path(requests.__file__).is_relative_to("%{buildroot}%{testsite}")
assert version("requests") == "%{version}"
assert requests.Request("GET", "https://example.org/a b").prepare().url.endswith("/a%%20b")
PY

%files
%defattr(-,root,wheel,-)
%{testsite}/requests
%{testsite}/requests-%{version}.dist-info/
%license %{_defaultlicensedir}/%{name}/
