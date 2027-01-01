# SPEC file for ruby
# Daruma — a Nijida Studio project
#
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #440
#   https://github.com/Nijida-Studio/Daruma-Project/issues/440
# Historical bootstrap: https://github.com/Nijida-Studio/Daruma-Project/issues/158

Name:           ruby
Version:        4.1.0
Release:        2
Summary:        Ruby interpreter, standard libraries and JIT compilers
License:        Ruby OR BSD-2-Clause
URL:            https://www.ruby-lang.org/
Source0:        https://cache.ruby-lang.org/pub/ruby/4.1/ruby-%{version}.tar.xz
# Source0 SHA256: 8376efd7f7bc01d7ab3af91da06f84eac2116092a06f1d01123eef4c0aba0236
Source1:        https://rubygems.org/downloads/diff-lcs-1.6.2.gem
# Source1 SHA256: 9ae0d2cba7d4df3075fe8cd8602a8604993efc0dfa934cff568969efb1909962
Source2:        https://rubygems.org/downloads/rspec-support-3.13.8.gem
# Source2 SHA256: e4160030309b7e3e9d9863dfe720a35dfcc577162f5402cd68fc8c5258a0ffd6
Source3:        https://rubygems.org/downloads/rspec-core-3.13.7.gem
# Source3 SHA256: c64ff16d9788119805cbc6a3f4b6d87cc22417c2d25976a3330de136896b5469
Source4:        https://rubygems.org/downloads/rspec-expectations-3.13.6.gem
# Source4 SHA256: bf538ca6d367ff5b0d85a87fdb5c0c6038f2cd1308a0eeba07476caa02d22f35
Source5:        https://rubygems.org/downloads/rspec-mocks-3.13.9.gem
# Source5 SHA256: ea5c7ff3054a6098ca6039aacef80aec69d5a8a3ef80be8fc88337359b672a30
Source6:        https://rubygems.org/downloads/rspec-3.13.2.gem
# Source6 SHA256: 206284a08ad798e61f86d7ca3e376718d52c0bc944626b2349266f239f820587
Source99:       daruma-ruby-dsym.sh
# Source99 SHA256: 7e515692170a76e2d983d78c0d4a05eb07d45fbf5a28f4ddf62fdd700da2134e
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16.2.0
BuildRequires:  drm-rust >= 1.85.0
BuildRequires:  %{__make}
BuildRequires:  %{__tar}
BuildRequires:  %{__xz}
BuildRequires:  drm-coreutils
BuildRequires:  drm-pkgconf
BuildRequires:  drm-gmp-devel
BuildRequires:  drm-libyaml-devel
BuildRequires:  drm-libffi-devel
BuildRequires:  drm-openssl-devel
BuildRequires:  drm-zlib-devel
BuildRequires:  drm-readline-devel
BuildRequires:  drm-ncurses-devel
Provides:       drm-ruby = %{version}-%{release}
Provides:       drm-ruby%{?_isa} = %{version}-%{release}
Obsoletes:      drm-ruby < %{version}-%{release}
Requires:       daruma-base-system
Requires:       daruma-skeleton
Requires:       drm-gmp
Requires:       drm-libyaml
Requires:       drm-libffi
Requires:       drm-openssl
Requires:       drm-zlib
Requires:       drm-readline
Requires:       drm-ncurses

%global app /opt/daruma.opt/ruby
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Ruby for native Apple Silicon, including the standard libraries, RubyGems,
Bundler, YJIT and ZJIT. The interpreter and its language ecosystem occupy
an independent Daruma add-on prefix.

%package devel
Summary:        Ruby headers and development metadata
Requires:       %{name} = %{version}-%{release}
Provides:       drm-ruby-devel = %{version}-%{release}
Provides:       drm-ruby-devel%{?_isa} = %{version}-%{release}
Obsoletes:      drm-ruby-devel < %{version}-%{release}
%description devel
Headers and metadata for native extensions and shared embedding.

