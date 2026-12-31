# Daruma - a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #372, Zybbre prerequisite #82
# Source-only draft: Meson provider and binary acceptance pending.
Name:           drm-libsigc++2
Version:        2.12.1
Release:        1
Summary:        Type-safe signal and slot library for standard C++ (2.0 API)
License:        LGPL-2.1-or-later
URL:            https://libsigcplusplus.github.io/libsigcplusplus/
Source0:        https://download.gnome.org/sources/libsigc++/2.12/libsigc++-%{version}.tar.xz
Source99:       daruma-dsym.sh
Requires:       daruma-skeleton
Requires:       drm-gcc >= 16.2.0
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-python
BuildRequires:  drm-meson >= 0.55.0
BuildRequires:  drm-ninja
BuildRequires:  drm-pkgconf
BuildRequires:  %{__tar}
BuildRequires:  %{__xz}
Provides:       libsigc++2 = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native libsigc++ 2.0 signal and slot library for C++ on Apple Silicon Daruma.
It is independent of GTK and gtkmm and can coexist with the incompatible
libsigc++ 3.0 API; the 2.0 API is required by classic libzypp.

%package devel
Summary:        Development files for the sigc++-2.0 library
Requires:       %{name} = %{version}-%{release}
Requires:       drm-gcc >= 16.2.0
Provides:       libsigc++2-devel = %{version}-%{release}
Provides:       pkgconfig(sigc++-2.0) = %{version}
%description devel
Headers, generated configuration header, linker alias, static archive,
and pkg-config metadata for the parallel-installable sigc++-2.0 API.

%package doc
Summary:        Upstream libsigc++ 2.0 reference and tutorial documentation
BuildArch:      noarch
%description doc
Reference and tutorial HTML included in the original upstream release archive.

%package debug
Summary:        Mach-O symbols and matching C++ sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Native dSYM bundle and source files from the same package build.

%prep
# Official GNOME release archive and SHA-256 independently compared with
# GitHub annotated (unsigned) tag 2.12.1, commit 6bef4e0005f00f0844d917866aec7e3b2d829fdf.
printf '%%s  %%s\n' a9dbee323351d109b7aee074a9cb89ca3e7bcf8ad8edef1851f4cf359bd50843 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libsigc++-%{version}

%build
export PATH="/opt/daruma.opt/python/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export CXXFLAGS="-arch arm64 -gdwarf-4 -I%{_includedir} -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source"
export LDFLAGS="-arch arm64 -L%{_libdir} -Wl,-headerpad_max_install_names"
# This tarball was made with Meson and contains generated sources and docs.
# Retain original C++11/default deprecated API and tests; no fallback downloads.
meson setup daruma-build --prefix="%{_prefix}" --libdir=lib --buildtype=debugoptimized \
  --default-library=both --wrap-mode=nodownload -Dmaintainer-mode=false \
  -Dbuild-deprecated-api=true -Dbuild-examples=true -Dbuild-tests=true \
  -Dbuild-documentation=false -Dbenchmark=false
meson compile -C daruma-build -j 1

%install
export PATH="/opt/daruma.opt/python/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
DESTDIR="%{buildroot}" meson install -C daruma-build --no-rebuild
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README.md NEWS ChangeLog "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
# Distribute the release's documentation; rebuilding it needs separate native
# Doxygen/DocBook tooling, not required for library acceptance.
# Retain the upstream documentation paths advertised by sigc++-2.0.pc.
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/libsigc++-2.0/tutorial" "%{buildroot}%{_datadir}/devhelp/books/libsigc++-2.0"
/bin/cp -R untracked/docs/reference "%{buildroot}%{_defaultdocdir}/libsigc++-2.0/"
/bin/cp -R untracked/docs/manual/html "%{buildroot}%{_defaultdocdir}/libsigc++-2.0/tutorial/"
/usr/bin/install -m 0644 docs/index.html "%{buildroot}%{_defaultdocdir}/libsigc++-2.0/"
/bin/cp -R docs/images "%{buildroot}%{_defaultdocdir}/libsigc++-2.0/"
# The distributed Devhelp book uses base="html" relative to its own location.
# Give it the absolute installed HTML base, matching upstream install behavior.
/usr/bin/sed 's|base="html"|base="%{_defaultdocdir}/libsigc++-2.0/reference/html"|' untracked/docs/reference/libsigc++-2.0.devhelp2 > "%{buildroot}%{_datadir}/devhelp/books/libsigc++-2.0/libsigc++-2.0.devhelp2"
find "%{buildroot}%{_libdir}" -type f -name 'libsigc-2.0*.dylib' | while IFS= read -r lib; do
  /usr/bin/install_name_tool -id "%{_libdir}/$(basename "$lib")" "$lib"
  /usr/bin/codesign --force --sign - "$lib"
