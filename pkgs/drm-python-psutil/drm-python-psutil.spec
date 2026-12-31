# Daruma – a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #357
#   https://github.com/Nijida-Studio/Daruma-Project/issues/357
# Official v7.2.2 tag -> 9eea97dd6f1d16ea33f5144c8925f1ce7a0688e1.
# PyPI sdist and GitHub commit: all 134 package/test files exact bytes,
# identical setup.py, pyproject.toml and LICENSE. Both tag and commit unsigned;
# PyPI has no attestation. Two release-date-only documentation differences.
%global app /opt/daruma.opt/python
%global python %{app}/bin/python3
%global pythonsite %{app}/lib/python3.15/site-packages
%global testsite %{_libdir}/daruma/python
%global llvm /opt/daruma.opt/llvm21
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}
Name:           drm-python-psutil
Version:        7.2.2
Release:        1
Summary:        Native Darwin Python process and resource utilities
License:        BSD-3-Clause
URL:            https://github.com/giampaolo/psutil
Source0:        https://files.pythonhosted.org/packages/aa/c6/d1ddf4abb55e93cebc4f2ed8b5d6dbad109ecb8d63748dd2b20ab5e57ebe/psutil-%{version}.tar.gz
# SHA256: 0746f5f8d406af344fd547f1c8daa5f5c33dbc293bb8d6a16d80b4bb88f59372
Requires:       daruma-skeleton
Requires:       drm-python >= 3.15
Requires:       drm-python < 3.16
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-python >= 3.15
BuildRequires:  drm-python < 3.16
BuildRequires:  drm-python-devel >= 3.15
BuildRequires:  drm-llvm21
BuildRequires:  drm-python-setuptools
BuildRequires:  drm-python-pytest
BuildRequires:  drm-python-pytest-instafail
BuildRequires:  drm-python-pytest-xdist
# Explicit test bootstrap cycle: psleak in the original suite uses psutil >=7.2.1.
# Keep this hard acceptance dependency. No test exclusion or silent waiver.
BuildRequires:  drm-python-psleak
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}

%description
Native psutil process and system utilities built from the official source
release using native Daruma Python and Clang. A runtime test-only provider
for LLVM lit's per-test timeout functionality. Initial private source
bootstrap is not release acceptance; full unchanged upstream ordinary and
memory-leak tests remain required.

%package debug
Summary:        Matching psutil Darwin debug symbols and sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matched native arm64 dSYM and mapped source files for the psutil extension.

%prep
printf '%%s  %%s\n' 0746f5f8d406af344fd547f1c8daa5f5c33dbc293bb8d6a16d80b4bb88f59372 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n psutil-%{version}
%{python} -B -I -c 'import sys,sysconfig; assert sys.version_info[:2]==(3,15); assert sysconfig.get_path("purelib")=="%{pythonsite}"'

%build
export PATH="%{app}/bin:%{llvm}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
unset PYTHONPATH PYTHONHOME CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH PKG_CONFIG_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH CFLAGS CXXFLAGS CPPFLAGS LDFLAGS ARCHFLAGS
export CC=%{llvm}/bin/clang CXX=%{llvm}/bin/clang++ SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LDFLAGS="-arch arm64"
# Original setup.py build_ext command, with the serial build equivalent.
%{python} -B setup.py build_ext --inplace --parallel 1
%{python} -B -c 'import psutil; assert psutil.__version__=="%{version}"'

%install
site="%{buildroot}%{pythonsite}"
meta="$site/psutil-%{version}.dist-info"
install -d "$site/psutil" "$meta" "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{debug_path}/symbols" "%{buildroot}%{debug_path}/source"
cp psutil/*.py "$site/psutil/"
install -m 0755 psutil/_psutil_osx.abi3-darwin.so "$site/psutil/"
install -m 0644 PKG-INFO "$meta/METADATA"
install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"
# The generic dylib helper does not enumerate native Python .so bundles;
# retain matched native bundle dSYM and source mappings explicitly.
image="$site/psutil/_psutil_osx.abi3-darwin.so"
sym="%{buildroot}%{debug_path}/symbols/_psutil_osx.abi3-darwin.so.dSYM"
/usr/bin/dsymutil "$image" -o "$sym"
/usr/bin/file "$image" | grep 'Mach-O 64-bit bundle arm64'
actual=$(/usr/bin/dwarfdump --uuid "$image" | awk '{print $2}')
test -n "$actual"
test "$actual" = "$(/usr/bin/dwarfdump --uuid "$sym" | awk '{print $2}')"
/usr/bin/dwarfdump --debug-info "$sym" | grep -q DW_TAG_compile_unit
find psutil -type f \( -name '*.c' -o -name '*.h' \) -print > .daruma-sources
test -s .daruma-sources
/usr/bin/tar -cf .daruma-sources.tar -T .daruma-sources
/usr/bin/tar -xf .daruma-sources.tar -C "%{buildroot}%{debug_path}/source"

%check
export PATH="%{app}/bin:%{llvm}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
export PYTHONWARNINGS=always PYTHONUNBUFFERED=1 PSUTIL_DEBUG=1 PSUTIL_TESTING=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
export PYTHONPATH="%{buildroot}%{pythonsite}:%{testsite}"
unset PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
mkdir -p "$HOME" "$TMPDIR"
# Original Makefile normal test and separately designated memory-leak test.
# Privileged test-sudo is upstream-separate and reserved for isolated VM acceptance.
%{python} -B -P -m pytest
PYTHONMALLOC=malloc %{python} -B -P -m pytest -k test_memleaks.py
cd "$TMPDIR"
%{python} -B -P - <<'PY'
import os,sys,psutil
from pathlib import Path
from importlib.metadata import version
assert Path(psutil.__file__).is_relative_to('%{buildroot}%{pythonsite}')
assert psutil.__version__==version('psutil')=='%{version}'
assert psutil.Process().pid==os.getpid() and psutil.cpu_count()>0
print('Staged native psutil:',psutil.__file__,sys.executable)
PY

%files
%defattr(-,root,wheel,-)
%{pythonsite}/psutil/
%{pythonsite}/psutil-%{version}.dist-info/
%license %{_defaultlicensedir}/%{name}/LICENSE

%files debug
%defattr(-,root,wheel,-)
%{debug_path}/