%package static-devel
Summary:        Ruby static interpreter library
Requires:       %{name}-devel = %{version}-%{release}
Requires:       drm-gmp-devel
%description static-devel
Static interpreter library for embedding with the optional native link dependencies.

%package doc
Summary:        Ruby manual pages and ri reference documentation
Requires:       %{name} = %{version}-%{release}
%description doc
Upstream manual pages and installed ri reference data.

%package debug
Summary:        Ruby matching debug symbols
Requires:       %{name} = %{version}-%{release}
Provides:       drm-ruby-debug = %{version}-%{release}
Provides:       drm-ruby-debug%{?_isa} = %{version}-%{release}
Obsoletes:      drm-ruby-debug < %{version}-%{release}
AutoReqProv:    no
%description debug
Matching Mach-O debug symbols for the interpreter and native extensions.

%package debugsrc
Summary:        Ruby mapped debug sources
Requires:       %{name}-debug = %{version}-%{release}
AutoReqProv:    no
%description debugsrc
Mapped C and Rust sources for native debugger source lookup.

%prep
echo '8376efd7f7bc01d7ab3af91da06f84eac2116092a06f1d01123eef4c0aba0236  %{SOURCE0}' | /usr/bin/shasum -a 256 -c -
echo '9ae0d2cba7d4df3075fe8cd8602a8604993efc0dfa934cff568969efb1909962  %{SOURCE1}' | /usr/bin/shasum -a 256 -c -
echo 'e4160030309b7e3e9d9863dfe720a35dfcc577162f5402cd68fc8c5258a0ffd6  %{SOURCE2}' | /usr/bin/shasum -a 256 -c -
echo 'c64ff16d9788119805cbc6a3f4b6d87cc22417c2d25976a3330de136896b5469  %{SOURCE3}' | /usr/bin/shasum -a 256 -c -
echo 'bf538ca6d367ff5b0d85a87fdb5c0c6038f2cd1308a0eeba07476caa02d22f35  %{SOURCE4}' | /usr/bin/shasum -a 256 -c -
echo 'ea5c7ff3054a6098ca6039aacef80aec69d5a8a3ef80be8fc88337359b672a30  %{SOURCE5}' | /usr/bin/shasum -a 256 -c -
echo '206284a08ad798e61f86d7ca3e376718d52c0bc944626b2349266f239f820587  %{SOURCE6}' | /usr/bin/shasum -a 256 -c -
echo '7e515692170a76e2d983d78c0d4a05eb07d45fbf5a28f4ddf62fdd700da2134e  %{SOURCE99}' | /usr/bin/shasum -a 256 -c -
%setup -q -n ruby-%{version}

%build
%{daruma_compilers}
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG=/usr/local/bin/pkg-config PKG_CONFIG_LIBDIR=/usr/local/lib/pkgconfig:/usr/local/share/pkgconfig
export RUSTC=/usr/local/bin/rustc CARGO=/usr/local/bin/cargo CARGO_NET_OFFLINE=true
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp" CARGO_HOME="$PWD/daruma-test-home/cargo"
mkdir -p "$HOME" "$TMPDIR"
export CPPFLAGS='-I/usr/local/include'
export CFLAGS="-O2 -g -gdwarf-4 -arch arm64 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source"
export LDFLAGS='-arch arm64 -L/usr/local/lib'
export rustc_flags="--remap-path-prefix=$PWD=%{debug_path}/source"
./configure --prefix=%{app} --enable-shared --enable-install-static-library \
  --enable-yjit --enable-zjit --without-baseruby --with-gmp-dir=/usr/local \
  --with-openssl-dir=/usr/local --with-libyaml-dir=/usr/local --with-libffi-dir=/usr/local \
  --with-readline-dir=/usr/local --with-zlib-dir=/usr/local --with-opt-dir=/usr/local
%{__make} -j2

