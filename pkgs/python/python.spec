# Daruma — a Nijida Studio project
# Copyright (c) 2027 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Package Epic: https://github.com/Nijida-Studio/Daruma-Project/issues/417
# Stage 6 catalog Item: https://github.com/Nijida-Studio/Daruma-Project/issues/418
# SPEC and build Work task: https://github.com/Nijida-Studio/Daruma-Project/issues/421
# Patch documentation: https://github.com/Nijida-Studio/Daruma-Project/issues/422
# Completed bootstrap: https://github.com/Nijida-Studio/Daruma-Project/issues/171
# Preserve drm-python 3.15.3-1 history; normal update, not multiversion.
Name:           python
Version:        3.15.3
Release:        2
Summary:        Native Python interpreter, standard library and experimental JIT
License:        Python-2.0
URL:            https://www.python.org/
Source0:        https://www.python.org/ftp/python/%{version}/Python-%{version}.tar.xz
Source1:        https://www.python.org/ftp/python/%{version}/Python-%{version}.tar.xz.sigstore
Source99:       daruma-dsym.sh
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
# Require the Mach-O metadata correction for native JIT stencils.
BuildRequires:  drm-llvm21 >= 21.1.8-2
BuildRequires:  drm-pkgconf
BuildRequires:  drm-mpdecimal-devel
BuildRequires:  drm-gdbm-devel
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-expat-devel
BuildRequires:  drm-sqlite
BuildRequires:  drm-libffi-devel
BuildRequires:  drm-bzip2-devel
BuildRequires:  drm-xz-devel
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-zstd-devel
BuildRequires:  drm-ncurses-devel
BuildRequires:  drm-readline-devel
BuildRequires:  drm-openssl-devel
BuildRequires:  drm-tcl-devel >= 8.6.19
BuildRequires:  drm-tk-devel >= 8.6.19
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__xz}
Requires:       daruma-skeleton
Requires:       drm-mpdecimal
Requires:       drm-gdbm
Requires:       drm-gettext
Requires:       drm-gdbm-compat
Requires:       drm-expat
Requires:       drm-sqlite
Requires:       drm-libffi
Requires:       drm-bzip2
Requires:       drm-xz
Requires:       drm-zlib
Requires:       drm-zstd
Requires:       drm-ncurses
Requires:       drm-readline
Requires:       drm-openssl
Requires:       drm-ca-certificates
Provides:       python3 = %{version}-%{release}
Provides:       drm-python = %{version}-%{release}
Obsoletes:      drm-python < %{version}-%{release}
%global app /opt/daruma.opt/python
%global pyver 3.15
%global llvm /opt/daruma.opt/llvm21
%global tcl /opt/daruma.opt/tcl
%global tk /opt/daruma.opt/tk
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native Python for Apple Silicon Daruma, including the standard library,
shared interpreter library, bundled pip and the experimental LLVM 21-built
JIT. Tkinter and IDLE are optional separate packages. The independent prefix
avoids replacing interpreters supplied by other installations.

%package devel
Summary:        Headers and metadata for native Python extensions
Requires:       %{name} = %{version}-%{release}
# python3-config --embed --ldflags explicitly names -lintl.
Requires:       drm-gettext-devel
Provides:       drm-python-devel = %{version}-%{release}
Obsoletes:      drm-python-devel < %{version}-%{release}
%description devel
Development headers, native library configuration and pkg-config metadata.

%package static-devel
Summary:        Native Python static archive and development dependencies
Requires:       %{name}-devel = %{version}-%{release}
Requires:       drm-gettext-devel
%description static-devel
Static interpreter archive for optional embedding with the native shared
system library providers; a wholly static macOS executable is not promised.

%package doc
Summary:        Python manual pages
Requires:       %{name} = %{version}-%{release}
%description doc
The upstream manual pages for this Python interpreter.

%package tkinter
Summary:        Python bindings for the native Aqua Tk toolkit
Requires:       %{name} = %{version}-%{release}
Requires:       drm-tcl >= 8.6.19
Requires:       drm-tk >= 8.6.19
Provides:       drm-python-tkinter = %{version}-%{release}
Obsoletes:      drm-python-tkinter < %{version}-%{release}
%description tkinter
Optional Tkinter graphical toolkit bindings using Daruma Tcl and native Aqua Tk.
The Tk-specific graphical acceptance remains tracked separately in TK-001.

%package idle
Summary:        Python IDLE graphical development environment
Requires:       %{name}-tkinter = %{version}-%{release}
Provides:       drm-python-idle = %{version}-%{release}
Obsoletes:      drm-python-idle < %{version}-%{release}
%description idle
Optional IDLE editor and interactive shell using Tkinter.

