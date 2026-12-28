# SPEC file for drm-unbound
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #337
# https://github.com/Nijida-Studio/Daruma-Project/issues/337

Name:           drm-unbound
Version:        1.26.3
Release:        1
Summary:        Native DNS resolver library
License:        BSD-3-Clause
URL:            https://nlnetlabs.nl/projects/unbound/about/
Source0:        https://nlnetlabs.nl/downloads/unbound/unbound-%{version}.tar.gz
Source1:        https://nlnetlabs.nl/downloads/unbound/unbound-%{version}.tar.gz.asc
Source2:        unbound-%{version}-release-key.asc
Source99:       daruma-dsym.sh
# Upstream release signature verified with primary 231018690C4D903EF419146AA144323DEAACDF45.
Requires:       daruma-skeleton
Requires:       drm-openssl
Requires:       drm-libevent
Requires:       drm-expat
Requires:       drm-nghttp2
Requires:       drm-ngtcp2
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libtool
BuildRequires:  drm-openssl-devel
BuildRequires:  drm-libevent-devel
BuildRequires:  drm-expat-devel
BuildRequires:  drm-nghttp2-devel
BuildRequires:  drm-ngtcp2-devel
BuildRequires:  drm-flex
BuildRequires:  drm-bison
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
Provides:       unbound = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native Unbound DNS resolver library for Apple Silicon Daruma, including
DNSSEC validation and native Libevent, OpenSSL and HTTP/QUIC dependencies.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       drm-libevent-devel
Requires:       drm-openssl-devel
%description devel
Headers, library links, static archive, pkg-config metadata and developer manual.

%package tools
Summary:        Native Unbound resolver and command-line tools
Requires:       %{name} = %{version}-%{release}
%description tools
The Unbound resolver daemon and its administration and query utilities, with
manual pages and an upstream example configuration. No service is activated
and the host resolver and trust settings are not changed by package installation.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' 9a5d920d9bfbfda561a9e14fad286f3d76906d037c5a152c75c895539da5df04 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 9c6746066316bd5a8d6e886a749a33ee332c808edf6d6fa7e36d8596caff4b61 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 9779ccb2c448bb8cc099c3ab7d0fc40e5cd72fcc9627a85853dd646cd360139b '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n unbound-%{version}

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
# The Darwin SDK exposes the RFC 3542 IPv6 symbols only with its feature macro.
export CPPFLAGS="-I%{_includedir} -D__APPLE_USE_RFC_3542"
export CFLAGS="-std=gnu17 -O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LDFLAGS="-arch arm64 -L%{_libdir}"
# Optional Python, dnstap, DNSCrypt and Redis cache integrations are recorded in #337.
./configure --prefix="%{_prefix}" --sbindir="%{_sbindir}" --libdir="%{_libdir}" --includedir="%{_includedir}" --mandir="%{_mandir}" --sysconfdir="%{_sysconfdir}" --with-ssl="%{_prefix}" --with-libexpat="%{_prefix}" --with-libevent="%{_prefix}" --with-libnghttp2="%{_prefix}" --with-libngtcp2="%{_prefix}" --enable-shared --enable-static --with-pthreads --without-pythonmodule --without-pyunbound --disable-dnstap --disable-dnscrypt --disable-cachedb
%{__make} -j4

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libunbound.la"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README doc/Changelog "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/"
# Retain the upstream daemon config as an example; do not activate any service.
/usr/bin/install -m 0644 doc/example.conf "%{buildroot}%{_defaultdocdir}/packages/%{name}/unbound.conf.example"
rm -f "%{buildroot}%{_sysconfdir}/unbound/unbound.conf"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"
# The shared Daruma helper covers bin/lib; include native administrative binaries too.
for executable in "%{buildroot}%{_sbindir}"/unbound*; do
  case "$(/usr/bin/file -b "$executable")" in
    Mach-O*)
      bundle="%{buildroot}%{debug_path}/symbols/$(basename "$executable").dSYM"
      /usr/bin/dsymutil "$executable" -o "$bundle"
      test "$(/usr/bin/dwarfdump --uuid "$executable" | awk '{print $2}')" = "$(/usr/bin/dwarfdump --uuid "$bundle" | awk '{print $2}')"
      ;;
  esac
done

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
%{__make} -j1 check
for artifact in "%{buildroot}%{_libdir}/libunbound.dylib" "%{buildroot}%{_libdir}/libunbound.a"; do
  test "$(/usr/bin/lipo -archs "$artifact")" = arm64
done
for f in "%{buildroot}%{_libdir}/libunbound.dylib" "%{buildroot}%{_sbindir}"/unbound*; do
  case "$(/usr/bin/file -Lb "$f")" in
    Mach-O*)
      test "$(/usr/bin/lipo -archs "$f")" = arm64
      /usr/bin/otool -L "$f"
      if /usr/bin/otool -L "$f" | sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
      ;;
  esac
done

%files
%defattr(-,root,wheel,-)
%{_libdir}/libunbound.*.dylib
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/Changelog
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/unbound*.h
%{_libdir}/libunbound.dylib
%{_libdir}/libunbound.a
%{_libdir}/pkgconfig/libunbound.pc
%{_mandir}/man3/*.3*

%files tools
%defattr(-,root,wheel,-)
%{_sbindir}/unbound*
%{_mandir}/man1/unbound-host.1*
%{_mandir}/man5/unbound.conf.5*
%{_mandir}/man8/unbound*.8*
%doc %{_defaultdocdir}/packages/%{name}/unbound.conf.example

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
