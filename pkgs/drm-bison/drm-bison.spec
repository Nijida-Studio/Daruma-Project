# SPEC file for drm-bison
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
# ODTS Task: #172
#   https://github.com/Nijida-Studio/Daruma-Project/issues/172
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #19
#   https://github.com/Nijida-Studio/Daruma-Project/issues/19

Name:           drm-bison
Version:        3.8.2
Release:        4
Summary:        GNU parser generator
License:        GPL-3.0-or-later AND GFDL-1.3-or-later AND GPL-3.0-or-later WITH Bison-exception-2.2
URL:            https://www.gnu.org/software/bison/
Source99:       daruma-dsym.sh
Source0:        https://ftp.gnu.org/gnu/bison/bison-%{version}.tar.xz
# Source0 SHA256: 9bba0214ccf7f1079c5d59210045227bcf619519840ebfa80cd3849cff5a5bf2
Source1:        bison-release-notes-3.8.2-4.md
# Source1 SHA256: 1e135f0f3042d34b4f908cc11cca6f19ca650803f7aa1e1c0a90ad1b16a4f9f6
# Daruma retires Java 7 support; use the existing Java 8 compiler capability probe.
Patch0:         bison-3.8.2-java8-tests.patch
# Patch0 SHA256: fcc2c14e3353d8cb2eda85080feb924953da2852d60512baa7eb7179bb74a17d

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-m4
Requires:       drm-libiconv
Requires:       drm-gettext
BuildRequires:  daruma-base-system
BuildRequires:  drm-m4
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-gettext
BuildRequires:  daruma-rpm-config
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}

Provides:       bison = %{version}-%{release}
Provides:       yacc

BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-temurin >= 25
BuildRequires:  drm-patch

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}
%global temurin_java_home /opt/daruma.opt/temurin25/Contents/Home

%description
GNU Bison is a parser generator compatible with traditional Yacc.
Daruma provides the native Apple Silicon build, including the yacc
wrapper, parser skeletons, examples and native-language support.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}

%description devel
The static yacc compatibility library for consumer development.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' 9bba0214ccf7f1079c5d59210045227bcf619519840ebfa80cd3849cff5a5bf2 "%{SOURCE0}" | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e "%{SOURCE99}" | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 1e135f0f3042d34b4f908cc11cca6f19ca650803f7aa1e1c0a90ad1b16a4f9f6 "%{SOURCE1}" | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fcc2c14e3353d8cb2eda85080feb924953da2852d60512baa7eb7179bb74a17d "%{PATCH0}" | /usr/bin/shasum -a 256 -c -
%setup -q -n bison-%{version}
# Patch both authoritative configure.ac and the shipped generated configure.
# Retain their original relative timestamps; avoid regenerating unrelated
# Autotools files with a different version of Autoconf/Automake.
/usr/bin/touch -r configure.ac .daruma-configure-ac-time
/usr/bin/touch -r configure .daruma-configure-time
%{__patch} --fuzz=0 -p1 < "%{PATCH0}"
/usr/bin/touch -r .daruma-configure-ac-time configure.ac
/usr/bin/touch -r .daruma-configure-time configure
rm -f .daruma-configure-ac-time .daruma-configure-time

%build
export PATH="%{temurin_java_home}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset JAVA_HOME JAVA_TOOL_OPTIONS JDK_JAVA_OPTIONS _JAVA_OPTIONS CLASSPATH JAVA_VERBOSE
export JAVA="%{temurin_java_home}/bin/java" JAVAC="%{temurin_java_home}/bin/javac"
test -x "$JAVA" && test -x "$JAVAC"
"$JAVA" -version
"$JAVAC" -version
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export M4="%{_bindir}/m4"
# Bison 3.8.2 predates the compiler's C23 default.
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64 -std=gnu11"
export CXXFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir}"

test "$(uname -m)" = arm64

