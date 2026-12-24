# SPEC file for drm-gettext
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
# ODTS Task: #142
#   https://github.com/Nijida-Studio/Daruma-Project/issues/142

Name:           drm-gettext
Version:        1.0
Release:        1
Summary:        GNU translation tools, message catalogs and runtime libraries
License:        GPL-3.0-or-later AND LGPL-2.1-or-later AND GFDL-1.3-or-later
URL:            https://www.gnu.org/software/gettext/
Source0:        https://ftp.gnu.org/gnu/gettext/gettext-%{version}.tar.xz
# Source0 SHA256: 71132a3fb71e68245b8f2ac4e9e97137d3e5c02f415636eb508ae607bc01add7
Source99:       daruma-dsym-gnu.sh

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-libiconv
Requires:       drm-ncurses
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__xz}
BuildRequires:  drm-ncurses-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-pkgconf
Provides:       gettext = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
GNU translation tools, message catalogs and runtime libraries for Apple Silicon macOS.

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
echo '71132a3fb71e68245b8f2ac4e9e97137d3e5c02f415636eb508ae607bc01add7  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n gettext-%{version}

%build
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CXXFLAGS="$CFLAGS"
export CPPFLAGS="-I%{_includedir}"
# libtextstyle looks for -lncurses. Keep the alias private to this build.
mkdir daruma-terminfo
ln -s "%{?daruma_stage}%{!?daruma_stage:%{_prefix}}/lib/libncursesw.dylib" daruma-terminfo/libncurses.dylib
test -f daruma-terminfo/libncurses.dylib
export LDFLAGS="-L$PWD/daruma-terminfo -arch arm64 -L%{_libdir} -Wl,-headerpad_max_install_names"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"

# Keep the Unicode predicates and conversion offsets in sync with gettext 1.0 gnulib. External libunistring 1.5 fails 12 upstream tests.
./configure --prefix=%{_prefix} --libdir=%{_libdir} --mandir=%{_mandir} --infodir=%{_datadir}/info --disable-static --with-included-libintl --with-libiconv-prefix=%{_prefix} --with-included-libunistring --with-included-libxml --without-emacs --without-git --disable-java --disable-csharp --disable-d
%{__make} -j6

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_datadir}/info/dir"
install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 COPYING gettext-runtime/intl/COPYING.LIB "%{buildroot}%{_defaultlicensedir}/%{name}/"
# Separate development interfaces from tools and runtime data before dSYM creation.
find "%{buildroot}%{_libdir}" -name '*.la' -delete
(
    cd "%{buildroot}"
    find . \( -type f -o -type l \) -print | LC_ALL=C sort
) > payload.list
: > runtime.files
: > devel.files
while IFS= read -r entry; do
    path=${entry#.}
    case "$path" in
      %{_defaultlicensedir}/%{name}/*) continue ;;
      %{_includedir}/*|%{_libdir}/pkgconfig/*|%{_datadir}/aclocal/*|%{_libdir}/*.a) target=devel.files ;;
      %{_libdir}/*.dylib)
        if test -L "%{buildroot}$path"; then target=devel.files; else target=runtime.files; fi ;;
      %{_mandir}/*|%{_datadir}/info/*) continue ;;
      %{_bindir}/*|%{_libdir}/gettext/*|%{_prefix}/libexec/*|%{_datadir}/*) target=runtime.files ;;
      *) echo "Unexpected installed file: $path" >&2; exit 1 ;;
    esac
    printf '"%%s"\n' "$path" >> "$target"
done < payload.list
test -s runtime.files && test -s devel.files
%{?daruma_finish}
/usr/bin/otool -L "%{buildroot}%{_libdir}/libtextstyle.0.dylib" | grep -F "%{_libdir}/libncursesw."
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"

%{__make} -j8 check
export DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}%{?daruma_stage::%{daruma_stage}/lib}"
mkdir -p locale/de/LC_MESSAGES
cat > probe.po <<'END'
msgid ""
msgstr "Content-Type: text/plain; charset=UTF-8\n"

msgid "Hello"
msgstr "Hallo"
END
"%{buildroot}%{_bindir}/msgfmt" -o locale/de/LC_MESSAGES/daruma.mo probe.po
"%{buildroot}%{_bindir}/msgunfmt" locale/de/LC_MESSAGES/daruma.mo | grep -F 'msgstr "Hallo"'
cat > sample.c <<'END'
#include <stdio.h>
#include <locale.h>
#include <libintl.h>
int main(int argc, char **argv) {
  if (!setlocale(LC_ALL,"")) return 1;
  bindtextdomain("daruma",argv[1]);
  puts(dgettext("daruma","Hello"));
}
END
"$CC" -I"%{buildroot}%{_includedir}" -L"%{buildroot}%{_libdir}" sample.c -lintl -o sample
LANGUAGE=de LC_ALL=de_DE.UTF-8 ./sample "$PWD/locale" | grep -Fx Hallo

%files -f runtime.files
%{_mandir}/man1/*
%{_mandir}/man3/*
%{_datadir}/info/*
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/

%files devel -f devel.files
%defattr(-,root,wheel,-)

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
