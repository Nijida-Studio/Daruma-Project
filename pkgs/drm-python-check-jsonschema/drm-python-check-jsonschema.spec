# SPEC file for drm-python-check-jsonschema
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
# ODTS Task: #108
#   https://github.com/Nijida-Studio/Daruma-Project/issues/108

Name:           drm-python-check-jsonschema
Version:        0.23.3
Release:        2
Summary:        JSON Schema command line validation for GCC
License:        Apache-2.0
URL:            https://pypi.org/project/check_jsonschema/
Source0:        https://files.pythonhosted.org/packages/91/d7/0e031767feed17a18e38d75ff3cd255fb2257c625bc213ee8ea796d21577/check-jsonschema-%{version}.tar.gz
# Source0 SHA256: 6b174599b5f1a208e7b22b3d1698708a6d948a2a90ab3413a025e5c0217ee056
%global testsite %{_libdir}/daruma/python

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Requires:       drm-python-jsonschema >= 4.5.1
BuildRequires:  drm-python-jsonschema >= 4.5.1
Requires:       drm-python-jsonschema < 5
BuildRequires:  drm-python-jsonschema < 5
Requires:       drm-python-ruamel-yaml = 0.17.32
BuildRequires:  drm-python-ruamel-yaml = 0.17.32
Requires:       drm-python-click >= 8
BuildRequires:  drm-python-click >= 8
Requires:       drm-python-click < 9
BuildRequires:  drm-python-click < 9
Requires:       drm-python-requests < 3
BuildRequires:  drm-python-requests < 3

%description
The check_jsonschema module for the shared Daruma GCC test environment.

%prep
%setup -q -n check-jsonschema-%{version}
# ODTS #108: use the interpreter selected by the GCC test harness.
%{_bindir}/python3 -I -c 'import sys; assert sys.version_info >= (3, 10)'
# ODTS #108: register the local schema by its dialect-specific identifier.
resolver=src/check_jsonschema/schema_loader/resolver.py
grep -F 'base_uri = schema.get("$id", schema_uri)' "$resolver"
/usr/bin/sed -i '' 's/base_uri = schema.get("$id", schema_uri)/base_uri = jsonschema.validators.validator_for(schema).ID_OF(schema) or schema_uri/' "$resolver"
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
%{_bindir}/python3 -I -X pycache_prefix="$PWD/.build-cache" -m compileall -q src/check_jsonschema

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
site="%{buildroot}%{testsite}"
meta="$site/check_jsonschema-%{version}.dist-info"
install -d "$meta" "%{buildroot}%{_defaultlicensedir}/%{name}"
cp -R src/check_jsonschema "$site/"
install -m 0644 PKG-INFO "$meta/METADATA"
install -m 0644 LICENSE* "%{buildroot}%{_defaultlicensedir}/%{name}/"
# ODTS #108: expose the RPM test modules to the GCC subprocess.
install -d "%{buildroot}%{_bindir}"
cat > "%{buildroot}%{_bindir}/check-jsonschema" <<'SH'
#!/bin/sh
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="%{testsite}"
exec "%{_bindir}/python3" -P -m check_jsonschema "$@"
SH
chmod 0755 "%{buildroot}%{_bindir}/check-jsonschema"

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
import check_jsonschema
assert Path(check_jsonschema.__file__).is_relative_to("%{buildroot}%{testsite}")
assert version("check_jsonschema") == "%{version}"
assert callable(check_jsonschema.main)
PY
%{_bindir}/python3 -P -m check_jsonschema --version
echo '{"$schema":"http://json-schema.org/draft-04/schema#","id":"https://example.invalid/local.json","definitions":{"n":{"type":"integer"}},"allOf":[{"$ref":"#/definitions/n"}]}' > schema.json
echo 42 > instance.json
%{_bindir}/python3 -P -m check_jsonschema --schemafile schema.json instance.json
rm -f schema.json instance.json

%files
%defattr(-,root,wheel,-)
%{testsite}/check_jsonschema
%{testsite}/check_jsonschema-%{version}.dist-info/
%license %{_defaultlicensedir}/%{name}/
%{_bindir}/check-jsonschema
