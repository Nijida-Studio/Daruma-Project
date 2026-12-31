# Daruma — a Nijida Studio project
# SPDX-License-Identifier: Apache-2.0
# ODTS Task #373 — Zybbre prerequisite #82
# Source-only candidate; native Meson and full binary acceptance are pending.
%global py_home /opt/daruma.opt/python
%global llvm /opt/daruma.opt/llvm21
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}
Name:           drm-glib
Version:        2.90.3
Release:        1
Summary:        Cross-platform C utility, object and I/O libraries
License:        LGPL-2.1-or-later AND GPL-2.0-or-later
URL:            https://gitlab.gnome.org/GNOME/glib
Source0:        https://download.gnome.org/sources/glib/2.90/glib-%{version}.tar.xz
# SHA256: 03210c169b2e5f122fd7e12070c7423f4fbf9139cecdeb9c6a11ef4d46773574
Source1:        glib-2.90.3-daruma-consumer.c
# SHA256: c42f94f8824ee2e67c6a268351d226c43da4ec5acb5031331993527fac8cfff6
Source99:       daruma-dsym.sh
# PB: ensure the child diagnostics use the locale asserted by the original test.
Patch0:         glib-2.90.3-test-diagnostics-c-locale.patch
# SHA256: e3c08761acfcbfebbee6a69040f447a87bff7d74bb5204f782479d64d25e0037

Requires:       daruma-skeleton
Requires:       drm-pcre2
Requires:       drm-libffi
Requires:       drm-zlib
Requires:       drm-libiconv
Requires:       drm-gettext
Provides:       glib2 = %{version}-%{release}
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-meson >= 1.4.0
BuildRequires:  drm-ninja
BuildRequires:  drm-python >= 3.15
BuildRequires:  drm-python < 3.16
BuildRequires:  drm-llvm21
BuildRequires:  drm-pkgconf
BuildRequires:  drm-pcre2-devel >= 10.32
BuildRequires:  drm-libffi-devel >= 3.0.0
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-libxml2
BuildRequires:  drm-libarchive
BuildRequires:  drm-patch
BuildRequires:  %{__tar}
BuildRequires:  %{__xz}

%description
Native GLib for Apple Silicon macOS provides a portable C utility library,
collections, threads, main-loop and event dispatch, the GObject type system,
GModule, GIO and the modern GIRepository C API. Cocoa, kqueue, xattr and
native Darwin platform features are selected by upstream Meson probes.
GLib is independent of the GTK graphical toolkit.

%package devel
Summary:        GLib headers, static libraries and build metadata
Requires:       %{name} = %{version}-%{release}
Requires:       %{name}-tools = %{version}-%{release}
Requires:       drm-pcre2-devel
Requires:       drm-libffi-devel
Requires:       drm-zlib-devel
Requires:       drm-libiconv-devel
Requires:       drm-gettext-devel
Provides:       glib2-devel = %{version}-%{release}
Provides:       pkgconfig(glib-2.0) = %{version}
Provides:       pkgconfig(gobject-2.0) = %{version}
Provides:       pkgconfig(gio-2.0) = %{version}
Provides:       pkgconfig(gio-unix-2.0) = %{version}
Provides:       pkgconfig(gmodule-2.0) = %{version}
Provides:       pkgconfig(gmodule-no-export-2.0) = %{version}
Provides:       pkgconfig(gmodule-export-2.0) = %{version}
Provides:       pkgconfig(gthread-2.0) = %{version}
Provides:       pkgconfig(girepository-2.0) = %{version}
%description devel
Public and generated native headers, linker aliases, static archives, schema
and resource definitions, Autoconf macros and pkg-config files for GLib,
GObject, GIO, GModule, GThread and GIRepository.

%package tools
Summary:        GLib code generators, inspection and development utilities
Requires:       %{name} = %{version}-%{release}
Requires:       drm-python >= 3.15
Requires:       drm-python < 3.16
Requires:       drm-gettext
%description tools
Python-native code generation, GLib resource compilation, GObject and
GIRepository inspection utilities and test/report tools. Core runtime schema
and module registration utilities remain in the main package.

%package debug
Summary:        Native GLib debugging symbols and corresponding sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching Mach-O dSYM bundles, native source files and upstream GDB helpers.

%prep
printf '%%s  %%s\n' 03210c169b2e5f122fd7e12070c7423f4fbf9139cecdeb9c6a11ef4d46773574 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' c42f94f8824ee2e67c6a268351d226c43da4ec5acb5031331993527fac8cfff6 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' e3c08761acfcbfebbee6a69040f447a87bff7d74bb5204f782479d64d25e0037 '%{PATCH0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n glib-%{version}
%{__patch} --fuzz=0 -p1 < '%{PATCH0}'