%package debug
Summary:        Matching Python Mach-O debug symbols
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
Provides:       drm-python-debug = %{version}-%{release}
Obsoletes:      drm-python-debug < %{version}-%{release}
%description debug
Debug symbols matching the native interpreter and extension modules,
including optional Tkinter symbols for use when that package is installed.

%package debugsrc
Summary:        Corresponding Python C sources and generated headers
Requires:       %{name}-debug = %{version}-%{release}
AutoReqProv:    no
%description debugsrc
The original and generated C sources and headers corresponding to the
packaged final interpreter and modules; distinct from the source RPM.

%prep
# Source archive verified with the upstream Sigstore identity before staging.
printf '%%s  %%s\n' 56662f9aa410e0477977b21dcda5f81884e5e0083c915e7259d2f4ccde4fb1a8 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' a508ff9899e81d78cdda4f7c82751bb126b7cbcf7a2bcbf3e2149f79106d1fb5 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n Python-%{version}

%build
export PATH="%{llvm}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH PYTHONPATH PYTHONHOME PYTHONUSERBASE PYTHONSTARTUP PYTHON_FOR_REGEN PYTHON_JIT TCLLIBPATH TK_LIBRARY TCL_LIBRARY
export CC="%{llvm}/bin/clang" CXX="%{llvm}/bin/clang++" SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG="%{_bindir}/pkgconf" PKG_CONFIG_LIBDIR="%{tk}/lib/pkgconfig:%{tcl}/lib/pkgconfig:%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export CPPFLAGS='-I%{_includedir}' LDFLAGS='-arch arm64 -L%{_libdir}'
export CFLAGS="-O2 -g -gdwarf-4 -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LLVM_VERSION=21 LLVM_TOOLS_INSTALL_DIR="%{llvm}"
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
mkdir -p "$HOME" "$TMPDIR" bootstrap-build final-build
# Self-contained same-source compiler for the JIT generator; only this private
# bootstrap omits test modules and pip. It is not shipped or installed.
test "$(%{llvm}/bin/llvm-config --assertion-mode)" = ON
src="$PWD"
(cd bootstrap-build; "$src/configure" --prefix="$src/bootstrap-private" --disable-test-modules --with-system-expat --with-system-libmpdec --with-openssl=%{_prefix} --with-openssl-rpath=auto --with-ensurepip=no --enable-experimental-jit=no; %{__make} -j2)
bootstrap="$src/bootstrap-build/python.exe"
test -x "$bootstrap"
"$bootstrap" -I -c 'import sys; assert sys.version_info[:3] == (3,15,3)'
cd final-build
export PYTHON_FOR_REGEN="$bootstrap"
"$src/configure" --prefix=%{app} --enable-shared --with-system-expat --with-system-libmpdec --with-openssl=%{_prefix} --with-openssl-rpath=auto --with-dbmliborder=gdbm:ndbm --with-ensurepip=install --enable-experimental-jit=yes
%{__make} -j2

%install
export PATH="%{llvm}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
cd final-build
# The installed predecessor can satisfy pip's normal requirement probe even
# when DESTDIR lacks pip. Use the same upstream ensurepip bundled-wheel flow
# with explicit ignore-installed staging; never uninstall or reuse host pip.
%{__make} install DESTDIR="%{buildroot}" ENSUREPIP=no
DYLD_LIBRARY_PATH="$PWD" ./python.exe -I -B - "%{buildroot}" <<'PY'
import ensurepip, pathlib, sys
root = pathlib.Path(sys.argv[1]).resolve()
assert root.is_dir() and root.name == "BUILDROOT"
app = root / "%{app}".lstrip("/")
# There must be a staged interpreter, but not an external pip installation.
assert (app / "bin/python%{pyver}").is_file()
assert not (app / "lib/python%{pyver}/site-packages/pip").exists()
original = ensurepip._run_pip

def stage_only(args, additional_paths=None):
    assert args[0] == "install" and "--no-index" in args and "--root" in args
    assert pathlib.Path(args[args.index("--root") + 1]).resolve() == root
    assert "--upgrade" not in args and "--force-reinstall" not in args
    return original([*args, "--ignore-installed"], additional_paths)

ensurepip._run_pip = stage_only
ensurepip.bootstrap(root=str(root))
PY
cd ..
/usr/bin/install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{app}" "%{debug_path}"
# Only the final interpreter is packaged. The private bootstrap's generated
# sources are not debug sources for the shipped binary.
rm -rf "%{buildroot}%{debug_path}/source/bootstrap-build"
# Extension modules are Mach-O bundles; include their matching symbols as well.
find "%{buildroot}%{app}/lib/python%{pyver}/lib-dynload" -type f -name '*.so' | while IFS= read -r file; do
  bundle="%{buildroot}%{debug_path}/symbols/${file##*/}.dSYM"
  /usr/bin/dsymutil "$file" -o "$bundle"
  test "$(/usr/bin/dwarfdump --uuid "$file" | awk '{print $2}')" = "$(/usr/bin/dwarfdump --uuid "$bundle" | awk '{print $2}')"
