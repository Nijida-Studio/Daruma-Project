# SPEC file for drm-perl-www-curl
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #222 https://github.com/Nijida-Studio/Daruma-Project/issues/222
# Compatibility item #225, tasks #226–230.

Name:           drm-perl-www-curl
Version:        4.17
Release:        2
Summary:        Native libcurl bindings for Daruma Perl
License:        MIT
URL:            https://metacpan.org/dist/WWW-Curl
Source0:        https://cpan.metacpan.org/authors/id/S/SZ/SZBALINT/WWW-Curl-%{version}.tar.gz
# Source0 SHA256: 52ffab110e32348d775f241c973eb56f96b08eedbc110d77d257cdb0a24ab7ba
Source1:        www-curl-check.pl
# Source1 SHA256: cc6f8b91d205a76ff2a2dee8f04a31b7ba2d9e5f7f6ee3e1e05a62f7a07a5ad1
Source2:        www-curl-loopback.c
# Source2 SHA256: f5b43a77ed34a9c3b3883f75db4288a39e7723a2c37a8016af20587cf97e6244
Source3:        www-curl-api.c
# Source3 SHA256: c450855cc106e1d4cce2fb1b941828c0f0a53051be02609faff54f6c56fed9c5
Source99:       daruma-dsym-gnu.sh
# Source99 SHA256: 179e2cb0c89d83236011ae517abed524b1a43062fb3adabc01ab56fc2b95db4e
Patch0:         WWW-Curl-%{version}-libcurl-handles.patch
# Patch0 SHA256: 8d569eadbb32e034421a4277050b682b6c5e858da52c721ab2cb659bf432980e
Patch1:         WWW-Curl-%{version}-api-constants.patch
# Patch1 SHA256: 9678f4b761a3792c514a538100277124449d5376f3bf87fc1acf271db7a4c8f7
Patch2:         WWW-Curl-%{version}-multi-wakeup.patch
# Patch2 SHA256: 447cf4481ac622e1110278c95335dcf03c03953a4e04a9088dbfd5f3ad2f4669

Requires:       drm-perl = 5.44.0-1
Requires:       drm-curl >= 8.24.0-2
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-perl = 5.44.0-1
BuildRequires:  drm-perl-devel = 5.44.0-1
BuildRequires:  drm-curl >= 8.24.0-2
BuildRequires:  drm-curl-devel >= 8.24.0-2
BuildRequires:  drm-gcc >= 16.2.0
# Already in the curl build closure. Required directly by the TLS fixture.
BuildRequires:  drm-openssl >= 3.5
BuildRequires:  drm-openssl-devel >= 3.5
BuildRequires:  drm-coreutils
BuildRequires:  drm-findutils
BuildRequires:  drm-gawk
BuildRequires:  drm-grep
BuildRequires:  drm-patch
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Provides:       perl(WWW::Curl) = %{version}
Provides:       perl(WWW::Curl::Easy) = %{version}
Provides:       perl(WWW::Curl::Form) = %{version}
Provides:       perl(WWW::Curl::Multi)
Provides:       perl(WWW::Curl::Share)

%global perlbin /opt/daruma.opt/perl/bin/perl
%global perl_vendor_root /opt/daruma.opt/perl/vendor
%global perl_vendor_arch %{perl_vendor_root}/lib/vendor_perl/5.44.0/darwin-thread-multi-2level
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
WWW::Curl exposes the Easy, Multi, Share and Form interfaces to Daruma
Perl through a native XS bundle linked to the Daruma libcurl library.

%package debug
Summary:        WWW::Curl Mach-O symbols and XS sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM, XS, typemap, generated C and constant definitions.

