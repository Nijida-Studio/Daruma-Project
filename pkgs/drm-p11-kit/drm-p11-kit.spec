# SPEC file for drm-p11-kit
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #336
Name:           drm-p11-kit
Version:        0.26.6
Release:        1
Summary:        PKCS#11 module coordination library and tools
License:        BSD-3-Clause
URL:            https://p11-glue.github.io/p11-glue/p11-kit.html
Source0:        https://github.com/p11-glue/p11-kit/releases/download/%{version}/p11-kit-%{version}.tar.xz
Source1:        https://github.com/p11-glue/p11-kit/releases/download/%{version}/p11-kit-%{version}.tar.xz.sig
Source2:        https://keys.openpgp.org/vks/v1/by-fingerprint/5D46CB0F763405A7053556F47A75A648B3F9220C#/p11-kit-%{version}-release-key.asc
Source99:       daruma-dsym.sh
Patch0:         p11-kit-0.26.6-darwin-atfork.patch
# Verified upstream signature: 5D46CB0F763405A7053556F47A75A648B3F9220C.
Requires:       daruma-skeleton
Requires:       drm-ca-certificates
Requires:       drm-libffi
Requires:       drm-libtasn1
Requires:       drm-gettext
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libffi-devel
BuildRequires:  drm-libtasn1-devel
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-ca-certificates
BuildRequires:  drm-pkgconf
BuildRequires:  drm-libtool
BuildRequires:  %{__make}
Provides:       p11-kit = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native library for coordinating PKCS#11 modules and exposing the configured
Daruma certificate trust store to applications using PKCS#11.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
%description devel
Public headers, shared-library link and pkg-config data for building clients.

%package tools
Summary:        Command-line utilities for %{name}
Requires:       %{name} = %{version}-%{release}
%description tools
Upstream command-line utilities and shell completions.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       %{name}-tools = %{version}-%{release}
AutoReqProv:    no
%description debug
Matching dSYM bundles and source files from the same build.

%prep
printf '%%s  %%s\n' 5fda95dc89964af32dbd8e01b139c166717cf96c4fee3d601bcd60bdb23d23c6 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' aeb9aec4cd9de89e12e3372cb567c7a95ee2bb3ec8a343ee892a1ee5c658ebed '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 5673b55f6bb43876bf0c03081f6c5e2aedac62e7f3fc905a3b3d937dee8be261 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' b5f784b85625dda671b35a0dd364d16b5ec6dca3d7687bf6d07077fee7019d01 '%{PATCH0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n p11-kit-%{version}
%patch -P0 -p1

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir}"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig"
# The release contains generated Autoconf files and an upstream HTML manual.
# gtk-doc regeneration is not currently part of the build environment.
# Upstream configure requires the shared library; static use is unsupported.
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" \
    --sysconfdir="%{_sysconfdir}" --libexecdir="%{_libexecdir}" --datadir="%{_datadir}" \
    --enable-shared --disable-static --enable-trust-module --with-trust-paths="%{_sysconfdir}/ssl/cert.pem" \
    --without-systemd --without-bash-completion --disable-doc
%{__make} -j2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
# Upstream configure clears LINGUAS. Install every shipped catalog.
%{__make} install DESTDIR="%{buildroot}" \
    'DESIRED_LINGUAS=$(ALL_LINGUAS)' \
    TARGET_DIR="%{_defaultdocdir}/packages/%{name}/html"
for lang in $(sed '/^#/d' po/LINGUAS); do
    test -s "%{buildroot}%{_datadir}/locale/$lang/LC_MESSAGES/p11-kit.mo"
done
find "%{buildroot}%{_libdir}" -type f -name '*.la' -delete
mkdir -p "%{buildroot}%{_defaultdocdir}/packages/%{name}/html" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS AUTHORS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
test -s "%{buildroot}%{_defaultdocdir}/packages/%{name}/html/index.html"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
mkdir -p "%{buildroot}%{_datadir}/bash-completion/completions" "%{buildroot}%{_datadir}/zsh/site-functions"
/usr/bin/install -m 0644 bash-completion/p11-kit bash-completion/trust "%{buildroot}%{_datadir}/bash-completion/completions/"
/usr/bin/install -m 0644 zsh-completion/p11-kit.zsh "%{buildroot}%{_datadir}/zsh/site-functions/_p11-kit"
/usr/bin/install -m 0644 zsh-completion/trust.zsh "%{buildroot}%{_datadir}/zsh/site-functions/_trust"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
%{__make} -j2 check
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libp11-kit.dylib")" = arm64
/usr/bin/otool -L "%{buildroot}%{_libdir}/libp11-kit.dylib"
if /usr/bin/otool -L "%{buildroot}%{_libdir}/libp11-kit.dylib" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi

%files
%defattr(-,root,wheel,-)
%{_libdir}/libp11-kit.[0-9]*.dylib
%{_libdir}/p11-kit-proxy.dylib
%{_libdir}/pkcs11/
%{_libexecdir}/p11-kit/
%{_sysconfdir}/pkcs11/
%{_datadir}/p11-kit/
%{_datadir}/locale/*/LC_MESSAGES/p11-kit.mo
%doc %{_defaultdocdir}/packages/%{name}/
%license %{_defaultlicensedir}/%{name}/

%files devel
%defattr(-,root,wheel,-)
%{_libdir}/libp11-kit.dylib
%{_includedir}/p11-kit-1/
%{_libdir}/pkgconfig/p11-kit-1.pc

%files tools
%defattr(-,root,wheel,-)
%{_bindir}/p11-kit
%{_bindir}/trust
%{_datadir}/bash-completion/completions/p11-kit
%{_datadir}/bash-completion/completions/trust
%{_datadir}/zsh/site-functions/_p11-kit
%{_datadir}/zsh/site-functions/_trust

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