./configure \
    --prefix="%{_prefix}" \
    --bindir="%{_bindir}" \
    --libdir="%{_libdir}" \
    --datadir="%{_datadir}" \
    --mandir="%{_mandir}" \
    --infodir="%{_datadir}/info" \
    --sysconfdir="%{_sysconfdir}" \
    --docdir="%{_defaultdocdir}/packages/%{name}" \
    --with-libiconv-prefix="%{_prefix}" \
    --with-libintl-prefix="%{_prefix}" \
    --enable-nls

# Do not silently skip Java coverage because the capability probe failed.
/usr/bin/grep -Fx "CONF_JAVA = $JAVA" Makefile
/usr/bin/grep -Fx "CONF_JAVAC = $JAVAC -target 1.8 -source 1.8" Makefile
%{__make} -j2

%install
%{daruma_compilers}
export PATH="%{temurin_java_home}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset JAVA_HOME JAVA_TOOL_OPTIONS JDK_JAVA_OPTIONS _JAVA_OPTIONS CLASSPATH JAVA_VERBOSE
export JAVA="%{temurin_java_home}/bin/java" JAVAC="%{temurin_java_home}/bin/javac"
export M4="%{_bindir}/m4"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} install DESTDIR="%{buildroot}"

rm -f "%{buildroot}%{_datadir}/info/dir"
mkdir -p "%{buildroot}%{_defaultdocdir}/packages/%{name}"
/usr/bin/install -m 0644 AUTHORS NEWS README COPYING \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 "%{SOURCE1}" \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}/release-notes-%{version}-%{release}.md"

# Preserve upstream examples and other installed documentation.
doc="%{buildroot}%{_defaultdocdir}/packages/%{name}"
find "$doc" -mindepth 1 ! -path "$doc/COPYING" \
    | LC_ALL=C sort | while IFS= read -r f; do
    if [ -d "$f" ]; then
        echo '%%dir' "${f#%{buildroot}}"
    else
        echo '%%doc' "${f#%{buildroot}}"
    fi
done > bison-docs.list

/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{temurin_java_home}/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset JAVA_HOME JAVA_TOOL_OPTIONS JDK_JAVA_OPTIONS _JAVA_OPTIONS CLASSPATH JAVA_VERBOSE
export JAVA="%{temurin_java_home}/bin/java" JAVAC="%{temurin_java_home}/bin/javac"
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export M4="%{_bindir}/m4"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# Keep the entire original testsuite, and require the Java-specific groups
# which previously reported SKIP. This does not change expectations.
%{__make} check TESTSUITEFLAGS=-j2
for group in 213 467 468 589 590 591 592 593 594 595 596 597 598 599 600 601 602 603 651 693 694 695 696 697 698 699 700 701 702; do
    /usr/bin/grep -E "^[[:space:]]*${group}[.] .*: ok([[:space:]]|$)" tests/testsuite.log
done

binary="%{buildroot}%{_bindir}/bison"
"$binary" --version | /usr/bin/grep -F "%{version}"
test -x "%{buildroot}%{_bindir}/yacc"
linked_libraries="$(/usr/bin/otool -L "$binary")"
printf '%%s\n' "$linked_libraries"
if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -E '^[[:space:]]+(/opt/|/Users/|@rpath/|@loader_path/)'; then
    echo "Unexpected external library dependency" >&2
    exit 1
fi

%files -f bison-docs.list
%defattr(-,root,wheel,-)
%{_bindir}/bison
%{_bindir}/yacc
%{_datadir}/locale/*/LC_MESSAGES/bison*.mo
%{_datadir}/aclocal/bison-i18n.m4
%{_datadir}/bison/
%{_datadir}/info/bison.info*
%{_mandir}/man1/*
%dir %{_defaultdocdir}/packages/%{name}
%license %{_defaultdocdir}/packages/%{name}/COPYING

%files devel
%defattr(-,root,wheel,-)
%{_libdir}/liby.a

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
