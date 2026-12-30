# Daruma — a Nijida Studio project
# ODTS Task: #171 https://github.com/Nijida-Studio/Daruma-Project/issues/171
Name:           drm-python
Version:        3.15.3
Release:        1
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
%description devel
Development headers, native library configuration and pkg-config metadata.

%package tkinter
Summary:        Python bindings for the native Aqua Tk toolkit
Requires:       %{name} = %{version}-%{release}
Requires:       drm-tcl >= 8.6.19
Requires:       drm-tk >= 8.6.19
%description tkinter
Optional Tkinter graphical toolkit bindings using Daruma Tcl and native Aqua Tk.
The Tk-specific graphical acceptance remains tracked separately in TK-001.

%package idle
Summary:        Python IDLE graphical development environment
Requires:       %{name}-tkinter = %{version}-%{release}
%description idle
Optional IDLE editor and interactive shell using Tkinter.

%package debug
Summary:        Matching Python Mach-O debug symbols and sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Debug symbols and source files matching the native interpreter and modules.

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
(cd bootstrap-build; "$src/configure" --prefix="$src/bootstrap-private" --disable-test-modules --with-system-expat --with-system-libmpdec --with-openssl=%{_prefix} --with-openssl-rpath=auto --with-ensurepip=no --enable-experimental-jit=no; %{__make} -j4)
bootstrap="$src/bootstrap-build/python.exe"
test -x "$bootstrap"
"$bootstrap" -I -c 'import sys; assert sys.version_info[:3] == (3,15,3)'
cd final-build
export PYTHON_FOR_REGEN="$bootstrap"
"$src/configure" --prefix=%{app} --enable-shared --with-system-expat --with-system-libmpdec --with-openssl=%{_prefix} --with-openssl-rpath=auto --with-dbmliborder=gdbm:ndbm --with-ensurepip=install --enable-experimental-jit=yes
%{__make} -j4

%install
export PATH="%{llvm}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
cd final-build
%{__make} install DESTDIR="%{buildroot}"
cd ..
/usr/bin/install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{app}" "%{debug_path}"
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
for f in "$root/bin/python%{pyver}" "$root/lib/libpython%{pyver}.dylib" "$root/lib/python%{pyver}/lib-dynload/"*.so; do
  test "$(/usr/bin/lipo -archs "$f")" = arm64
  if /usr/bin/otool -L "$f" | grep -E '^[[:space:]]+/opt/homebrew/|^[[:space:]]+/Library/Frameworks/Python.framework/|^[[:space:]]+/opt/daruma.org/rpm/build/'; then exit 1; fi
done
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
%{__make} test TESTPYTHON='$(RUNSHARED) ./python-check.exe -E $(TESTPYTHONOPTS)' TESTOPTS="-j4 --tempdir=$checktmp" > daruma-python-test.log 2>&1 || { cat daruma-python-test.log; exit 1; }
cat daruma-python-test.log
cmp "$root/bin/python%{pyver}" ./python.exe
cmp "$root/lib/$lib" "./$lib"
/usr/bin/otool -L "$root/bin/python%{pyver}" | grep -F "%{app}/lib/$lib"

%files
%defattr(-,root,wheel,-)
%{app}/bin
%exclude %{app}/bin/idle*
%exclude %{app}/bin/python*-config
%{app}/lib
%exclude %{app}/lib/python%{pyver}/tkinter
%exclude %{app}/lib/python%{pyver}/idlelib
%exclude %{app}/lib/python%{pyver}/lib-dynload/_tkinter*.so
%exclude %{app}/lib/python%{pyver}/config-*
%exclude %{app}/lib/pkgconfig
%{app}/share
%license %{_defaultlicensedir}/%{name}/LICENSE

%files devel
%{app}/include
%{app}/bin/python*-config
%{app}/lib/python%{pyver}/config-*
%{app}/lib/pkgconfig

%files tkinter
%{app}/lib/python%{pyver}/tkinter
%{app}/lib/python%{pyver}/lib-dynload/_tkinter*.so

%files idle
%{app}/bin/idle*
%{app}/lib/python%{pyver}/idlelib

%files debug
%{debug_path}
