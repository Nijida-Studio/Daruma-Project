# Daruma – a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #356 – native LLVM lit test provider for LDC #175
#   https://github.com/Nijida-Studio/Daruma-Project/issues/356
%global app /opt/daruma.opt/python
%global python %{app}/bin/python3
%global pythonsite %{app}/lib/python3.15/site-packages
%global llvm /opt/daruma.opt/llvm21
Name:           drm-python-lit
Version:        21.1.8
Release:        1
Summary:        LLVM lit test runner for native Daruma Python
License:        Apache-2.0 WITH LLVM-exception
URL:            https://llvm.org/docs/CommandGuide/lit.html
Source0:        https://github.com/llvm/llvm-project/releases/download/llvmorg-%{version}/llvm-project-%{version}.src.tar.xz
# SHA256: 4633a23617fa31a3ea51242586ea7fb1da7140e426bd62fc164261fe036aa142
Source1:        https://github.com/llvm/llvm-project/releases/download/llvmorg-%{version}/llvm-project-%{version}.src.tar.xz.sig
# SHA256: ee44b67f2260fd87d40377560672ac0562bf9dc335b89d3c35edc41faa350424
Source2:        llvm-21.1.8-release-keys.asc
# SHA256: f38bd19b7f2d22cafa755841e6ce9375b9a2e6d41f7b974e4953d6b084839001
# Release-manager detached signature verified for identical LLVM21 source archive.
# Full LLVM source remains in SRPM; prep extracts only llvm/utils/lit.
Requires:       daruma-skeleton
Requires:       drm-python >= 3.15
Requires:       drm-python < 3.16
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-python >= 3.15
BuildRequires:  drm-python < 3.16
BuildRequires:  drm-llvm21 >= 21.1.8
BuildRequires:  drm-llvm21 < 22
BuildRequires:  %{__tar}
BuildRequires:  %{__xz}

%description
The original LLVM lit Python test runner from the signed LLVM 21.1.8
release source. Package runtime is independent of the LLVM libraries and
uses native Daruma Python 3.15. The native LLVM tools serve lit's upstream
acceptance suite and the build systems that use lit. The tagged source's
original module version is 21.1.8dev (normalized metadata 21.1.8.dev0).

The upstream optional per-test timeout function requires psutil. When the
native psutil provider is unavailable, the original lit suite reports its
unsupported timeout cases instead of silently excluding them. No test
sources or assertions are changed.

%prep
printf '%%s  %%s\n' 4633a23617fa31a3ea51242586ea7fb1da7140e426bd62fc164261fe036aa142 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' ee44b67f2260fd87d40377560672ac0562bf9dc335b89d3c35edc41faa350424 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' f38bd19b7f2d22cafa755841e6ce9375b9a2e6d41f7b974e4953d6b084839001 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
%setup -q -c -T -n lit-%{version}
/usr/bin/tar -xf '%{SOURCE0}' --strip-components 4 'llvm-project-%{version}.src/llvm/utils/lit'
%{python} -B -I -c 'import sys,sysconfig; assert sys.version_info[:2] == (3,15); assert sysconfig.get_path("purelib") == "%{pythonsite}"'
PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 %{python} -B -c 'import lit; assert lit.__version__ == "%{version}dev"'

%build
export PATH="%{app}/bin:%{llvm}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset PYTHONPATH PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{python} -I -X pycache_prefix="$PWD/.build-cache" -m compileall -q lit lit.py

%install
site="%{buildroot}%{pythonsite}"
meta="$site/lit-%{version}.dev0.dist-info"
install -d "$site" "$meta" "%{buildroot}%{_bindir}" "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{_datadir}/doc/packages/%{name}"
# Stage exactly the Python packages selected by upstream find_packages().
# The signed source also ships a non-package example object-directory fixture;
# keep it in SRPM/tests, not in the runtime package.
install -d "$site/lit"
cp lit/*.py "$site/lit/"
cp -R lit/builtin_commands lit/formats lit/llvm "$site/lit/"
# Upstream lit.py is the command entry point; only interpreter selection is changed.
{ printf '%%s\n' '#!%{python}'; /usr/bin/tail -n +2 lit.py; } > "%{buildroot}%{_bindir}/lit"
chmod 0755 "%{buildroot}%{_bindir}/lit"
# The upstream setuptools script declares a pure Python package with no hard
# third-party dependencies. Stage its package and canonical metadata directly;
# no pip downloads and no global Python package manager changes.
cat > "$meta/METADATA" <<'EOF'
Metadata-Version: 2.1
Name: lit
Version: 21.1.8.dev0
Summary: A Software Testing Tool
Home-page: http://llvm.org
Author: Daniel Dunbar
Author-email: daniel@minormatter.com
License: Apache-2.0 with LLVM exception
EOF
printf '%%s\n' '[console_scripts]' 'lit = lit.main:main' > "$meta/entry_points.txt"
printf '%%s\n' lit > "$meta/top_level.txt"
install -m 0644 LICENSE.TXT "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE.TXT"
install -m 0644 README.rst "%{buildroot}%{_datadir}/doc/packages/%{name}/README.rst"

%check
export PATH="%{app}/bin:%{llvm}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONPATH PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{llvm}/bin/FileCheck --version
%{python} -B -c 'import importlib.util,sys; print("Test Python:",sys.executable,"psutil:",importlib.util.find_spec("psutil"))'
# Run the complete unchanged upstream standalone suite via its documented
# entry point. Keep individual reported PASS/UNSUPPORTED outcomes.
%{python} -B ./lit.py -j1 -v tests
# Independently verify the staged package, import origin, metadata and real CLI.
site="%{buildroot}%{pythonsite}"
export PYTHONPATH="$site"
cd "%{buildroot}"
%{python} -B -P - <<'PY'
from importlib.metadata import version
from pathlib import Path
import lit,lit.main,sys
assert sys.executable == "%{python}"
assert Path(lit.__file__).is_relative_to("%{buildroot}%{pythonsite}")
assert lit.__version__ == "%{version}dev"
assert version("lit") == "%{version}.dev0"
print("Staged native lit:", lit.__file__, lit.__version__)
PY
"%{buildroot}%{_bindir}/lit" --version
cd "$TMPDIR"
mkdir staged-probe
cat > staged-probe/lit.cfg <<'PY'
import os
import lit.formats
config.name = "Daruma staged lit"
config.test_format = lit.formats.ShTest(execute_external=False)
config.suffixes = [".test"]
config.test_source_root = config.test_exec_root = os.path.dirname(__file__)
PY
printf '%%s\n' '# RUN: echo native-lit-probe | FileCheck %%s' '# CHECK: native-lit-probe' > staged-probe/probe.test
"%{buildroot}%{_bindir}/lit" -j1 -v staged-probe

%files
%defattr(-,root,wheel,-)
%{_bindir}/lit
%{pythonsite}/lit/
%{pythonsite}/lit-%{version}.dev0.dist-info/
%license %{_defaultlicensedir}/%{name}/LICENSE.TXT
%doc %{_datadir}/doc/packages/%{name}/README.rst