%prep
echo "52ffab110e32348d775f241c973eb56f96b08eedbc110d77d257cdb0a24ab7ba  %{SOURCE0}" | %{_bindir}/sha256sum --check -
echo "cc6f8b91d205a76ff2a2dee8f04a31b7ba2d9e5f7f6ee3e1e05a62f7a07a5ad1  %{SOURCE1}" | %{_bindir}/sha256sum --check -
echo "f5b43a77ed34a9c3b3883f75db4288a39e7723a2c37a8016af20587cf97e6244  %{SOURCE2}" | %{_bindir}/sha256sum --check -
echo "c450855cc106e1d4cce2fb1b941828c0f0a53051be02609faff54f6c56fed9c5  %{SOURCE3}" | %{_bindir}/sha256sum --check -
echo "179e2cb0c89d83236011ae517abed524b1a43062fb3adabc01ab56fc2b95db4e  %{SOURCE99}" | %{_bindir}/sha256sum --check -
echo "8d569eadbb32e034421a4277050b682b6c5e858da52c721ab2cb659bf432980e  %{PATCH0}" | %{_bindir}/sha256sum --check -
echo "9678f4b761a3792c514a538100277124449d5376f3bf87fc1acf271db7a4c8f7  %{PATCH1}" | %{_bindir}/sha256sum --check -
echo "447cf4481ac622e1110278c95335dcf03c03953a4e04a9088dbfd5f3ad2f4669  %{PATCH2}" | %{_bindir}/sha256sum --check -
%setup -q -n WWW-Curl-%{version}
# Remove the production patches once upstream supports the public handles,
# PerlIO and integer constants from current libcurl headers.
%{__patch} --batch --fuzz=0 -p1 < "%{PATCH0}"
%{__patch} --batch --fuzz=0 -p1 < "%{PATCH1}"
# Test only (#229). Keep the original summed transport limit of two.
# Retire when upstream independently accounts for the native wakeup pipe.
%{__patch} --batch --fuzz=0 -p1 < "%{PATCH2}"

%build
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_MB_OPT_DEFAULT PERL_MM_USE_DEFAULT
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/build-home" TMPDIR="$PWD/build-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
test -d "$SDKROOT"
export CURL_CONFIG="%{_bindir}/curl-config"
test "$(%{perlbin} -MConfig -e 'print $Config{vendorarchexp}')" = "%{perl_vendor_arch}"
test "$(%{perlbin} -MConfig -e 'print $Config{cc}')" = "$CC"
# #166 owns the general cpp provider. This wrapper is private to this build.
export WWW_CURL_CPP="$TMPDIR/cpp-16-sdk"
cat > "$WWW_CURL_CPP" <<'END_CPP'
#!/bin/sh
set -eu
echo "Preprocessing $* with %{_bindir}/cpp-16 -isysroot $SDKROOT" >&2
rc=0
%{_bindir}/cpp-16 -isysroot "$SDKROOT" -H "$@" 2>"$TMPDIR/cpp.headers" || rc=$?
echo "cpp-16 exit $rc" >&2
if test "$rc" -ne 0; then cat "$TMPDIR/cpp.headers" >&2; exit "$rc"; fi
grep -F "%{_includedir}/curl/curlver.h" "$TMPDIR/cpp.headers" >&2
grep -F "%{_includedir}/curl/multi.h" "$TMPDIR/cpp.headers" >&2
grep -F "$SDKROOT/usr/include/stdio.h" "$TMPDIR/cpp.headers" >&2
END_CPP
chmod 0700 "$WWW_CURL_CPP"
# The distribution intentionally exposes historic, deprecated curl options.
# Keep those diagnostics visible and reject all other compiler warnings.
# GCC and the assembler can use different spellings of a symlinked root.
map="$PWD=%{debug_path}/source"
debug_flags="-Wa,-fdebug-prefix-map=$map -fdebug-prefix-map=$map"
if test "$PWD" != "$(pwd -P)"; then
    map="$(pwd -P)=%{debug_path}/source"
    debug_flags="$debug_flags -Wa,-fdebug-prefix-map=$map -fdebug-prefix-map=$map"
fi
%{perlbin} -I. Makefile.PL "%{_includedir}" INSTALLDIRS=vendor NO_PACKLIST=1 NO_PERLLOCAL=1 \
    OPTIMIZE="-O2 -g -gdwarf-4 -Werror -Wno-error=deprecated-declarations $debug_flags"
# Keep the UUID independent of the object timestamp and build tree.
%{__make} -j4 OTHERLDFLAGS="-Wl,-oso_prefix,.,-reproducible"