%install
%{daruma_compilers}
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp" CARGO_HOME="$PWD/daruma-test-home/cargo" CARGO_NET_OFFLINE=true
%{__make} install DESTDIR="%{buildroot}"
root="%{buildroot}%{app}"
install -d "%{buildroot}%{_bindir}" "%{buildroot}%{_defaultlicensedir}/%{name}"
install -m644 COPYING COPYING.ja LEGAL "%{buildroot}%{_defaultlicensedir}/%{name}/"
# Only expose public tools with RPM-owned links, never replace host binaries during build.
for name in ruby gem bundle bundler irb rake rdoc ri rbs typeprof; do
  test -x "$root/bin/$name"
  ln -s "%{app}/bin/$name" "%{buildroot}%{_bindir}/$name"
done
# Native embedding metadata must find the interpreter outside /usr/local.
# Keep the ordinary ruby-4.1 metadata shared; the optional static-devel RPM
# owns its own metadata using the upstream static interpreter link variables.
pc="$root/lib/pkgconfig/ruby-4.1.pc"
test -f "$pc"
test "$(grep -c '^Libs:' "$pc")" = 1
sed -i -e 's/^Libs: /Libs: -L${libdir} /' "$pc"
sed -e 's/^Name: Ruby$/Name: Ruby static/' \
    -e 's/^Description: Object Oriented Script Language$/Description: Ruby static interpreter embedding/' \
    -e '/^Libs:/s/${LIBRUBYARG_SHARED}/${LIBRUBYARG_STATIC}/' \
    "$pc" > "$root/lib/pkgconfig/ruby-static-4.1.pc"
grep -F 'Libs: -L${libdir}' "$pc"
grep -F '${LIBRUBYARG_STATIC}' "$root/lib/pkgconfig/ruby-static-4.1.pc"
# Keep local build-only source mapping out of the installed extension toolchain.
find "$root/lib" -name rbconfig.rb -type f -print | while IFS= read -r cfg; do
  sed -i -e "s| -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source||g" -e "s| -fdebug-prefix-map=$PWD=%{debug_path}/source||g" -e "s|--remap-path-prefix=$PWD=%{debug_path}/source||g" "$cfg"
  if grep -F "$PWD" "$cfg"; then exit 1; fi
done
# Preserve installed gem payload and gemspecs; cache archives are redundant
# upstream source copies, never user-installed gem state.
cache="$root/lib/ruby/gems/4.1.0/cache"
test -d "$cache"
find "$cache" -maxdepth 1 -type f -name '*.gem' -print > daruma-bundled-gem-archives.log
test "$(wc -l < daruma-bundled-gem-archives.log | tr -d ' ')" = 39
while IFS= read -r archive; do
  test -f "$archive"
  rm "$archive"
done < daruma-bundled-gem-archives.log
test -z "$(find "$cache" -mindepth 1 -maxdepth 1 -print)"
/bin/sh "%{SOURCE99}" "%{buildroot}" "%{app}" "%{debug_path}"

