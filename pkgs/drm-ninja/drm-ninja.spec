# SPEC file for drm-ninja
# Daruma - a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #353
# https://github.com/Nijida-Studio/Daruma-Project/issues/353

Name:           drm-ninja
Version:        1.13.2
Release:        1
Summary:        Native small fast build executor
License:        Apache-2.0
URL:            https://ninja-build.org/
Source0:        https://github.com/ninja-build/ninja/archive/refs/tags/v%{version}.tar.gz#/ninja-%{version}.tar.gz
Source99:       daruma-dsym.sh
# Upstream PR #2771 merged 2026-05-11: test-only portable scheduling check.
# https://github.com/ninja-build/ninja/commit/28d54089829808f5b8760eafaa312781c11acd60
Patch0:         ninja-1.13.2-upstream-28d5408.patch
# Upstream release tag commit 3441b633c2fe2c494e958780ba0f4227b1327634.
# Independently retrieved tag and exact commit archive contain matching trees.
# Reconstructed Git tree from archive: 70dd1324a3997a3ce38bfe70a8291b2ef4a0bf65.
# The upstream tag is lightweight and the commit unsigned.
Requires:       daruma-skeleton
Requires:       drm-gcc >= 16.2.0
Requires:       drm-python
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-cmake
BuildRequires:  drm-patch
BuildRequires:  drm-googletest-devel
BuildRequires:  drm-python
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       ninja = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Ninja executes explicitly described dependency graphs with fast incremental
builds, parallel jobs, dependency-file tracking and command-line tools for
inspecting build plans. Native arm64 executable with the upstream browse
tool using Daruma Python. This release uses the original scanner sources
shipped in the verified upstream archive; scanner regeneration using re2c
and HTML manual rendering using AsciiDoc are separate optional tooling.

%package debug
Summary:        Matching native debugging symbols and sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Mach-O dSYM bundle and matching C++ sources for the Ninja executable.

%prep
printf '%%s  %%s\n' 974d6b2f4eeefa25625d34da3cb36bdcebe7fbce40f4c16ac0835fd1c0cbae17 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' a402747235eafeaa4a6d53c1697a98e718e0a90dcfe9e5c35d97487f63a2d286 '%{PATCH0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n ninja-%{version}
%{__patch} --fuzz=0 -p1 < '%{PATCH0}'

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
unset CMAKE_PREFIX_PATH CMAKE_MODULE_PATH CMAKE_TOOLCHAIN_FILE CMAKE_GENERATOR
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CXXFLAGS="-g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LDFLAGS="-arch arm64 -L%{_libdir}"
%{_bindir}/cmake -S . -B native-build -G 'Unix Makefiles' \
  -DCMAKE_BUILD_TYPE=RelWithDebInfo -DCMAKE_CXX_STANDARD=17 \
  -DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_OSX_SYSROOT="$SDKROOT" \
  -DCMAKE_INSTALL_PREFIX="%{_prefix}" -DCMAKE_INSTALL_BINDIR=bin \
  -DCMAKE_MAKE_PROGRAM="%{__make}" \
  -DCMAKE_PREFIX_PATH="%{_prefix}" -DCMAKE_IGNORE_PREFIX_PATH=/opt/homebrew \
  -DCMAKE_FIND_PACKAGE_PREFER_CONFIG=ON \
  -DGTest_DIR="%{_libdir}/cmake/GTest" -DFETCHCONTENT_FULLY_DISCONNECTED=ON \
  -DRE2C=RE2C-NOTFOUND -DBUILD_TESTING=ON \
  -DNINJA_PYTHON=/opt/daruma.opt/python/bin/python3
%{_bindir}/cmake --build native-build --parallel 2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
DESTDIR="%{buildroot}" %{_bindir}/cmake --install native-build
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{_datadir}/bash-completion/completions" "%{buildroot}%{_datadir}/zsh/site-functions" "%{buildroot}%{_datadir}/vim/vimfiles/syntax"
/usr/bin/install -m 0644 README.md doc/manual.asciidoc "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
/usr/bin/install -m 0644 misc/bash-completion "%{buildroot}%{_datadir}/bash-completion/completions/ninja"
/usr/bin/install -m 0644 misc/zsh-completion "%{buildroot}%{_datadir}/zsh/site-functions/_ninja"
/usr/bin/install -m 0644 misc/ninja.vim "%{buildroot}%{_datadir}/vim/vimfiles/syntax/ninja.vim"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"
# Shared dSYM helper stages C, header and generated source files. Ninja is C++.
find src -type f -name '*.cc' -print > .daruma-cxx-sources
/usr/local/bin/bsdtar -cf .daruma-cxx-source.tar -T .daruma-cxx-sources
/usr/local/bin/bsdtar -xf .daruma-cxx-source.tar -C "%{buildroot}%{debug_path}/source"

%check
export PATH="/opt/daruma.opt/python/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{_bindir}/ctest --test-dir native-build --output-on-failure --verbose -j1
# Four original upstream Python unittest modules, including macOS pty tests.
# Use stdlib discovery rather than an unmanaged pytest installation.
# Darwin script(1) echoes an EOF control marker into PTY output if stdin is
# inherited from a closed/disconnected build runner. Keep a quiet stdin pipe
# open for the duration, matching an idle interactive terminal. No tests or
# expected output are changed.
(cd native-build && /opt/daruma.opt/python/bin/python3 - <<'PYTEST'
import subprocess, sys
with subprocess.Popen([sys.executable, '-m', 'unittest', 'discover', '-s', '../misc', '-p', '*_test.py', '-v'], stdin=subprocess.PIPE) as test:
    status = test.wait(timeout=180)
sys.exit(status)
PYTEST
)
NINJA="%{buildroot}%{_bindir}/ninja"
test "$(/usr/bin/lipo -archs "$NINJA")" = arm64
/usr/bin/otool -L "$NINJA"
if /usr/bin/otool -L "$NINJA" | sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
test "$("$NINJA" --version)" = '%{version}'
"$NINJA" -t list | grep -F 'browse'
mkdir -p native-consumer
cat > native-consumer/build.ninja <<'NINJA'
rule greet
  command = /bin/echo hello > $out
build hello.txt: greet
default hello.txt
NINJA
"$NINJA" -C native-consumer -j2
grep -Fx hello native-consumer/hello.txt
"$NINJA" -C native-consumer -j2 | grep -F 'no work to do'
"$NINJA" -C native-consumer -t graph hello.txt | grep -F 'hello.txt'

%files
%defattr(-,root,wheel,-)
%{_bindir}/ninja
%{_datadir}/bash-completion/completions/ninja
%{_datadir}/zsh/site-functions/_ninja
%{_datadir}/vim/vimfiles/syntax/ninja.vim
%doc %{_defaultdocdir}/packages/%{name}
%license %{_defaultlicensedir}/%{name}

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