done

%check
export PATH="%{llvm}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
export TCL_LIBRARY="%{tcl}/lib/tcl8.6" TK_LIBRARY="%{tk}/lib/tk8.6"
root="%{buildroot}%{app}"
# Assert the private RPM root owns the bundled pip, not the live predecessor.
for launcher in "$root/bin/pip3" "$root/bin/pip%{pyver}"; do
  test -x "$launcher"
  test "$(/usr/bin/head -1 "$launcher")" = '#!%{app}/bin/python%{pyver}'
done
test -f "$root/lib/python%{pyver}/site-packages/pip/__init__.py"
DYLD_LIBRARY_PATH="$root/lib" "$root/bin/python%{pyver}" -I -B -m pip --version | grep -F "$root/lib/python%{pyver}/site-packages/pip"
for f in "$root/bin/python%{pyver}" "$root/lib/libpython%{pyver}.dylib" "$root/lib/python%{pyver}/lib-dynload/"*.so; do
  test "$(/usr/bin/lipo -archs "$f")" = arm64
  if /usr/bin/otool -L "$f" | grep -E '^[[:space:]]+/opt/homebrew/|^[[:space:]]+/Library/Frameworks/Python.framework/|^[[:space:]]+/opt/daruma.org/rpm/build/'; then exit 1; fi
done
test "$(/usr/bin/lipo -archs "$root/lib/python%{pyver}/config-"*/libpython%{pyver}.a)" = arm64
# Match source and symbols of the final interpreter before original tests.
DEBUG="%{buildroot}%{debug_path}"
/usr/bin/cmp final-build/pyconfig.h "$DEBUG/source/final-build/pyconfig.h"
/usr/bin/cmp Python/ceval.c "$DEBUG/source/Python/ceval.c"
test ! -e "$DEBUG/source/bootstrap-build"
/usr/bin/dwarfdump --debug-info "$DEBUG/symbols/libpython%{pyver}.dylib.dSYM" | awk 'index($0,"%{debug_path}/source/final-build") {found=1} END {exit !found}'
/usr/bin/otool -L "$root/lib/python%{pyver}/lib-dynload/"_tkinter*.so | grep -F '%{tk}/lib/libtk8.6.dylib'
/usr/bin/otool -L "$root/lib/python%{pyver}/lib-dynload/"_tkinter*.so | grep -F '%{tcl}/lib/libtcl8.6.dylib'
cd final-build
DYLD_LIBRARY_PATH="$PWD" ./python.exe -I -c 'import sys, ssl, sqlite3, decimal, dbm.gnu, pyexpat, ctypes, bz2, lzma, zlib, compression.zstd, readline, curses, tkinter, idlelib, ensurepip; assert sys._jit.is_available(); assert sys._jit.is_enabled(); assert tkinter.Tcl().eval("info patchlevel") == "8.6.19"; print(sys.version, ssl.OPENSSL_VERSION, sqlite3.sqlite_version, decimal.__libmpdec_version__, "JIT enabled by default, native Tcl/Tk binding imported")'
# Use a private, short directory for Darwin UNIX sockets. Query the same
# Darwin group list as getgroups(2) and the same database as Daruma ncurses.
checktmp="$(/usr/bin/mktemp -d /tmp/dpy.XXXXXX)"
/usr/bin/chgrp "$(/usr/bin/id -g)" "$checktmp"
mkdir "$checktmp/bin"
ln -s /usr/bin/id "$checktmp/bin/id"
export TMPDIR="$checktmp" PATH="$checktmp/bin:$PATH" TERMINFO="%{_datadir}/terminfo"
test -d "$TERMINFO"
test "$(command -v infocmp)" = "%{_bindir}/infocmp"
infocmp -l1 dumb > /dev/null
# System shells and empty environments do not pass DYLD_LIBRARY_PATH.
# Give a private copy of the launcher a short absolute path to this build's
# libpython, also valid when venv copies the launcher. Keep the RPM unchanged.
lib=libpython%{pyver}.dylib
cmp "$root/bin/python%{pyver}" ./python.exe
cmp "$root/lib/$lib" "./$lib"
ln -s "$PWD/$lib" "$checktmp/$lib"
cp ./python.exe ./python-check.exe
trap '/bin/rm -f ./python-check.exe "$checktmp/$lib" "$checktmp/bin/id"; /bin/rmdir "$checktmp/bin" "$checktmp"' EXIT
/usr/bin/install_name_tool -change "%{app}/lib/$lib" "$checktmp/$lib" ./python-check.exe
/usr/bin/codesign --force --sign - --timestamp=none ./python-check.exe
/usr/bin/codesign --verify --strict ./python-check.exe
/usr/bin/otool -L ./python-check.exe | grep -F "$checktmp/$lib"
./python-check.exe -I -c 'import sys; assert sys._jit.is_available() and sys._jit.is_enabled()'
# Upstream standard regression target deliberately excludes interactive GUI
# resources; the complete Aqua GUI acceptance is tracked in TK-001 / MS8.
%{__make} test TESTPYTHON='$(RUNSHARED) ./python-check.exe -E $(TESTPYTHONOPTS)' TESTOPTS="-j2 --tempdir=$checktmp" > daruma-python-test.log 2>&1 || { cat daruma-python-test.log; exit 1; }
cat daruma-python-test.log
cmp "$root/bin/python%{pyver}" ./python.exe
cmp "$root/lib/$lib" "./$lib"
/usr/bin/otool -L "$root/bin/python%{pyver}" | grep -F "%{app}/lib/$lib"

