# SPEC file for drm-libyaml
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #239
# https://github.com/Nijida-Studio/Daruma-Project/issues/239

%global suite_code 67365dd2af265f17ba6ee0832c1411e4fd80ac0b
%global suite_data a12ee724ceb4ca16d592f674b07a5e77364fb6fe
Name:           drm-libyaml
Version:        0.2.7
Release:        1
Summary:        Native LibYAML C parser and emitter library
License:        MIT
URL:            https://github.com/yaml/libyaml
Source0:        https://github.com/yaml/libyaml/releases/download/%{version}/yaml-%{version}.tar.gz
# Official release asset digest (GitHub release API): 0c39256b8be0fc689f5c7bfdea1bc9f3fb1fd648468fd3cc6fd375e09ffb6f13
# Upstream CI runs make test-all against this pinned test-code/data combination.
# run-test-suite/conf/pin.tsv at cc9cb7b587cc152c7510c0f69b575330e4e4ff39
# selects code commit 67365dd2... and data-2020-02-11 (a12ee724...).
Source1:        https://codeload.github.com/yaml/libyaml/tar.gz/%{suite_code}#/libyaml-test-code-%{suite_code}.tar.gz
Source2:        https://codeload.github.com/yaml/yaml-test-suite/tar.gz/%{suite_data}#/libyaml-test-data-%{suite_data}.tar.gz
Source99:       daruma-dsym.sh

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-libtool
BuildRequires:  drm-bash
BuildRequires:  drm-perl
BuildRequires:  drm-coreutils
BuildRequires:  drm-diffutils
BuildRequires:  drm-grep
BuildRequires:  drm-sed
BuildRequires:  drm-pkgconf
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}
Provides:       libyaml = %{version}-%{release}

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native YAML parser and emitter library for macOS on Apple Silicon.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}

%description devel
Public C header, static library, shared-library link and pkg-config data.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
printf '%%s  %%s\n' 0c39256b8be0fc689f5c7bfdea1bc9f3fb1fd648468fd3cc6fd375e09ffb6f13 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 4c116d02a102087a8883d91c464d9aed162f895dcbb5ae18d17958b08c05ab44 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' b4a6a1d3cd23ea7f4efbd8ee83a9b56c8ff608048e4da2c690b31b01c11794a3 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e '%{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n yaml-%{version}
# Stage exact upstream-pinned data and test code; no Git lookup/network in build.
mkdir -p tests/run-test-suite/test tests/run-test-suite/data
%{__tar} --strip-components=1 -xf '%{SOURCE1}' -C tests/run-test-suite/test
%{__tar} --strip-components=1 -xf '%{SOURCE2}' -C tests/run-test-suite/data
# The original external harness uses a fixed /tmp/test.out. Keep its exact
# comparisons and expected fixtures but isolate this scratch path for DBS.
for script in tests/run-test-suite/test/libyaml-parser.t tests/run-test-suite/test/libyaml-emitter.t tests/run-test-suite/test/libyaml-parser-error.t; do
    /usr/bin/sed -i '' 's|/tmp/test.out|"$DARUMA_YAML_TEST_OUTPUT"|g' "$script"
done

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64"
export LDFLAGS="-arch arm64"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"
./configure --prefix="%{_prefix}" --libdir="%{_libdir}" --includedir="%{_includedir}" --enable-shared --enable-static
%{__make} -j2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} install DESTDIR="%{buildroot}"
rm -f "%{buildroot}%{_libdir}/libyaml.la"
/usr/bin/install -d "%{buildroot}%{_defaultdocdir}/packages/%{name}" "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 ReadMe.md Changes "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 License "%{buildroot}%{_defaultlicensedir}/%{name}/"
/bin/sh '%{SOURCE99}' "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{daruma_compilers}
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
%{__make} -j2 check
cat tests/test-suite.log
# The upstream make test-all target invokes prove -lv test after preparing
# its git worktrees. Inputs are authenticated and staged above instead.
export DARUMA_YAML_TEST_OUTPUT="$PWD/tests/run-test-suite/test.out"
(cd tests/run-test-suite; %{_bindir}/prove -lv test)

# Validate the actual staged shared/static artifacts and pkg-config interface.
for binary in "%{buildroot}%{_libdir}/"libyaml*.dylib; do
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    /usr/bin/otool -L "$binary"
    if /usr/bin/otool -L "$binary" | /usr/bin/sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
done
test "$(/usr/bin/lipo -archs "%{buildroot}%{_libdir}/libyaml.a")" = arm64
export PKG_CONFIG_LIBDIR="%{buildroot}%{_libdir}/pkgconfig"
export PKG_CONFIG_SYSROOT_DIR="%{buildroot}"
test "$(%{_bindir}/pkgconf --modversion yaml-0.1)" = '%{version}'
cat > daruma-yaml-check.c <<'C'
#include <assert.h>
#include <string.h>
#include <yaml.h>
int main(void) {
  static const unsigned char input[] = "label: Daruma\nitems: [1, 2]\n";
  yaml_parser_t parser;
  yaml_emitter_t emitter;
  yaml_document_t document;
  unsigned char output[1024];
  size_t written = 0;
  assert(strcmp(yaml_get_version_string(), "0.2.7") == 0);
  assert(yaml_parser_initialize(&parser));
  yaml_parser_set_input_string(&parser, input, sizeof(input)-1);
  assert(yaml_parser_load(&parser, &document));
  assert(yaml_document_get_root_node(&document)->type == YAML_MAPPING_NODE);
  yaml_parser_delete(&parser);
  assert(yaml_emitter_initialize(&emitter));
  yaml_emitter_set_output_string(&emitter, output, sizeof(output), &written);
  assert(yaml_emitter_dump(&emitter, &document));
  assert(yaml_emitter_close(&emitter));
  yaml_emitter_delete(&emitter);
  assert(written > 0);
  assert(yaml_parser_initialize(&parser));
  yaml_parser_set_input_string(&parser, output, written);
  assert(yaml_parser_load(&parser, &document));
  assert(yaml_document_get_root_node(&document)->type == YAML_MAPPING_NODE);
  yaml_document_delete(&document);
  yaml_parser_delete(&parser);
  return 0;
}
C
$CC $(%{_bindir}/pkgconf --cflags yaml-0.1) daruma-yaml-check.c $(%{_bindir}/pkgconf --libs yaml-0.1) -o daruma-yaml-check
/usr/bin/otool -L daruma-yaml-check | grep -F '%{_libdir}/libyaml-'
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-yaml-check
$CC $(%{_bindir}/pkgconf --cflags yaml-0.1) daruma-yaml-check.c "%{buildroot}%{_libdir}/libyaml.a" -o daruma-yaml-check-static
./daruma-yaml-check-static

%files
%defattr(-,root,wheel,-)
%{_libdir}/libyaml-*.dylib
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/ReadMe.md
%doc %{_defaultdocdir}/packages/%{name}/Changes
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/License

%files devel
%defattr(-,root,wheel,-)
%{_includedir}/yaml.h
%{_libdir}/libyaml.dylib
%{_libdir}/libyaml.a
%{_libdir}/pkgconfig/yaml-0.1.pc

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
