# SPEC file for drm-bash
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
# ODTS Task: #129
#   https://github.com/Nijida-Studio/Daruma-Project/issues/129

Name:           drm-bash
Version:        5.3.20
Release:        1
Summary:        GNU Bourne Again Shell
License:        GPL-3.0-or-later
URL:            https://www.gnu.org/software/bash/
Source0:        https://ftp.gnu.org/gnu/bash/bash-5.3.tar.gz
# Source0 SHA256: 0d5cd86965f869a26cf64f4b71be7b96f90a3ba8b3d74e27e8e9d9d5550f31ba
Patch1:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-001
Patch2:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-002
Patch3:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-003
Patch4:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-004
Patch5:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-005
Patch6:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-006
Patch7:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-007
Patch8:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-008
Patch9:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-009
Patch10:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-010
Patch11:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-011
Patch12:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-012
Patch13:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-013
Patch14:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-014
Patch15:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-015
Patch16:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-016
Patch17:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-017
Patch18:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-018
Patch19:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-019
Patch20:         https://ftp.gnu.org/gnu/bash/bash-5.3-patches/bash53-020
Source99:       daruma-dsym-gnu.sh

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-readline
Requires:       drm-ncurses
Requires:       drm-gettext
Requires:       drm-libiconv
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
BuildRequires:  drm-readline-devel
BuildRequires:  drm-ncurses-devel
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-patch
BuildRequires:  drm-gawk
BuildRequires:  drm-grep
BuildRequires:  drm-diffutils
BuildRequires:  drm-sed
BuildRequires:  drm-pkgconf
Provides:       bash = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
GNU Bourne Again Shell for Apple Silicon macOS.

%package devel
Summary:        Development interfaces for %{name}
Requires:       %{name} = %{version}-%{release}

%description devel
Headers and development files for software that uses %{name}.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and sources from this build of %{name}.

%prep
echo '0d5cd86965f869a26cf64f4b71be7b96f90a3ba8b3d74e27e8e9d9d5550f31ba  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n bash-5.3
echo '1f608434364af86b9b45c8b0ea3fb3b165fb830d27697e6cdfc7ac17dee3287f  %{PATCH1}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH1}
echo 'e385548a00130765ec7938a56fbdca52447ab41fabc95a25f19ade527e282001  %{PATCH2}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH2}
echo 'f245d9c7dc3f5a20d84b53d249334747940936f09dc97e1dcb89fc3ab37d60ed  %{PATCH3}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH3}
echo '9591d245045529f32f0812f94180b9d9ce9023f5a765c039b852e5dfc99747d0  %{PATCH4}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH4}
echo 'cca1ef52dbbf433bc98e33269b64b2c814028efe2538be1e2c9a377da90bc99d  %{PATCH5}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH5}
echo '29119addefed8eff91ae37fd51822c31780ee30d4a28376e96002706c995ff10  %{PATCH6}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH6}
echo 'c0976bbfffa1453c7cfdd62058f206a318568ff2d690f5d4fa048793fa3eb299  %{PATCH7}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH7}
echo '097cd723cbfb8907674ac32214063a3fd85282657ec5b4e544d2c0f719653fb4  %{PATCH8}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH8}
echo 'eee30fe78a4b0cb2fe20e010e00308899cfc613e0774ebb3c8557a1552f24f8c  %{PATCH9}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH9}
echo 'cf76f1cce2ea300c18bff9f002d21f280cc931acd17c28518110b93fe6e72569  %{PATCH10}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH10}
echo '0298df8f5ea2a31d3be43ed7d269c5b3c7c342dd5b570bea7f64d66dcbbe7531  %{PATCH11}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH11}
echo 'd71379b39bebaedaf123414414e77fb458a0a43b9ad3116594c6df7ca6754573  %{PATCH12}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH12}
echo '042f9cda967e24bf4211944697441e93d06ff42b4b998629a98a1b249279f200  %{PATCH13}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH13}
echo 'bd4360b401d38507e358783dcad8536a99c6789f0d3a5bd0cfb8c4a34144696c  %{PATCH14}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH14}
echo '55b79ceee2fc27f6767eed697e939a7eb2fe2a28c01556bd75f18d581014f46e  %{PATCH15}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH15}
echo '9ea29b266b7d24cb34d0ff3f1c4631e4d527bfe2d1ef15d17cdb924bf31ef767  %{PATCH16}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH16}
echo '443b927b45c1558ca72052410f8b8f6e5152b617ed707061a2781d4375b0d1c3  %{PATCH17}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH17}
echo 'ae715d76c50341d7d7095e9a8d2eeed1ca9546152c2ac7289206f90cf30ac697  %{PATCH18}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH18}
echo 'a25c581e4d0057dea3833918438a930e2e86ee4c6dc17fe15267b7f04cbc4e3d  %{PATCH19}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH19}
echo 'df217ed3a9122aa2286d9b67bbe348661b6a9db262b580c29150dae55d532896  %{PATCH20}' | /usr/bin/shasum -a 256 -c -
%{__patch} --batch --fuzz=0 -p0 < %{PATCH20}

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
export bash_cv_termcap_lib=libncursesw
export MSGFMT="%{_bindir}/msgfmt"
./configure --prefix=%{_prefix} --libdir=%{_libdir} --mandir=%{_mandir} --infodir=%{_datadir}/info --with-installed-readline --without-bash-malloc --enable-nls --enable-multibyte --enable-job-control --enable-progcomp --enable-process-substitution --enable-coprocesses --enable-debugger --enable-net-redirections --enable-extended-glob --enable-cond-regexp --enable-array-variables --enable-history --enable-readline --enable-translatable-strings
# Darwin uses two-level namespaces. Bind tilde expansion to Bash's
# sh_get_env_value so reassigned HOME works with shared Readline.
%{__make} -j6 'TILDE_LIB=-Wl,-force_load,./lib/tilde/libtilde.a'

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_datadir}/info/dir"
install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"

# Do not export build-tree paths and debug mappings to extension authors.
%{_bindir}/sed -i -e 's|^BUILD_DIR = .*|BUILD_DIR = .|' -e 's| -Wa,-fdebug-prefix-map=[^ ]*||g' -e 's| -fdebug-prefix-map=[^ ]*||g' "%{buildroot}%{_libdir}/bash/Makefile.inc" "%{buildroot}%{_bindir}/bashbug"
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"

unset B W T P
export HOME="$PWD/test-home" TMPDIR="$PWD/test-tmp"
mkdir -p "$TMPDIR"
mkdir -p "$HOME"
%{__make} tests
tool="%{buildroot}%{_bindir}/bash"
"$tool" --norc --noprofile -c 'HOME=/daruma-tilde; [[ ~ == "$HOME" ]] && [[ $BASH_VERSION == 5.3.20* ]] && [[ $(< <(echo ok)) == ok ]]'
/usr/bin/otool -L "$tool" | grep -F "%{_libdir}/libreadline."
/usr/bin/otool -L "$tool" | grep -F "%{_libdir}/libncursesw."
/usr/bin/otool -L "$tool" | grep -F "%{_libdir}/libintl."

%files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/
%{_bindir}/bash
%{_bindir}/bashbug
%{_mandir}/man1/*
%{_datadir}/info/*
%{_datadir}/doc/bash/
%{_datadir}/locale/
%{_libdir}/bash/
%exclude %{_libdir}/bash/Makefile.*
%exclude %{_libdir}/bash/loadables.h

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/bash/
%{_libdir}/pkgconfig/bash.pc
%{_libdir}/bash/Makefile.*
%{_libdir}/bash/loadables.h

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