%check
%{daruma_compilers}
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp" CARGO_HOME="$PWD/daruma-test-home/cargo" CARGO_NET_OFFLINE=true
# The general suite runs with a private HOME. The original username test
# compares ENV["HOME"] with the OS Directory Services lookup for ENV["USER"].
# Run that one unchanged test separately with the real account home, while
# keeping all Gem, configuration and temporary paths private.
# The upstream check target includes bootstrap, tool, test-all, RubySpec,
# and syntax-suggest. The method filter is only supported by test-all.
%{__make} test test-tool TESTOPTS=-j2
%{__make} test-all TESTOPTS='-j2 -n !/test_expand_path_for_existent_username/'
(
  export USER="$(/usr/bin/id -un)"
  export HOME="$(/usr/bin/dscl /Search -read "/Users/$USER" NFSHomeDirectory | sed 's/^NFSHomeDirectory: //')"
  test -d "$HOME"
  export GEM_HOME="$PWD/daruma-test-home/gems" GEM_PATH="$PWD/daruma-test-home/gems" XDG_CONFIG_HOME="$PWD/daruma-test-home/config"
  %{__make} test-all TESTS='test/ruby/test_file_exhaustive.rb' TESTOPTS='-n /test_expand_path_for_existent_username/' > daruma-username-test.log 2>&1 || { cat daruma-username-test.log; exit 1; }
  cat daruma-username-test.log
  grep -E '^1 tests?, [1-9][0-9]* assertions?, 0 failures, 0 errors, 0 skips' daruma-username-test.log
)
# Darwin RubySpec path-encoding cases depend on a UTF-8 filesystem locale.
# Keep all original expectations and use the native, available UTF-8 locale.
LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8 %{__make} test-spec
# Upstream syntax-suggest prepare ordinarily downloads RSpec 3. Instead,
# materialize its complete verified, pinned gem closure offline after staging
# the package, and use the original syntax-suggest test target unchanged.
(
  export GEM_HOME="$PWD/.bundle" GEM_PATH="$PWD/.bundle"
  for gem in %{SOURCE1} %{SOURCE2} %{SOURCE3} %{SOURCE4} %{SOURCE5} %{SOURCE6}; do
    ./miniruby -I./lib -I. -I.ext/common ./tool/runruby.rb --extout=.ext -- bin/gem install --local --no-document --ignore-dependencies --install-dir .bundle "$gem"
  done
  ./miniruby -I./lib -I. -I.ext/common ./tool/runruby.rb --extout=.ext -- -rrubygems -e 'gem "rspec", "3.13.2"; require "rspec"; require "rspec/expectations"; require "rspec/mocks"; puts Gem.loaded_specs.values.select{|g|g.name.start_with?("rspec", "diff-lcs")}.map(&:full_name).sort'
  LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8 %{__make} test-syntax-suggest PREPARE_SYNTAX_SUGGEST=
)
%{__make} test-all TESTS='test/ruby/test_yjit.rb test/ruby/test_zjit_cli.rb' TESTOPTS=-j2

# Test raw pkgconf output in an out-of-prefix consumer, using the staged
# prefix rather than the installed predecessor. Shared and static selectors
# are separate; an archive-linked interpreter still uses Darwin system libs.
(
  root="%{buildroot}%{app}"
  probe="$PWD/daruma-pkgconf-consumer"
  mkdir -p "$probe"
  cd "$probe"
  cat > embed.c <<'DARUMA_RUBY_EMBED'
#include <ruby.h>
int main(int argc, char **argv) {
  ruby_sysinit(&argc, &argv);
  RUBY_INIT_STACK;
  ruby_init();
  int state = 0;
  VALUE value = rb_eval_string_protect("6*7", &state);
  int ok = !state && NUM2INT(value) == 42;
  ruby_cleanup(state);
  return !ok;
}
DARUMA_RUBY_EMBED
  export PKG_CONFIG_PATH="$root/lib/pkgconfig"
  export PKG_CONFIG_LIBDIR="$root/lib/pkgconfig"
  export DYLD_LIBRARY_PATH="$root/lib"
  archlib="$(find "$root/lib/ruby/4.1.0" -maxdepth 1 -type d -name 'arm64-darwin*' -print)"
  test -n "$archlib"
  export RUBYLIB="$root/lib/ruby/4.1.0:$archlib"
  shared_flags="$(/usr/local/bin/pkg-config --define-variable=prefix="$root" --cflags --libs ruby-4.1)"
  static_flags="$(/usr/local/bin/pkg-config --define-variable=prefix="$root" --static --cflags --libs ruby-static-4.1)"
  printf 'Daruma Ruby shared pkgconf flags: %%s\n' "$shared_flags"
  printf 'Daruma Ruby static pkgconf flags: %%s\n' "$static_flags"
  "$CC" embed.c $shared_flags -o embed-shared
  "$CC" embed.c $static_flags -o embed-static
  /usr/bin/otool -L embed-shared | grep -F '%{app}/lib/libruby.4.1.dylib'
  if /usr/bin/otool -L embed-static | grep -F libruby.4.1.dylib; then exit 1; fi
  ./embed-shared
  ./embed-static
  echo 'Daruma Ruby raw shared/static pkgconf embedding checks passed'
)