done
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"
find sigc++ untracked/sigc++ daruma-build -type f \( -name '*.cc' -o -name '*.cpp' -o -name '*.hpp' -o -name '*.cxx' \) -print > daruma-cxx-sources.list
/usr/local/bin/bsdtar -cf daruma-cxx-sources.tar -T daruma-cxx-sources.list
/usr/local/bin/bsdtar -xf daruma-cxx-sources.tar -C "%{buildroot}%{debug_path}/source"
find "%{buildroot}%{_libdir}" -type f -name 'libsigc-2.0*.dylib' | LC_ALL=C sort | sed 's|^%{buildroot}||' > daruma-runtime.list
find "%{buildroot}%{_libdir}" -type l -name 'libsigc-2.0*.dylib' | LC_ALL=C sort | sed 's|^%{buildroot}||' > daruma-devel.list
test -s daruma-runtime.list

%check
export PATH="/opt/daruma.opt/python/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
# All 32 upstream registered correctness tests, original files unchanged.
meson test -C daruma-build --no-rebuild --print-errorlogs --num-processes 1
for ex in hello_world member_method; do daruma-build/examples/"$ex"; done
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig"
export PKG_CONFIG_SYSROOT_DIR="%{buildroot}"
test "$(pkgconf --modversion sigc++-2.0)" = '%{version}'
cat > daruma-sigc-consumer.cc <<'CPP'
#include <sigc++/sigc++.h>
#include <cassert>
int main() {
  sigc::signal<void,int> signal;
  int result=0;
  sigc::connection connection=signal.connect([&](int x) {result=x;});
  signal.emit(7); assert(result==7);
  connection.disconnect(); signal.emit(9); assert(result==7);
}
CPP
$CXX -std=c++17 $(pkgconf --cflags sigc++-2.0) daruma-sigc-consumer.cc $(pkgconf --libs sigc++-2.0) -o daruma-sigc-consumer
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-sigc-consumer
$CXX -std=c++17 $(pkgconf --cflags sigc++-2.0) daruma-sigc-consumer.cc "%{buildroot}%{_libdir}/libsigc-2.0.a" -o daruma-sigc-static-consumer
./daruma-sigc-static-consumer
for lib in "%{buildroot}%{_libdir}"/libsigc-2.0*.dylib "%{buildroot}%{_libdir}/libsigc-2.0.a"; do
  test "$(/usr/bin/lipo -archs "$lib")" = arm64
  case "$lib" in *.dylib) /usr/bin/otool -L "$lib"; /usr/bin/otool -L "$lib" | grep 'libstdc++'; if /usr/bin/otool -L "$lib" | grep -Eq '/opt/homebrew/|/rpm/build/|libc\+\+'; then exit 1; fi ;; esac
done

%files -f daruma-runtime.list
%defattr(-,root,wheel,-)
%{_defaultdocdir}/packages/%{name}/README.md
%{_defaultdocdir}/packages/%{name}/NEWS
%{_defaultdocdir}/packages/%{name}/ChangeLog
%license %{_defaultlicensedir}/%{name}/COPYING

%files devel -f daruma-devel.list
%defattr(-,root,wheel,-)
%{_includedir}/sigc++-2.0/
%{_libdir}/sigc++-2.0/
%{_libdir}/libsigc-2.0.a
%{_libdir}/pkgconfig/sigc++-2.0.pc

%files doc
%defattr(-,root,wheel,-)
%{_defaultdocdir}/libsigc++-2.0/
%{_datadir}/devhelp/books/libsigc++-2.0/

%files debug
%defattr(-,root,wheel,-)
%{debug_path}/
