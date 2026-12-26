# SPEC file for drm-libev
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #283
# https://github.com/Nijida-Studio/Daruma-Project/issues/283

Name:           drm-libev
Version:        4.33
Release:        1
Summary:        Native high-performance event loop
License:        BSD-2-Clause OR GPL-2.0-or-later
URL:            https://software.schmorp.de/pkg/libev.html
Source0:        https://dist.schmorp.de/libev/Attic/libev-%{version}.tar.gz
Source1:        https://dist.schmorp.de/libev/libev-%{version}.tar.gz.sig
Source2:        https://dist.schmorp.de/signing-key.pub#/libev-%{version}-signing-key.pub
Source99:       daruma-dsym.sh
# Source0 is verified against the upstream Signify Ed25519 public key
# (key ID 940438b32e6fc629) and corroborated Buildroot/Yocto SHA-256.

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libtool
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       libev = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native event loop library with Darwin kqueue, poll and select backends.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}

%description devel
Headers, static archive, shared-library link and manual.
The legacy libevent emulation header is namespaced under include/libev
to avoid collisions with the separate libevent package.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' 507eb7b8d1015fbec5b935f34ebed15bf346bed04a11ab82b8eee848c4205aea '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 0cb6cb0940ea64d9d4a09a3f8c493f3edbc4e52ad570650b9bd67422342fe871 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 48ef5720d77a870f25737b8f66fe2c1f88a01810013df70cb8155add904288e4 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libev-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-std=gnu17 -O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LDFLAGS="-arch arm64"
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" --mandir="%{_mandir}" --enable-shared --enable-static
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libev.la"
mkdir -p "%{buildroot}%{_includedir}/libev"
mv "%{buildroot}%{_includedir}/event.h" "%{buildroot}%{_includedir}/libev/event.h"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README Changes "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
# This upstream release has no standalone TESTS inventory.
%{__make} -j1 check
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libev.dylib")" = arm64
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libev.a")" = arm64
/usr/bin/otool -L "%{buildroot}%{_libdir}/libev.dylib"
if /usr/bin/otool -L "%{buildroot}%{_libdir}/libev.dylib" | sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
cat > daruma-ev-check.c <<'C'
#include <assert.h>
#include <unistd.h>
#include <ev.h>
static int got_io, got_timer;
static void io_cb(EV_P_ ev_io *w, int flags) {
  char c;
  assert(flags & EV_READ);
  assert(read(w->fd, &c, 1) == 1 && c == 'x');
  ev_io_stop(EV_A_ w);
  ++got_io;
}
static void timer_cb(EV_P_ ev_timer *w, int flags) {
  assert(flags & EV_TIMER);
  ev_timer_stop(EV_A_ w);
  ++got_timer;
}
int main(void) {
  unsigned backends[] = {EVBACKEND_KQUEUE, EVBACKEND_POLL, EVBACKEND_SELECT};
  int i;
  assert(ev_version_major() == 4 && ev_version_minor() == 33);
  for(i=0;i<3;i++){
    struct ev_loop *loop=ev_loop_new(backends[i]); assert(loop);
    assert(ev_backend(loop)==backends[i]);
    int fd[2]; assert(pipe(fd)==0);
    ev_io io; ev_timer timer;
    got_io=got_timer=0;
    ev_io_init(&io,io_cb,fd[0],EV_READ); ev_io_start(loop,&io);
    ev_timer_init(&timer,timer_cb,0.01,0); ev_timer_start(loop,&timer);
    assert(write(fd[1],"x",1)==1);
    ev_run(loop,0);
    assert(got_io==1 && got_timer==1);
    close(fd[0]); close(fd[1]); ev_loop_destroy(loop);
  }
  return 0;
}
C
$CC -I"%{buildroot}%{_includedir}" daruma-ev-check.c -L"%{buildroot}%{_libdir}" -lev -o daruma-ev-check
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-ev-check
$CC -I"%{buildroot}%{_includedir}" daruma-ev-check.c "%{buildroot}%{_libdir}/libev.a" -o daruma-ev-check-static
./daruma-ev-check-static

%files
%defattr(-,root,wheel,-)
%{_libdir}/libev.*.dylib
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/Changes
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/ev.h
%{_includedir}/ev++.h
%{_includedir}/libev/event.h
%{_libdir}/libev.dylib
%{_libdir}/libev.a
%{_mandir}/man3/ev.3*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
