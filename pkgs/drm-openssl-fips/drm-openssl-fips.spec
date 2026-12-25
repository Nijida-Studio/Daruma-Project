# Daruma — a Nijida Studio project
# ODTS Task: #195
# https://github.com/Nijida-Studio/Daruma-Project/issues/195
# SPDX-License-Identifier: Apache-2.0

# The module must be copied byte-for-byte, never modified by RPM strip/debuginfo.
%global __os_install_post %{nil}
%global __debug_install_post %{nil}
%global debug_package %{nil}
%global daruma_perl /opt/daruma.opt/perl/bin/perl
%global ssl_dir %{_sysconfdir}/ssl

Name:           drm-openssl-fips
Version:        3.5.9
Release:        1
Summary:        Optional OpenSSL FIPS provider from official source
License:        Apache-2.0
URL:            https://openssl-library.org/
Source0:        https://github.com/openssl/openssl/releases/download/openssl-%{version}/openssl-%{version}.tar.gz
Source1:        https://github.com/openssl/openssl/releases/download/openssl-%{version}/openssl-%{version}.tar.gz.asc
Source2:        https://www.openssl-library.org/source/pubkeys.asc#/openssl-pubkeys.asc
Source3:        https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/security-policies/140sp5586.pdf#/openssl-fips-3.5.9-security-policy.pdf
Source4:        drm-openssl-fips-README.md
# Source0 independently checked against upstream SHA-256 and detached signature.
# Primary B146647E45A7B33947AB226B2A2C87D161692D40; signature subkey C46ED3F2CBEFDA1FDAADA44264ED7B1DCCE71CB2.
Requires:       daruma-skeleton
Requires:       drm-openssl >= 3.5.10
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-perl
BuildRequires:  drm-perl-text-template
BuildRequires:  drm-openssl >= 3.5.10
BuildRequires:  /usr/bin/clang
BuildRequires:  /usr/bin/xcrun
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}

%description
Optional provider from the official unmodified OpenSSL FIPS source release,
independently packaged for use with Daruma OpenSSL. Does not globally activate
FIPS, ship a machine-specific integrity configuration or claim formal validation
of Daruma's build or platform. Refer to its Security Policy and operator guidance.

%prep
printf '%%s  %%s\n' 603f5602e2eef00d77fbd429d34dcd5822bb301757a1bc9cdb24c670f1eb859a '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' bdccf2057a7c4ae377b40e832cb8c632ae8b532d4fb64cc7b843066eee748f89 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 56e106cd1c44bdb117aec24795f6dfbecaa9bfa0a2901b85331f0059aad16d53 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' b8df18d0abf8d27ffe39b0cb70ce032a2377ad9c659f6d8898118f5ef76414bc '%{SOURCE3}' | /usr/bin/shasum -a 256 -c -
%setup -q -n openssl-%{version}

%build
export PATH="/opt/daruma.opt/perl/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH OPENSSL_CONF OPENSSL_MODULES OPENSSL_ENGINES
unset PERL5LIB PERL5OPT PERL_LOCAL_LIB_ROOT PERL_MB_OPT PERL_MM_OPT
# Explicit native compiler exception: use Apple toolchain, not Daruma GCC.
export CC="$(/usr/bin/xcrun --find clang)" CXX="$(/usr/bin/xcrun --find clang++)"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)" PERL="%{daruma_perl}"
test "$(/usr/bin/uname -m)" = arm64
"$CC" --version
"$PERL" -V:version
"$PERL" Configure enable-fips --prefix="%{_prefix}" --openssldir="%{ssl_dir}" --libdir=lib
"$PERL" configdata.pm --dump
%{__make} -j"$(/usr/sbin/sysctl -n hw.logicalcpu)"

%install
export PATH="/opt/daruma.opt/perl/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
# Upstream independent install target, confined to RPM staging. Only the module ships.
%{__make} install_fips DESTDIR="%{buildroot}"
module="%{buildroot}%{_libdir}/ossl-modules/fips.dylib"
test -f "$module"
cmp providers/fips.dylib "$module"
# Generated machine-specific integrity config must never ship in the RPM.
rm "%{buildroot}%{ssl_dir}/fipsmodule.cnf"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 README-FIPS.md "%{buildroot}%{_defaultdocdir}/packages/%{name}/upstream-README-FIPS.md"
/usr/bin/install -m 0644 "%{SOURCE3}" "%{buildroot}%{_defaultdocdir}/packages/%{name}/security-policy.pdf"
/usr/bin/install -m 0644 "%{SOURCE4}" "%{buildroot}%{_defaultdocdir}/packages/%{name}/README.md"
/usr/bin/install -m 0644 LICENSE.txt "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE.txt"

%check
export PATH="/opt/daruma.opt/perl/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH OPENSSL_CONF OPENSSL_MODULES OPENSSL_ENGINES
# Full unmodified upstream FIPS-enabled tests on the official source.
HARNESS_JOBS=4 %{__make} test
module="%{buildroot}%{_libdir}/ossl-modules/fips.dylib"
cmp providers/fips.dylib "$module"
test "$(/usr/bin/lipo -archs "$module")" = arm64
/usr/bin/otool -L "$module"
if /usr/bin/otool -L "$module" | /usr/bin/sed '1d' | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/'; then exit 1; fi
/usr/bin/codesign --verify "$module"
# Generate and use integrity data only in the build-local test directory using
# the installed Daruma OpenSSL CLI. No global OpenSSL configuration change.
fixture="$PWD/daruma-fips-check"
mkdir -m 0700 "$fixture"
%{_bindir}/openssl fipsinstall -pedantic -module "$module" -out "$fixture/fipsmodule.cnf"
%{_bindir}/openssl fipsinstall -verify -module "$module" -in "$fixture/fipsmodule.cnf"
cat > "$fixture/openssl.cnf" <<CONFIG
openssl_conf = openssl_init
.include $fixture/fipsmodule.cnf
[openssl_init]
providers = providers
alg_section = algorithm_sect
[providers]
fips = fips_sect
base = base_sect
[base_sect]
activate = 1
[algorithm_sect]
default_properties = fips=yes
CONFIG
export OPENSSL_CONF="$fixture/openssl.cnf" OPENSSL_MODULES="%{buildroot}%{_libdir}/ossl-modules"
%{_bindir}/openssl list -providers -verbose | tee "$fixture/providers.txt"
/usr/bin/grep -F 'version: 3.5.9' "$fixture/providers.txt"
printf 'abc' | %{_bindir}/openssl dgst -sha256 -propquery 'fips=yes' | /usr/bin/grep -F 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
if printf 'abc' | %{_bindir}/openssl dgst -md5 -propquery 'fips=yes'; then echo 'MD5 unexpectedly available with FIPS properties' >&2; exit 1; fi
unset OPENSSL_CONF OPENSSL_MODULES
# Integrity verification must reject a different file; never alter or load the module.
printf 'non-provider test data\n' > "$fixture/not-a-provider"
if %{_bindir}/openssl fipsinstall -verify -module "$fixture/not-a-provider" -in "$fixture/fipsmodule.cnf"; then echo 'Unexpected integrity verification' >&2; exit 1; fi
cmp providers/fips.dylib "$module"
test ! -e "%{buildroot}%{ssl_dir}/fipsmodule.cnf"

%files
%defattr(-,root,wheel,-)
%{_libdir}/ossl-modules/fips.dylib
%doc %{_defaultdocdir}/packages/%{name}/
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE.txt