%build
# Use actual native LLVM/Cocoa-compatible compiler and isolated Meson.
cat > daruma-glib-env.sh <<'ENV'
export PATH="%{py_home}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C LANG=C
unset CFLAGS CPPFLAGS CXXFLAGS OBJCFLAGS OBJCXXFLAGS FFLAGS FCFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH PYTHONHOME PYTHONPATH PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CC="%{llvm}/bin/clang" CXX="%{llvm}/bin/clang++" OBJC="%{llvm}/bin/clang" OBJCXX="%{llvm}/bin/clang++"
export CFLAGS="-arch arm64 -isysroot $SDKROOT -gdwarf-4 -g -I%{_includedir} -fdebug-prefix-map=$PWD=%{debug_path}/source"
export CXXFLAGS="$CFLAGS" OBJCFLAGS="$CFLAGS" OBJCXXFLAGS="$CFLAGS"
export LDFLAGS="-arch arm64 -isysroot $SDKROOT -L%{_libdir} -Wl,-headerpad_max_install_names"
export PKG_CONFIG="%{_bindir}/pkgconf" PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export NINJA="%{_bindir}/ninja"
ENV
. ./daruma-glib-env.sh
test "$(/usr/bin/uname -m)" = arm64
test "$(command -v meson)" = "%{_bindir}/meson"
%{py_home}/bin/python3.15 -c 'import sys; assert sys.version_info[:2] == (3,15)'
# The verified private baseline was shared. Both is upstream-supported on
# Darwin; static archives and actual static consumer require final qualification.
# Keep optional upstream feature probes, never download fallback dependencies.
meson setup daruma-build --prefix="%{_prefix}" --libdir=lib --buildtype=debugoptimized \
  --default-library=both --wrap-mode=nodownload -Dtests=true -Dnls=enabled
meson compile -C daruma-build -j1

%install
. ./daruma-glib-env.sh
DESTDIR="%{buildroot}" meson install -C daruma-build --no-rebuild
# These exact upstream Python commands use the native Daruma interpreter.
# Preserve their implementations, data paths and executable modes.
for script in gdbus-codegen glib-genmarshal glib-mkenums gtester-report; do
  f="%{buildroot}%{_bindir}/$script"
  test "$(head -n 1 "$f")" = '#!/usr/bin/env python3'
  /usr/bin/sed -i '' '1s|^#!/usr/bin/env python3$|#!%{py_home}/bin/python3.15|' "$f"
done
install -d "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{_defaultdocdir}/packages/%{name}"
install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
cp -R LICENSES "%{buildroot}%{_defaultlicensedir}/%{name}/"
install -m 0644 README.md NEWS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
# Exact production prefix is set at configure time; do not rewrite dylib IDs
# from buildroot paths. Reject unexpected providers or non-native objects.
for lib in glib gobject gio gmodule gthread girepository; do
  dylib="%{buildroot}%{_libdir}/lib$lib-2.0.0.dylib"
  archive="%{buildroot}%{_libdir}/lib$lib-2.0.a"
  test "$(/usr/bin/lipo -archs "$dylib")" = arm64
  test "$(/usr/bin/lipo -archs "$archive")" = arm64
  /usr/bin/otool -D "$dylib" | grep -Fx "%{_libdir}/lib$lib-2.0.0.dylib"
  if /usr/bin/otool -L "$dylib" | grep -Eq '/opt/homebrew/|/rpm/build/|/private/tmp/|/usr/lib/lib(pcre2|ffi|intl|iconv|z\.)'; then exit 1; fi
  /usr/bin/codesign --verify --strict "$dylib"
done
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
. ./daruma-glib-env.sh
# Build the original upstream test prerequisites, including gtester's XML
# fixture. Run all default registered tests; no extra exclusions or rewrites.
%{_bindir}/ninja -C daruma-build -j1 meson-test-prereq
meson test -C daruma-build --no-rebuild --num-processes 1 --print-errorlogs
meson introspect daruma-build --tests > daruma-test-inventory.json
# All staged metadata must resolve the actual Darwin-built libraries; use
# prefix relocation for our staged .pc files, not a global SDK or host change.
export PKG_CONFIG_PATH="%{buildroot}%{_libdir}/pkgconfig"
for module in glib-2.0 gobject-2.0 gio-2.0 gmodule-2.0 gmodule-no-export-2.0 gmodule-export-2.0 gthread-2.0 girepository-2.0 gio-unix-2.0; do
  test "$(pkgconf --define-prefix --modversion "$module")" = '%{version}'
  pkgconf --define-prefix --validate "$module"