%install
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_MB_OPT_DEFAULT PERL_MM_USE_DEFAULT
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/build-home" TMPDIR="$PWD/build-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
test -d "$SDKROOT"
%{__make} install DESTDIR="%{buildroot}"
install -d "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{perl_vendor_root}" "%{debug_path}"
install -m 0644 Curl.xs typemap "%{buildroot}%{debug_path}/source/"
for src in Curl.c curlopt-constants.c Curl.xs typemap; do
    test -s "%{buildroot}%{debug_path}/source/$src"
done
# Strip the object map only after dsymutil has used it. Record the
# installed XS path in the relocation metadata.
xs="%{perl_vendor_arch}/auto/WWW/Curl/Curl.bundle"
dsym="%{buildroot}%{debug_path}/symbols/Curl.bundle.dSYM"
/usr/bin/strip -S -o "$TMPDIR/Curl.bundle" "%{buildroot}$xs"
install -m 0555 "$TMPDIR/Curl.bundle" "%{buildroot}$xs"
for yaml in "$dsym"/Contents/Resources/Relocations/*/Curl.bundle.yml; do
    test -f "$yaml" || continue
    awk -v file="$xs" '
        /^binary-path:/ && index($0, file) {
            $0 = "binary-path:     \047" file "\047"
            seen++
        }
        { print }
        END { exit (seen != 1) }
    ' "$yaml" > "$TMPDIR/relocations.yml"
    install -m 0644 "$TMPDIR/relocations.yml" "$yaml"
done
/usr/bin/codesign --verify "%{buildroot}$xs"
/usr/bin/dwarfdump --uuid "%{buildroot}$xs" "$dsym" > "$TMPDIR/uuids"
cat "$TMPDIR/uuids"
awk 'NR == 1 { uuid = $2 } END { exit (NR != 2 || !uuid || $2 != uuid) }' "$TMPDIR/uuids"
/usr/bin/dwarfdump --debug-info "$dsym" > "$TMPDIR/dwarf-info"
for src in Curl.c Curl.xs curlopt-constants.c; do
    grep -Fq "\"%{debug_path}/source/$src\"" "$TMPDIR/dwarf-info"
done

%check
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MM_OPT PERL_MB_OPT PERL_MB_OPT_DEFAULT PERL_MM_USE_DEFAULT
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/build-home" TMPDIR="$PWD/build-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
test -d "$SDKROOT"
bundle="%{buildroot}%{perl_vendor_arch}/auto/WWW/Curl/Curl.bundle"
/usr/bin/otool -L "$bundle" > "$TMPDIR/linkage"
cat "$TMPDIR/linkage"
awk 'NR > 1 { if ($1 == "/usr/local/lib/libcurl.4.dylib") found=1;
               else if ($1 !~ "^/usr/lib/" && $1 !~ "^/System/Library/") bad=1 }
     END { exit (!found || bad) }' "$TMPDIR/linkage"
"$CC" -std=c17 -O2 -Wall -Wextra -Werror -isysroot "$SDKROOT" -I%{_includedir} -L%{_libdir} \
    "%{SOURCE2}" -lssl -lcrypto -o "$TMPDIR/loopback"
"$CC" -std=c17 -O2 -Werror -isysroot "$SDKROOT" -I%{_includedir} -L%{_libdir} \
    "%{SOURCE3}" -lcurl -o "$TMPDIR/api"
# Probe the final stripped XS and vendor files. MakeMaker tests its own blib.
%{perlbin} -I"%{buildroot}%{perl_vendor_arch}" "%{SOURCE1}" "$TMPDIR/loopback" "$TMPDIR/api" \
    "$bundle" "%{__make}" test TEST_VERBOSE=1

%files
%defattr(-,root,wheel,-)
%license %{_defaultlicensedir}/%{name}/
%{perl_vendor_arch}/WWW/Curl.pm
%{perl_vendor_arch}/WWW/Curl/
%{perl_vendor_arch}/auto/WWW/Curl/
%{perl_vendor_root}/man/man3/WWW::Curl.3*

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
