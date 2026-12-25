# SPEC file for drm-pinentry
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #258
# https://github.com/Nijida-Studio/Daruma-Project/issues/258

Name:           drm-pinentry
Version:        1.3.3
Release:        1
Summary:        Native terminal Pinentry dialogs for GnuPG
License:        GPL-2.0-or-later
URL:            https://gnupg.org/software/pinentry/
Source0:        https://gnupg.org/ftp/gcrypt/pinentry/pinentry-%{version}.tar.bz2
Source1:        https://gnupg.org/ftp/gcrypt/pinentry/pinentry-%{version}.tar.bz2.sig
Source2:        https://gnupg.org/signature_key.asc#/pinentry-%{version}-gnupg-release-keys.asc
Source99:       daruma-dsym.sh
# Source0 is verified against the published SHA-256 and detached upstream
# signature (fingerprint 6DAA6E64A76D2840571B4902528897B826403ADA) before staging.

Requires:       daruma-skeleton
Requires:       drm-libgpg-error >= 1.16
Requires:       drm-libassuan >= 2.1.0
Requires:       drm-ncurses
Requires:       drm-libiconv
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libgpg-error-devel >= 1.16
BuildRequires:  drm-libassuan-devel >= 2.1.0
BuildRequires:  drm-ncurses-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-texinfo
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__bzip2}
BuildRequires:  %{__tar}
Provides:       pinentry = %{version}-%{release}
Provides:       pinentry-curses = %{version}-%{release}
Provides:       pinentry-tty = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native text-mode Pinentry executables for the GnuPG Assuan protocol.
Both the plain tty and wide-character ncurses interfaces are included.
The upstream default executable is a symlink to the curses frontend.
No GnuPG agent configuration or keychain integration is modified.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' c2970f16d6afb66ecddfca767d743936c86239bff936eed7fd7597a678414b63 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fe7be7d1c2eb75b1d80cdc1e157974b5bd438b5c67f3000c88c0278f3964acba '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 6f57d0e17fefd2238bd037aebf03efa960641629dd61dd9d47f122a829f6e375 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n pinentry-%{version}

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
export GPGRT_CONFIG="%{_bindir}/gpgrt-config"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
%{_bindir}/pkgconf --atleast-version=1.16 gpg-error
%{_bindir}/pkgconf --atleast-version=2.1.0 libassuan
%{_bindir}/pkgconf --modversion ncursesw
./configure --prefix="%{_prefix}" --bindir="%{_bindir}" --libdir="%{_libdir}" \
    --includedir="%{_includedir}" --datadir="%{_datadir}" --infodir="%{_datadir}/info" \
    --enable-pinentry-tty --enable-pinentry-curses --disable-fallback-curses \
    --with-ncurses-include-dir="%{_includedir}/ncursesw" --with-libiconv-prefix="%{_prefix}" \
    --disable-pinentry-emacs --disable-inside-emacs --disable-pinentry-gtk2 \
    --disable-pinentry-gnome3 --disable-pinentry-qt --disable-pinentry-qt5 \
    --disable-pinentry-qt4 --disable-pinentry-tqt --disable-pinentry-fltk \
    --disable-pinentry-efl --disable-libsecret --enable-doc
%{__make} -j1

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_datadir}/info/dir"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README NEWS AUTHORS THANKS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH DISPLAY WAYLAND_DISPLAY
export TMPDIR="$(/usr/bin/mktemp -d /tmp/pinentry-check.XXXXXX)"
trap 'rm -rf "$TMPDIR"' EXIT
export HOME="$TMPDIR"
export GNUPGHOME="$TMPDIR/gnupg"
mkdir -m 0700 "$GNUPGHOME"
# Upstream exposes the standard make check target but no automated TESTS.
%{__make} -j1 check
test "$(readlink "%{buildroot}%{_bindir}/pinentry")" = pinentry-curses
for flavor in tty curses; do
    binary="%{buildroot}%{_bindir}/pinentry-$flavor"
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    /usr/bin/otool -L "$binary"
    /usr/bin/otool -L "$binary" | grep -F '%{_libdir}/libassuan.'
    /usr/bin/otool -L "$binary" | grep -F '%{_libdir}/libgpg-error.'
    if /usr/bin/otool -L "$binary" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
    "$binary" --version | grep -F '%{version}'
    printf 'GETINFO version\nGETINFO flavor\nBYE\n' | "$binary" > "$TMPDIR/$flavor.log"
    cat "$TMPDIR/$flavor.log"
    grep -Fx 'D %{version}' "$TMPDIR/$flavor.log"
    grep -F "D $flavor" "$TMPDIR/$flavor.log"
    if grep -E '^ERR ' "$TMPDIR/$flavor.log"; then exit 1; fi
done
/usr/bin/otool -L "%{buildroot}%{_bindir}/pinentry-curses" | grep -F '%{_libdir}/libncursesw.'

%files
%defattr(-,root,wheel,-)
%{_bindir}/pinentry
%{_bindir}/pinentry-tty
%{_bindir}/pinentry-curses
%{_datadir}/info/pinentry.info*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%doc %{_defaultdocdir}/packages/%{name}/AUTHORS
%doc %{_defaultdocdir}/packages/%{name}/THANKS
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
