# SPEC file for drm-diffutils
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

Name:           drm-diffutils
Version:        3.12
Release:        1
Summary:        GNU tools for comparing and merging files
License:        GPL-3.0-or-later AND GFDL-1.3-or-later
URL:            https://www.gnu.org/software/diffutils/
Source0:        https://ftp.gnu.org/gnu/diffutils/diffutils-%{version}.tar.xz
# Source0 SHA256: 7c8b7f9fc8609141fdea9cece85249d308624391ff61dedaf528fcb337727dfd
Source99:       daruma-dsym.sh

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-gettext
Requires:       drm-libiconv
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__xz}
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-pkgconf
Provides:       diffutils = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
GNU tools for comparing and merging files for Apple Silicon macOS.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and sources from this build of %{name}.

%prep
echo '7c8b7f9fc8609141fdea9cece85249d308624391ff61dedaf528fcb337727dfd  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n diffutils-%{version}

%build
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export CXXFLAGS="$CFLAGS"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-arch arm64 -L%{_libdir} -Wl,-headerpad_max_install_names"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
./configure --prefix=%{_prefix} --libdir=%{_libdir} --mandir=%{_mandir} --infodir=%{_datadir}/info --enable-nls --with-libintl-prefix=%{_prefix} --with-libiconv-prefix=%{_prefix}
%{__make} -j6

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

# Darwin bootstrap (#142). Still execute the known gnulib failures.
# ISO-8859-1, EUC-JP and GB18030 classifications differ on Darwin.
# The concurrent nl_langinfo probe also aborts. Unexpected passes require review.
echo 'XFAIL_TESTS += test-c32isalnum.sh test-c32isalpha.sh test-c32isgraph.sh test-c32islower.sh test-c32isprint.sh test-c32ispunct.sh test-c32isspace.sh test-c32isupper.sh test-c32tolower.sh test-fnmatch-2.sh test-fnmatch-4.sh test-fnmatch-5.sh test-nl_langinfo-mt' >> gnulib-tests/Makefile
%{__make} -j4 check
# Exercise C, POSIX and UTF-8 separately even when a legacy locale failed first.
(
    cd gnulib-tests
    export LOCALE_FR=none LOCALE_JA=none LOCALE_ZH_CN=none LOCALE_FR_UTF8=fr_FR.UTF-8
    # Darwin also excludes U+00D7 from punctuation in UTF-8. Require
    # either success or precisely that known assertion in this additional run.
    LC_ALL=C ./test-c32ispunct 0
    LC_ALL=POSIX ./test-c32ispunct 0
    if ! LC_ALL=fr_FR.UTF-8 ./test-c32ispunct 3 2> punct-utf8.log; then
        cat punct-utf8.log
        grep -Fq "test-c32ispunct.c:222: assertion 'is != 0' failed" punct-utf8.log || exit 1
    fi
    for test_script in test-c32isalnum.sh test-c32isalpha.sh test-c32isgraph.sh test-c32islower.sh test-c32isprint.sh test-c32isspace.sh test-c32isupper.sh test-c32tolower.sh; do
        /bin/sh "./$test_script" || exit 1
    done
)
echo a > first
echo b > second
"%{buildroot}%{_bindir}/cmp" first first
rc=0
"%{buildroot}%{_bindir}/diff" -u first second > delta || rc=$?
test "$rc" = 1
grep -Fx '+b' delta

%files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/
%{_bindir}/*
%{_mandir}/man1/*
%{_datadir}/info/*
%{_datadir}/locale/

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
