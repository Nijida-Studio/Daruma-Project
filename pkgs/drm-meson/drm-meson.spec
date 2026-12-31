# Daruma – a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task #376: https://github.com/Nijida-Studio/Daruma-Project/issues/376
%global app /opt/daruma.opt/python
%global python %{app}/bin/python3
%global pythonsite %{app}/lib/python3.15/site-packages
%global testsite %{_libdir}/daruma/python
%global llvm /opt/daruma.opt/llvm21
Name:           drm-meson
Version:        1.13.1
Release:        1
Summary:        Meson high-performance cross-platform build system
License:        Apache-2.0
URL:            https://mesonbuild.com/
# Exact Git archive of signed official annotated tag 1.13.1, commit e23266bd72b9b7e722ca0af59d6b6bd05e9177af.
# Retains original test fixture symlinks flattened in the official sdist.
Source0:        meson-%{version}-tagged.tar.gz
# SHA256: 2802b90493d30db0b390894c691694ef630e7aa7e7d2a0783cf361f080fc74bd
Source1:        https://github.com/mesonbuild/meson/releases/download/%{version}/meson-%{version}.tar.gz
# SHA256: 5d9174368bcbd90902a8283311ac28f8d8a4aca7e0a01a8da4d547917add3cf2
Source2:        https://github.com/mesonbuild/meson/releases/download/%{version}/meson-%{version}.tar.gz.asc
# SHA256: dcdf708d9ddd933eaec5683fc4643ba8566e3f44d77bb458ebeaa356f3f66796
Requires:       daruma-skeleton
Requires:       drm-python >= 3.15
Requires:       drm-python < 3.16
Requires:       drm-ninja >= 1.8.2
Provides:       meson = %{version}-%{release}
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-python >= 3.15
BuildRequires:  drm-python < 3.16
BuildRequires:  drm-ninja >= 1.8.2
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-llvm21
BuildRequires:  drm-pkgconf
BuildRequires:  drm-python-pytest
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}

%description
Meson is a cross-platform build system using a compact declarative DSL and
Ninja as its default backend. The upstream Python source and resources are
packaged for native Daruma Python, with the original project and unit tests
from the signed release Git tree. No PyPI or Homebrew runtime bootstrap.

%prep
printf '%%s  %%s\n' 2802b90493d30db0b390894c691694ef630e7aa7e7d2a0783cf361f080fc74bd '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 5d9174368bcbd90902a8283311ac28f8d8a4aca7e0a01a8da4d547917add3cf2 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' dcdf708d9ddd933eaec5683fc4643ba8566e3f44d77bb458ebeaa356f3f66796 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
%setup -q -n meson-%{version}
%{python} -B -I -c 'import sys,sysconfig; assert sys.version_info[:2] == (3,15); assert sysconfig.get_path("purelib") == "%{pythonsite}"'
%{python} -B ./meson.py --version

%build
export PATH="%{app}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset PYTHONPATH PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{python} -B -I -X pycache_prefix="$PWD/.build-cache" -m compileall -q meson.py mesonbuild

%install
site="%{buildroot}%{pythonsite}"
meta="$site/meson-%{version}.dist-info"
install -d "$site" "$meta" "%{buildroot}%{_bindir}" "%{buildroot}%{_mandir}/man1" "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{_datadir}/doc/packages/%{name}" "%{buildroot}%{_datadir}/bash-completion/completions" "%{buildroot}%{_datadir}/zsh/site-functions"
# Source package as declared by upstream setup.cfg; native CLI shebang only.
cp -R mesonbuild "$site/"
{ printf '%%s\n' '#!%{python}'; /usr/bin/tail -n +2 meson.py; } > "%{buildroot}%{_bindir}/meson"
chmod 0755 "%{buildroot}%{_bindir}/meson"
# Use canonical generated release metadata, no setuptools bootstrap.
/usr/bin/tar -xOzf '%{SOURCE1}' meson-%{version}/PKG-INFO > "$meta/METADATA"
/usr/bin/tar -xOzf '%{SOURCE1}' meson-%{version}/meson.egg-info/entry_points.txt > "$meta/entry_points.txt"
/usr/bin/tar -xOzf '%{SOURCE1}' meson-%{version}/meson.egg-info/top_level.txt > "$meta/top_level.txt"
grep -Fx 'Version: %{version}' "$meta/METADATA"
install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/COPYING"
install -m 0644 README.md "%{buildroot}%{_datadir}/doc/packages/%{name}/README.md"
install -m 0644 man/meson.1 "%{buildroot}%{_mandir}/man1/meson.1"
install -m 0644 data/shell-completions/bash/meson "%{buildroot}%{_datadir}/bash-completion/completions/meson"
install -m 0644 data/shell-completions/zsh/_meson "%{buildroot}%{_datadir}/zsh/site-functions/_meson"
# Linux polkit install service is not a native macOS component.