%files
%defattr(-,root,wheel,-)
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING
%license %{_defaultlicensedir}/%{name}/COPYING.ja
%license %{_defaultlicensedir}/%{name}/LEGAL
%{_bindir}/ruby
%{_bindir}/gem
%{_bindir}/bundle
%{_bindir}/bundler
%{_bindir}/irb
%{_bindir}/rake
%{_bindir}/rdoc
%{_bindir}/ri
%{_bindir}/rbs
%{_bindir}/typeprof
%dir %{app}
%dir %{app}/bin
%{app}/bin/bundle
%{app}/bin/bundler
%{app}/bin/erb
%{app}/bin/gem
%{app}/bin/irb
%{app}/bin/minitest
%{app}/bin/racc
%{app}/bin/rake
%{app}/bin/rbs
%{app}/bin/rdbg
%{app}/bin/rdoc
%{app}/bin/ri
%{app}/bin/ruby
%{app}/bin/syntax_suggest
%{app}/bin/test-unit
%{app}/bin/typeprof
%dir %{app}/lib
%{app}/lib/libruby.4.1.dylib
%{app}/lib/libruby.dylib
%dir %{app}/lib/ruby
# Intentionally reviewed private Ruby standard library and architecture subtree.
%{app}/lib/ruby/4.1.0/
%dir %{app}/lib/ruby/gems
%dir %{app}/lib/ruby/gems/4.1.0
%dir %{app}/lib/ruby/gems/4.1.0/build_info
%dir %{app}/lib/ruby/gems/4.1.0/cache
%dir %{app}/lib/ruby/gems/4.1.0/doc
%dir %{app}/lib/ruby/gems/4.1.0/extensions
%{app}/lib/ruby/gems/4.1.0/extensions/*
%dir %{app}/lib/ruby/gems/4.1.0/gems
# Bundled gems are an intentional runtime tree; Ruby owns common directories.
%{app}/lib/ruby/gems/4.1.0/gems/*
%dir %{app}/lib/ruby/gems/4.1.0/plugins
%{app}/lib/ruby/gems/4.1.0/plugins/rdoc_plugin.rb
%dir %{app}/lib/ruby/gems/4.1.0/specifications
%{app}/lib/ruby/gems/4.1.0/specifications/*.gemspec
%{app}/lib/ruby/gems/4.1.0/specifications/default/
%dir %{app}/lib/ruby/site_ruby
%dir %{app}/lib/ruby/site_ruby/4.1.0
%dir %{app}/lib/ruby/site_ruby/4.1.0/*
%dir %{app}/lib/ruby/vendor_ruby
%dir %{app}/lib/ruby/vendor_ruby/4.1.0
%dir %{app}/lib/ruby/vendor_ruby/4.1.0/*
%dir %{app}/share
%dir %{app}/share/doc
%dir %{app}/share/doc/ruby

%files devel
%defattr(-,root,wheel,-)
%{app}/include/
%dir %{app}/lib/pkgconfig
%{app}/lib/pkgconfig/ruby-4.1.pc

%files static-devel
%defattr(-,root,wheel,-)
%{app}/lib/libruby.4.1-static.a
%{app}/lib/pkgconfig/ruby-static-4.1.pc

%files doc
%defattr(-,root,wheel,-)
%dir %{app}/share/man
%dir %{app}/share/man/man1
%{app}/share/man/man1/erb.1.gz
%{app}/share/man/man1/ruby.1.gz
%dir %{app}/share/ri
%dir %{app}/share/ri/4.1.0
%{app}/share/ri/4.1.0/system/

%files debug
%defattr(-,root,wheel,-)
%dir %{debug_path}
%{debug_path}/symbols/

%files debugsrc
%defattr(-,root,wheel,-)
%{debug_path}/source/
