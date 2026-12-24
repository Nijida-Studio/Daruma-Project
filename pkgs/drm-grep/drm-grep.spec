# SPEC file for drm-grep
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

Name:           drm-grep
Version:        3.12
Release:        1
Summary:        GNU pattern matching tools
License:        GPL-3.0-or-later AND GFDL-1.3-or-later
URL:            https://www.gnu.org/software/grep/
Source0:        https://ftp.gnu.org/gnu/grep/grep-%{version}.tar.xz
# Source0 SHA256: 2649b27c0e90e632eadcd757be06c6e9a4f48d941de51e7c0f83ff76408a07b9
Source99:       daruma-dsym.sh

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-gettext
Requires:       drm-libiconv
Requires:       drm-pcre2
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__xz}
BuildRequires:  drm-gettext-devel
BuildRequires:  drm-libiconv-devel
BuildRequires:  drm-pkgconf
BuildRequires:  drm-pcre2-devel
Provides:       grep = %{version}-%{release}
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
GNU pattern matching tools for Apple Silicon macOS.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and sources from this build of %{name}.

%prep
echo '2649b27c0e90e632eadcd757be06c6e9a4f48d941de51e7c0f83ff76408a07b9  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n grep-%{version}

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
echo 'XFAIL_TESTS += test-c32isalnum.sh test-c32isalpha.sh test-c32isgraph.sh test-c32islower.sh test-c32isprint.sh test-c32ispunct.sh test-c32isspace.sh test-c32isupper.sh test-c32tolower.sh test-c32toupper.sh test-fnmatch-2.sh test-fnmatch-4.sh test-fnmatch-5.sh test-nl_langinfo-mt' >> gnulib-tests/Makefile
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
    for test_script in test-c32isalnum.sh test-c32isalpha.sh test-c32isgraph.sh test-c32islower.sh test-c32isprint.sh test-c32isspace.sh test-c32isupper.sh test-c32tolower.sh test-c32toupper.sh; do
        /bin/sh "./$test_script" || exit 1
    done
)
echo abc123 | "%{buildroot}%{_bindir}/grep" -Po '(?<=abc)\d+' | grep -Fx 123
/usr/bin/otool -L "%{buildroot}%{_bindir}/grep" | grep -F "%{_libdir}/libpcre2-8."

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
