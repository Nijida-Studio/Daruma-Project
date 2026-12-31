# Daruma – a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: pending authorized issue creation
# Exact upstream release revision: a88691ea9b82f0484c3cb3be7aeee7592631b982 (unsigned commit; 314 common files exact)
%global app /opt/daruma.opt/python
%global python %{app}/bin/python3
%global pythonsite %{app}/lib/python3.15/site-packages
%global testsite %{_libdir}/daruma/python
Name:           drm-python-filelock
Version:        4.7.0
Release:        1
Summary:        Platform-independent file locking for Python
License:        MIT
URL:            https://github.com/tox-dev/filelock
Source0:        https://files.pythonhosted.org/packages/fd/31/6a97257d2f6c287adae314ac5cdaf20fd89d700497daacbb16b9fa415b73/filelock-4.7.0.tar.gz
# SHA256: e8bd243a446fc6d5b72beaf66ea9c8fe861b9c9282cd22866c41e9899182c076

Requires:       daruma-skeleton
Requires:       drm-python >= 3.15
Requires:       drm-python < 3.16
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-python >= 3.15
BuildRequires:  drm-python < 3.16
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
BuildRequires:  drm-python-pytest >= 9.0.3
BuildRequires:  drm-python-covdefaults >= 2.3
BuildRequires:  drm-python-coverage >= 7.13.5
BuildRequires:  drm-python-diff-cover >= 10.2
BuildRequires:  drm-python-pytest-asyncio >= 1.3
BuildRequires:  drm-python-pytest-cov >= 7.1
BuildRequires:  drm-python-pytest-mock >= 3.15.1
BuildRequires:  drm-python-pytest-randomly >= 3.16
BuildRequires:  drm-python-pytest-timeout >= 2.4
BuildRequires:  drm-python-virtualenv >= 21.2

%description
Platform-independent file locking for Python for native Daruma Python 3.15. Source release is pinned and
cross-compared against its official upstream release revision. Runtime
files are staged exclusively in the native Daruma Python installation.
The unchanged original test suite is part of package acceptance.

%prep
printf '%%s  %%s\n' e8bd243a446fc6d5b72beaf66ea9c8fe861b9c9282cd22866c41e9899182c076 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n filelock-4.7.0
%{python} -B -I -c 'import sys,sysconfig; assert sys.version_info[:2]==(3,15); assert sysconfig.get_path("purelib")=="%{pythonsite}"'

%build
export PATH="%{app}/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
unset PYTHONPATH PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{python} -I -X pycache_prefix="$PWD/.build-cache" -m compileall -q src/filelock

%install
site="%{buildroot}%{pythonsite}"
meta="$site/filelock-%{version}.dist-info"
install -d "$site" "$meta" "%{buildroot}%{_defaultlicensedir}/%{name}"
cp -R src/filelock "$site/"
install -m 0644 PKG-INFO "$meta/METADATA"
install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"

%check
export PATH="%{app}/bin:/opt/daruma.opt/llvm21/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
export PYTHONPATH="%{buildroot}%{pythonsite}:%{testsite}"
unset PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
mkdir -p "$HOME" "$TMPDIR"
# Original 3.15 compatibility fixture must be prepared from the official old-client source;
# leave a hard gate, not a skipped compatibility test, until exact fixture provenance is defined.
test -n "${FILELOCK_OLD_CLIENT_PATH:-}"
test -d "$FILELOCK_OLD_CLIENT_PATH/filelock"
export PYTHONPATH="$PYTHONPATH:$PWD/tasks"
%{python} -B -P -m pytest --durations 10 --junitxml "$TMPDIR/junit.xml" --no-cov-on-fail --cov "%{buildroot}%{pythonsite}/filelock" --cov "$PWD/tests" --cov-config "$PWD/pyproject.toml" --cov-report term-missing:skip-covered --cov-report "xml:$TMPDIR/coverage.xml" tests
cd "$TMPDIR"
%{python} -B -P -c 'from pathlib import Path; import filelock,importlib.metadata; assert Path(filelock.__file__).is_relative_to("%{buildroot}%{pythonsite}"); assert importlib.metadata.version("filelock")=="%{version}"; lock=filelock.FileLock("smoke.lock"); assert not lock.is_locked; lock.acquire(); assert lock.is_locked; lock.release(); assert not lock.is_locked'

%files
%defattr(-,root,wheel,-)
%{pythonsite}/filelock/
%{pythonsite}/filelock-%{version}.dist-info/
%license %{_defaultlicensedir}/%{name}/LICENSE
