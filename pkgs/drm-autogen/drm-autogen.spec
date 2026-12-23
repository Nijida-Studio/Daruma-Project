# SPEC file for drm-autogen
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
# ODTS Task: #105
#   https://github.com/Nijida-Studio/Daruma-Project/issues/105

Name:           drm-autogen
Version:        5.18.16
Release:        1
Summary:        GNU AutoGen template processor
License:        GPL-3.0-or-later AND (LGPL-3.0-or-later OR BSD-3-Clause)
URL:            https://www.gnu.org/software/autogen/
Source0:        https://ftp.gnu.org/gnu/autogen/rel%{version}/autogen-%{version}.tar.xz
# Source0 SHA256: f8a13466b48faa3ba99fe17a069e71c9ab006d9b1cfabe699f8c60a47d5bb49a
Patch0:         drm-autogen-5.18.16-darwin-gcc.patch

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__xz}
Requires:       drm-guile
BuildRequires:  drm-guile
BuildRequires:  drm-pkgconf
BuildRequires:  drm-automake
BuildRequires:  drm-texinfo

%description
GNU AutoGen generates files from templates and definitions. GCC uses it to generate the fixincludes checks.

%prep
%setup -q -n autogen-%{version}
# ODTS #105: Darwin struct stat members GCC 16 diagnostics and libopts release inputs.
%patch -P 0 -p1
# ODTS #105: obtain the Darwin arm64 triplet from Daruma Automake.
aux="$(%{_bindir}/automake --print-libdir)"
for name in config.guess config.sub; do
    /usr/bin/install -m 0755 "$aux/$name" "config/$name"
done
# ODTS #105: BSD mktemp needs the X placeholders at the end of the name.
for script in agen5/mk-stamps.sh build-aux/run-ag.sh config/mk-shdefs.in; do
    /usr/bin/sed -i '' 's|mktemp --suffix=[.]tdir -d /tmp/|mktemp -d "${TMPDIR:-/tmp}"/|' "$script"
done
%build
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-L%{_libdir}"
export CFLAGS="-O2 -std=gnu17"
# ODTS #105: use Daruma Guile and the native SDK XML interface.
export GUILE_EFFECTIVE_VERSION=2.2
%{__pkg_config} --exists guile-2.2
# ODTS #105: bootstrap from release-generated sources without an installed AutoGen.
./configure --disable-dependency-tracking --prefix="%{_prefix}" --libdir="%{_libdir}" --enable-static-autogen \
    --with-libxml2-cflags="-isystem $SDKROOT/usr/include/libxml2" --with-libxml2-libs="-lxml2"
%{__make} -j4

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_infodir}/dir" "%{buildroot}%{_libdir}/libopts.la"
/usr/bin/install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{__make} -k -j4 check
tool="%{buildroot}%{_bindir}/autogen"
test "$(/usr/bin/lipo -archs "$tool")" = arm64
/usr/bin/otool -L "$tool" > linkage.raw
/usr/bin/sed '1d' linkage.raw > linkage.txt
test -s linkage.txt
cat linkage.txt
grep -F "%{_libdir}/libguile-2.2." linkage.txt
if grep -E "/opt/homebrew/|/rpm/build/" linkage.txt; then exit 1; fi

%files
%defattr(-,root,wheel,-)
%{_bindir}/autogen
%{_bindir}/autoopts-config
%{_bindir}/columns
%{_bindir}/getdefs
%{_bindir}/xml2ag
%{_includedir}/autoopts/
%{_libdir}/libopts*.dylib
%{_libdir}/libopts.a
%{_libdir}/autogen/
%{_libdir}/pkgconfig/autoopts.pc
%{_datadir}/autogen/
%{_datadir}/aclocal/autoopts.m4
%{_infodir}/autogen.info*
%{_mandir}/man1/*.1*
%{_mandir}/man3/*.3*
%license %{_defaultlicensedir}/%{name}/
