# SPEC file for drm-coreutils
# Daruma — a Nijida Studio project
#
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
#
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
#
# -----------------------------------------------------------------------------
# ODTS Project Information:
# ODTS Task: #149
#   https://github.com/Nijida-Studio/Daruma-Project/issues/149

Name:           drm-coreutils
Version:        9.13
Release:        1
Summary:        GNU core file, text and shell utilities
License:        GPL-3.0-or-later AND GFDL-1.3-or-later
URL:            https://www.gnu.org/software/coreutils/
Source0:        https://ftp.gnu.org/gnu/coreutils/coreutils-%{version}.tar.xz
# Source0 SHA256: 10eecd69e248a3c78c8103acbedb28eaa40e8d411f0f2bc779ba1c016daa78f9
Source99:       daruma-dsym-gnu.sh

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-gettext
Requires:       drm-libiconv
Requires:       drm-openssl
Requires:       drm-gmp
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__xz}
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-pkgconf
BuildRequires:  drm-sed
BuildRequires:  drm-grep
BuildRequires:  drm-gawk
BuildRequires:  drm-diffutils
BuildRequires:  drm-bash
BuildRequires:  drm-openssl-devel
BuildRequires:  drm-gmp-devel
Provides:       coreutils = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
GNU core file, text and shell utilities for Apple Silicon macOS.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and sources from this build of %{name}.

%prep
echo '10eecd69e248a3c78c8103acbedb28eaa40e8d411f0f2bc779ba1c016daa78f9  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n coreutils-%{version}

%build
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CXXFLAGS="$CFLAGS"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir}"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export CONFIG_SHELL="%{_bindir}/bash"
export MSGFMT="%{_bindir}/msgfmt"
# Keep separate executables. The optional coreutils dispatcher requires single-binary mode.
./configure --prefix=%{_prefix} --libdir=%{_libdir} --mandir=%{_mandir} --infodir=%{_datadir}/info --enable-nls --with-libintl-prefix=%{_prefix} --with-libiconv-prefix=%{_prefix} --with-openssl=yes --enable-install-program=arch,hostname,kill,uptime
%{__make} -j8

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_datadir}/info/dir"
install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"

/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset B W T P
export HOME="$PWD/test-home" TMPDIR="$PWD/test-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{__make} -j8 check
bin="%{buildroot}%{_bindir}"
for p in ls cp mv rm ln mkdir install chmod env cat head tail sort uniq cut tr basename dirname readlink mktemp sha256sum stty; do
    test -x "$bin/$p"
done
"$bin/mkdir" -p sample
echo Daruma > sample/in
"$bin/install" -m 0640 sample/in sample/out
test "$("$bin/stat" -c '%%a' sample/out)" = 640
"$bin/sha256sum" sample/out > checksum
"$bin/sha256sum" -c checksum
"$bin/factor" 49 | grep -Fx '49: 7 7'
/usr/bin/otool -L "$bin/cksum" | grep -F "%{_libdir}/libcrypto."
/usr/bin/otool -L "$bin/factor" | grep -F "%{_libdir}/libgmp."

%files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/
%{_bindir}/*
%{_mandir}/man1/*
%{_datadir}/info/*
%{_datadir}/locale/
%{_prefix}/libexec/coreutils/

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
