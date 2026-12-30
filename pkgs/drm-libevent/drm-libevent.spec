# SPEC file for drm-libevent
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #344
# https://github.com/Nijida-Studio/Daruma-Project/issues/344

Name:           drm-libevent
Version:        2.1.13
Release:        2
Summary:        Native event notification library
License:        BSD-3-Clause
URL:            https://libevent.org/
Source0:        https://github.com/libevent/libevent/releases/download/release-%{version}-stable/libevent-%{version}-stable.tar.gz
Source1:        https://github.com/libevent/libevent/releases/download/release-%{version}-stable/libevent-%{version}-stable.tar.gz.asc
Source2:        https://keys.openpgp.org/vks/v1/by-fingerprint/2133BC600AB133E1D826D173FE43009C4607B1FB#/libevent-%{version}-signing-key.asc
Source99:       daruma-dsym.sh
# Release signature verified: primary 2133BC600AB133E1D826D173FE43009C4607B1FB.
Requires:       daruma-skeleton
Requires:       drm-openssl
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libtool
BuildRequires:  drm-openssl-devel
BuildRequires:  drm-python
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       libevent = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native portable event notification and buffered I/O libraries, including
Darwin event backends, OpenSSL and POSIX thread support.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-openssl-devel
%description devel
Headers, shared library links, static archives and pkg-config metadata.

%package tools
Summary:        RPC generator for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-python
%description tools
The upstream Python RPC source generator. Install with a native Python 3 provider.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' f7e9383b8c0baa81b687e5b5eecc01beefaf1b19b64151d95ed61647fe7a315c '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' d875a6a702adbd0bb28e99e0add5cd9558514d4167068374a3d1676fa9fb31e0 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 2b6512f0a734d252de59841a868d4d9a9fe22cca6824fae0f4c49fd5b8d66903 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libevent-%{version}-stable

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export CPPFLAGS="-I%{_includedir}"
export CFLAGS="-std=gnu17 -O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LDFLAGS="-arch arm64 -L%{_libdir}"
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" --mandir="%{_mandir}" --enable-shared --enable-static --enable-openssl --enable-thread-support
%{__make} -j2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}"/libevent*.la
# The installed optional tool directly selects the Daruma Python interpreter.
/usr/bin/sed -i '' '1s|^#!/usr/bin/env python$|#!/opt/daruma.opt/python/bin/python3|' "%{buildroot}%{_bindir}/event_rpcgen.py"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README.md ChangeLog "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
%{__make} -j1 check
# Ordinary RPC source generation and native C compilation with staged headers.
test -x /opt/daruma.opt/python/bin/python3
rpcgen="%{buildroot}%{_bindir}/event_rpcgen.py"
test "$(head -n 1 "$rpcgen")" = '#!/opt/daruma.opt/python/bin/python3'
mkdir -p daruma-rpcgen-check
(
  cd daruma-rpcgen-check
  cat > greeting.rpc <<'EOF'
struct greeting {
    string text = 1;
}
EOF
  "$rpcgen" greeting.rpc greeting.gen.h greeting.gen.c
  test -s greeting.gen.h && test -s greeting.gen.c
  "$CC" -I"%{buildroot}%{_includedir}" -c greeting.gen.c -o greeting.gen.o
  test "$(/usr/bin/lipo -archs greeting.gen.o)" = arm64
)
for name in libevent libevent_core libevent_extra libevent_pthreads libevent_openssl; do
  test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/$name.dylib")" = arm64
  test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/$name.a")" = arm64
  /usr/bin/otool -L "%{buildroot}%{_libdir}/$name.dylib"
  if /usr/bin/otool -L "%{buildroot}%{_libdir}/$name.dylib" | sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
done

%files
%defattr(-,root,wheel,-)
%{_libdir}/libevent*-2.1.*.dylib
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%doc %{_defaultdocdir}/packages/%{name}/ChangeLog
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/event.h
%{_includedir}/evdns.h
%{_includedir}/evhttp.h
%{_includedir}/evrpc.h
%{_includedir}/evutil.h
%{_includedir}/event2/
%{_libdir}/libevent.dylib
%{_libdir}/libevent_*.dylib
%exclude %{_libdir}/libevent_*-2.1.*.dylib
%{_libdir}/libevent*.a
%{_libdir}/pkgconfig/libevent*.pc

%files tools
%defattr(-,root,wheel,-)
%{_bindir}/event_rpcgen.py

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