%check
source_dir="$PWD"
export PATH="%{app}/bin:%{_bindir}:%{llvm}/bin:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="%{testsite}"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export CC="%{llvm}/bin/clang" CXX="%{llvm}/bin/clang++"
export MESON_TESTTHREADS=1
unset PYTHONHOME DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH PKG_CONFIG_PATH CMAKE_PREFIX_PATH CMAKE_MODULE_PATH CMAKE_TOOLCHAIN_FILE CMAKE_GENERATOR
export HOME="$PWD/daruma-test-home"
mkdir -p "$HOME"
export TMPDIR="$(/usr/bin/mktemp -d /private/tmp/dm-meson.XXXXXX)"
# Verify stage through installed entry point and ordinary synthetic C++ consumer first.
site="%{buildroot}%{pythonsite}"
mkdir "$TMPDIR/probe"
cd "$TMPDIR/probe"
cat > meson.build <<'MESON'
project('daruma-meson-probe', 'cpp', default_options: ['cpp_std=c++17'])
exe = executable('daruma-probe', 'probe.cc', install: true)
test('native-cpp', exe)
MESON
cat > probe.cc <<'CPP'
#include <iostream>
int main() { std::cout << "Daruma Meson" << std::endl; }
CPP
export PYTHONPATH="$site:%{testsite}"
%{python} -B -P - <<'PY'
from pathlib import Path
from importlib.metadata import version
import mesonbuild.coredata,sys
assert sys.executable == "%{python}"
assert Path(mesonbuild.coredata.__file__).is_relative_to("%{buildroot}%{pythonsite}")
assert version("meson") == "%{version}"
assert mesonbuild.coredata.version == "%{version}"
PY
"%{buildroot}%{_bindir}/meson" --version
CC=%{_bindir}/gcc-16 CXX=%{_bindir}/g++-16 "%{buildroot}%{_bindir}/meson" setup --prefix=/usr/local _build
"%{buildroot}%{_bindir}/meson" compile -C _build -j1
"%{buildroot}%{_bindir}/meson" test -C _build --print-errorlogs
DESTDIR="$TMPDIR/staged" "%{buildroot}%{_bindir}/meson" install -C _build
"$TMPDIR/staged/usr/local/bin/daruma-probe" | grep -Fx 'Daruma Meson'
/usr/bin/file "$TMPDIR/staged/usr/local/bin/daruma-probe" | grep -F arm64
printf 'Daruma staged Meson consumer PASS\n'
# Preserve original native test entrypoint. A single worker prevents competing with GCC.
cd "$source_dir"
export PYTHONPATH="%{testsite}"
%{python} -B ./run_tests.py --backend=ninja -j1

%files
%defattr(-,root,wheel,-)
%{_bindir}/meson
%{pythonsite}/mesonbuild/
%{pythonsite}/meson-%{version}.dist-info/
%{_mandir}/man1/meson.1*
%{_datadir}/bash-completion/completions/meson
%{_datadir}/zsh/site-functions/_meson
%license %{_defaultlicensedir}/%{name}/COPYING
%doc %{_datadir}/doc/packages/%{name}/README.md