%files
%defattr(-,root,wheel,-)
%dir %{app}/bin
%{app}/bin/python3
%{app}/bin/python%{pyver}
%{app}/bin/pip3
%{app}/bin/pip%{pyver}
%{app}/bin/pydoc3
%{app}/bin/pydoc%{pyver}
%dir %{app}/lib
%{app}/lib/libpython%{pyver}.dylib
# Intentional reviewed recursive payload: complete upstream standard library,
# standard test fixtures/modules, installed bundled pip and generated bytecode.
# Development metadata, GUI components and static archive belong elsewhere.
%{app}/lib/python%{pyver}
%exclude %{app}/lib/python%{pyver}/tkinter
%exclude %{app}/lib/python%{pyver}/idlelib
%exclude %{app}/lib/python%{pyver}/lib-dynload/_tkinter.cpython-315-darwin.so
%exclude %{app}/lib/python%{pyver}/config-%{pyver}-darwin
%license %{_defaultlicensedir}/%{name}/LICENSE

%files devel
# Intentional recursive payload: upstream public/generated Python headers.
%dir %{app}/include
%{app}/include/python%{pyver}
%{app}/bin/python3-config
%{app}/bin/python%{pyver}-config
%dir %{app}/lib/python%{pyver}/config-%{pyver}-darwin
%{app}/lib/python%{pyver}/config-%{pyver}-darwin/Makefile
%{app}/lib/python%{pyver}/config-%{pyver}-darwin/Setup
%{app}/lib/python%{pyver}/config-%{pyver}-darwin/Setup.bootstrap
%{app}/lib/python%{pyver}/config-%{pyver}-darwin/Setup.local
%{app}/lib/python%{pyver}/config-%{pyver}-darwin/Setup.stdlib
%{app}/lib/python%{pyver}/config-%{pyver}-darwin/config.c
%{app}/lib/python%{pyver}/config-%{pyver}-darwin/config.c.in
%{app}/lib/python%{pyver}/config-%{pyver}-darwin/install-sh
%{app}/lib/python%{pyver}/config-%{pyver}-darwin/makesetup
%{app}/lib/python%{pyver}/config-%{pyver}-darwin/python-config.py
%{app}/lib/python%{pyver}/config-%{pyver}-darwin/python.o
%dir %{app}/lib/pkgconfig
%{app}/lib/pkgconfig/python-%{pyver}-embed.pc
%{app}/lib/pkgconfig/python-%{pyver}.pc
%{app}/lib/pkgconfig/python3-embed.pc
%{app}/lib/pkgconfig/python3.pc

%files static-devel
%{app}/lib/python%{pyver}/config-%{pyver}-darwin/libpython%{pyver}.a

%files doc
%dir %{app}/share
%dir %{app}/share/man
%dir %{app}/share/man/man1
%{app}/share/man/man1/python3.1
%{app}/share/man/man1/python%{pyver}.1

%files tkinter
# Intentional recursive payload: upstream optional Tkinter module and bytecode.
%{app}/lib/python%{pyver}/tkinter
%{app}/lib/python%{pyver}/lib-dynload/_tkinter.cpython-315-darwin.so

%files idle
%{app}/bin/idle3
%{app}/bin/idle%{pyver}
# Intentional recursive payload: upstream optional IDLE library, data and tests.
%{app}/lib/python%{pyver}/idlelib

%files debug
# Intentional reviewed recursive payload: matching structured dSYM bundles.
%dir %{debug_path}
%{debug_path}/symbols

%files debugsrc
# Intentional reviewed recursive payload: matching C/headers and generated
# final-build source data; private bootstrap-only generated data excluded.
%dir %{debug_path}
%{debug_path}/source