done
# Same original benign consumer as the private qualification. Statically link
# the GLib archives in the second lane; retain real pkgconf dependency flags.
%{py_home}/bin/python3.15 - '%{SOURCE1}' '%{buildroot}%{_libdir}' <<'PY'
import os, shlex, subprocess, sys
from pathlib import Path
src, lib = sys.argv[1:]
pkgs = ['gio-2.0', 'gobject-2.0', 'glib-2.0']
pc = ['/usr/local/bin/pkgconf', '--define-prefix']
for mode in ('shared', 'static'):
    static = ['--static'] if mode == 'static' else []
    flags = shlex.split(subprocess.check_output(pc+static+['--cflags','--libs']+pkgs,text=True))
    assert any(flag.startswith('-I'+str(Path(lib).parent/'include/glib-2.0')) for flag in flags)
    if mode == 'static':
        names = {f'-l{n}-2.0': str(Path(lib)/f'lib{n}-2.0.a') for n in ('glib','gobject','gio','gmodule','gthread','girepository')}
        flags = [names.get(f,f) for f in flags]
        assert all(Path(names['-l'+n+'-2.0']).is_file() for n in ('glib','gobject','gio'))
        assert names['-lgio-2.0'] in flags
    exe = f'./daruma-glib-{mode}-consumer'
    command = [os.environ['CC'], '-arch','arm64','-isysroot',os.environ['SDKROOT'],src,'-L/usr/local/lib',*flags,'-o',exe]
    subprocess.run(command,check=True)
    env = {**os.environ,'DYLD_LIBRARY_PATH':lib}
    subprocess.run([exe],env=env,check=True)
    print(f'Daruma GLib native {mode} consumer PASS')
PY
# Exercise tool interpreter and data paths as ordinary installed commands.
for tool in glib-genmarshal glib-mkenums gtester-report; do
  "%{buildroot}%{_bindir}/$tool" --help >/dev/null
done

%files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/
%{_defaultdocdir}/packages/%{name}/
%{_libdir}/libglib-2.0.0.dylib
%{_libdir}/libgobject-2.0.0.dylib
%{_libdir}/libgio-2.0.0.dylib
%{_libdir}/libgmodule-2.0.0.dylib
%{_libdir}/libgthread-2.0.0.dylib
%{_libdir}/libgirepository-2.0.0.dylib
%dir %{_libdir}/gio
%dir %{_libdir}/gio/modules
%dir %{_datadir}/glib-2.0
%dir %{_datadir}/glib-2.0/schemas
%{_bindir}/gdbus
%{_bindir}/gio
%{_bindir}/gio-querymodules
%{_bindir}/glib-compile-schemas
%{_bindir}/gsettings
%{_bindir}/gresource
%{_datadir}/locale/*/LC_MESSAGES/glib20.mo
%{_datadir}/bash-completion/completions/gsettings
%{_datadir}/bash-completion/completions/gapplication
%{_datadir}/bash-completion/completions/gresource
%{_datadir}/bash-completion/completions/gdbus
%{_datadir}/bash-completion/completions/gio

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/glib-2.0/
%{_includedir}/gio-unix-2.0/
%{_libdir}/glib-2.0/
%{_libdir}/libglib-2.0.dylib
%{_libdir}/libgobject-2.0.dylib
%{_libdir}/libgio-2.0.dylib
%{_libdir}/libgmodule-2.0.dylib
%{_libdir}/libgthread-2.0.dylib
%{_libdir}/libgirepository-2.0.dylib
%{_libdir}/libglib-2.0.a
%{_libdir}/libgobject-2.0.a
%{_libdir}/libgio-2.0.a
%{_libdir}/libgmodule-2.0.a
%{_libdir}/libgthread-2.0.a
%{_libdir}/libgirepository-2.0.a
%{_libdir}/pkgconfig/glib-2.0.pc
%{_libdir}/pkgconfig/gobject-2.0.pc
%{_libdir}/pkgconfig/gio-2.0.pc
%{_libdir}/pkgconfig/gio-unix-2.0.pc
%{_libdir}/pkgconfig/gmodule-2.0.pc
%{_libdir}/pkgconfig/gmodule-no-export-2.0.pc
%{_libdir}/pkgconfig/gmodule-export-2.0.pc
%{_libdir}/pkgconfig/gthread-2.0.pc
%{_libdir}/pkgconfig/girepository-2.0.pc
%{_datadir}/glib-2.0/schemas/gschema.dtd
%{_datadir}/glib-2.0/dtds/
%{_datadir}/glib-2.0/valgrind/
%{_datadir}/aclocal/glib-2.0.m4
%{_datadir}/aclocal/glib-gettext.m4
%{_datadir}/aclocal/gsettings.m4
%{_datadir}/gettext/its/gschema.its
%{_datadir}/gettext/its/gschema.loc

%files tools
%defattr(-,root,wheel,-)
%{_bindir}/gdbus-codegen
%{_bindir}/glib-compile-resources
%{_bindir}/glib-genmarshal
%{_bindir}/glib-gettextize
%{_bindir}/glib-mkenums
%{_bindir}/gobject-query
%{_bindir}/gtester
%{_bindir}/gtester-report
%{_bindir}/gi-compile-repository
%{_bindir}/gi-decompile-typelib
%{_bindir}/gi-inspect-typelib
%{_datadir}/glib-2.0/codegen/
%{_datadir}/glib-2.0/gettext/

%files debug
%defattr(-,root,wheel,-)
%{debug_path}/
%{_datadir}/glib-2.0/gdb/
%{_datadir}/gdb/auto-load/usr/local/lib/libglib-2.0.so.*-gdb.py
%{_datadir}/gdb/auto-load/usr/local/lib/libgobject-2.0.so.*-gdb.py
