# SPEC file for ruby-minitest
# Daruma — a Nijida Studio project
# Copyright (c) 2027 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
#
# -----------------------------------------------------------------------------
# ODTS Project Information:
# ODTS Package Epic: #468
#   https://github.com/Nijida-Studio/Daruma-Project/issues/468
# ODTS Item: #469
#   https://github.com/Nijida-Studio/Daruma-Project/issues/469
# ODTS Native build Work: #471
#   https://github.com/Nijida-Studio/Daruma-Project/issues/471
%global ruby /opt/daruma.opt/ruby/bin/ruby
%global ruby_gem /opt/daruma.opt/ruby/bin/gem
%global gemdir /opt/daruma.opt/ruby/lib/ruby/gems/4.1.0
Name:           ruby-minitest
Version:        5.26.2
Release:        1
%global gemroot %{gemdir}/gems/minitest-%{version}
Summary:        Ruby Minitest 5 testing framework with native Ruby coexistence
License:        MIT
URL:            https://github.com/minitest/minitest
# Official v5.26.2 tag, unsigned commit 25f78c0b6a8d5350320acaf328c6a37aea82d774.
Source0:        https://github.com/minitest/minitest/archive/refs/tags/v%{version}.tar.gz#/minitest-%{version}.tar.gz
# SHA256: fb59701c4c4cb78cb219dc14b7c04434eba4284710c329dd557cc6ebeed11b22
Source1:        https://rubygems.org/gems/minitest-%{version}.gem
# SHA256 (published RubyGems API): f021118a6185b9ba9f5af71f2ba103ad770c75afde9f2ab8da512677c550cde3
BuildArch:      noarch
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  ruby >= 4.1.0
BuildRequires:  ruby < 4.2
BuildRequires:  rubygem(hoe) >= 4.3
BuildRequires:  rubygem(hoe) < 5
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
# Rake13 and RubyGems/Bundler bundled in the native Ruby RPM. Published gem
# development metadata includes RDoc >=4,<7 for the docs profile. Original CI
# installs only Hoe, then rake test and rake test:isolated; neither invokes
# RDoc documentation tasks. Retain the original metadata, no fabricated
# RDoc provider or false assertion that installed RDoc8 satisfies the range.
Requires:       daruma-skeleton
Requires:       ruby >= 4.1.0
Requires:       ruby < 4.2
Provides:       rubygem(minitest) = %{version}

%description
Minitest 5.26.2 provides assertions, unit and specification tests, mocks,
benchmarking and Rake/Hoe test integration. This version supports software
that explicitly depends on the Minitest 5 series. It coexists with the
Minitest 6 supplied by native Ruby 4.1; the native default and its executable
are not replaced. Select the required version with a Bundler-resolved
Gemfile or an isolated gem environment. The main RPM provides the library,
installed gem specification and license-bearing original README.

%package doc
Summary:        Minitest 5 release history and design rationale
Requires:       %{name} = %{version}-%{release}

%description doc
The original Minitest release history and design rationale.

%prep
printf '%%s  %%s\n' fb59701c4c4cb78cb219dc14b7c04434eba4284710c329dd557cc6ebeed11b22 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' f021118a6185b9ba9f5af71f2ba103ad770c75afde9f2ab8da512677c550cde3 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
%setup -q -n minitest-%{version}
%{ruby} -rfileutils -rrubygems/package -rtmpdir -e '
  g=Gem::Package.new(ARGV[0]);s=g.spec
  abort unless s.name=="minitest" && s.version.to_s==ARGV[1] && s.platform=="ruby" && s.runtime_dependencies.empty? && s.executables.empty?
  abort unless s.development_dependencies.map{|d|[d.name,d.requirement.to_s]}.sort==[["hoe","~> 4.3"],["rdoc",">= 4.0, < 7"]] && s.files.size==32
  Dir.mktmpdir("minitest-verify", Dir.pwd) do |d|
    g.extract_files(d)
    abort unless s.files.all?{|f|File.file?(f)&&File.binread(f)==File.binread(File.join(d,f))}
  end
  puts "All 32 published files byte-identical to source tag"
' '%{SOURCE1}' '%{version}'

%build
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE
%{ruby} -Ilib -e 'require "minitest";abort unless Minitest::VERSION=="%{version}" && $LOADED_FEATURES.include?(File.expand_path("lib/minitest.rb"));puts Minitest::VERSION'

%install
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/daruma-home" TMPDIR="$PWD/daruma-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{ruby} -rrubygems -e 'abort unless Gem.default_dir==ARGV[0]; puts Gem::Specification.find_by_name("minitest","= 6.1.0").full_name' '%{gemdir}'
install -d '%{buildroot}%{gemdir}' '%{buildroot}%{_defaultlicensedir}/%{name}' '%{buildroot}%{_defaultdocdir}/packages/%{name}'
GEM_HOME='%{buildroot}%{gemdir}' GEM_PATH='%{buildroot}%{gemdir}' %{ruby} -rrubygems -e 'abort unless Gem.dir==ARGV[0]' '%{buildroot}%{gemdir}'
GEM_HOME='%{buildroot}%{gemdir}' GEM_PATH='%{buildroot}%{gemdir}' %{ruby} %{ruby_gem} install --local --no-document --no-user-install '%{SOURCE1}'
root='%{buildroot}%{gemroot}'
test -f '%{buildroot}%{gemdir}/specifications/minitest-%{version}.gemspec'
cache='%{buildroot}%{gemdir}/cache/minitest-%{version}.gem'
test -f "$cache"
/bin/rm -- "$cache"
test ! -e "$cache"
# Original README carries the MIT license; history and rationale are optional.
install -m0644 "$root/README.rdoc" '%{buildroot}%{_defaultlicensedir}/%{name}/README.rdoc'
for f in History.rdoc design_rationale.rb; do install -m0644 "$root/$f" '%{buildroot}%{_defaultdocdir}/packages/%{name}/'; done
/bin/rm -- "$root/.autotest" "$root/History.rdoc" "$root/Manifest.txt" "$root/README.rdoc" "$root/Rakefile" "$root/design_rationale.rb"
/bin/rm -r -- "$root/test"
test "$(find "$root/lib" -type f | wc -l | tr -d '[:space:]')" = 18

%check
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
export HOME="$PWD/daruma-home" TMPDIR="$PWD/daruma-tmp" LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
unset N X A TESTOPTS FILTER STUB6 MT_NO_PLUGINS MT_CPU MT_LIB_EXTRAS
# Private authentic source-equivalent gem install: the official gem contains
# all 32 exact source files including all tests, with no different code.
# Gem.find_files searches other installed versions' plugins even after
# explicit activation. Restrict only this test GEM_PATH to the candidate
# and links to genuine installed native providers, without changing the
# host library, touching the original tests, or suppressing plugin loading.
testhome="$PWD/daruma-test-gems"
mkdir "$testhome"
GEM_HOME="$testhome" GEM_PATH="$testhome" %{ruby} -rrubygems -e 'abort unless Gem.dir==ARGV[0]' "$testhome"
GEM_HOME="$testhome" GEM_PATH="$testhome" %{ruby} %{ruby_gem} install --local --no-document --no-user-install '%{SOURCE1}'
for g in rake-13.4.2 hoe-4.7.2 rdoc-8.2.0; do
  test -d "%{gemdir}/gems/$g" && test -f "%{gemdir}/specifications/$g.gemspec"
  /bin/ln -s "%{gemdir}/gems/$g" "$testhome/gems/$g"
  /bin/ln -s "%{gemdir}/specifications/$g.gemspec" "$testhome/specifications/$g.gemspec"
done
cat > "$PWD/activate-minitest5.rb" <<'RUBY'
require 'rubygems'
gem 'minitest', '= 5.26.2'
spec = Gem.loaded_specs.fetch('minitest')
expected = ENV.fetch('DARUMA_MINITEST5_SOURCE')
abort 'wrong Minitest gem activation' unless spec.version.to_s == '5.26.2' && File.realpath(spec.full_gem_path) == File.realpath(expected)
at_exit do
  wrong = $LOADED_FEATURES.select { |f| f.include?('/gems/minitest-') && !f.start_with?(expected + '/') }
  abort 'unexpected other Minitest source loaded' unless wrong.empty?
end
RUBY
(
  export GEM_HOME="$testhome" GEM_PATH="$testhome" DARUMA_MINITEST5_SOURCE="$testhome/gems/minitest-%{version}" RUBYOPT="-r$PWD/activate-minitest5.rb"
  cd "$DARUMA_MINITEST5_SOURCE"
  %{ruby} -e 'require "hoe";require "minitest";abort unless Hoe::VERSION=="4.7.2" && Minitest::VERSION=="%{version}" && Gem::Specification.find_all_by_name("minitest").map(&:full_name)==["minitest-%{version}"]; puts Gem.loaded_specs.fetch("hoe").full_name;puts Minitest::VERSION;puts Gem.find_files("minitest/*_plugin.rb"); puts $LOADED_FEATURES.grep(%%r{/hoe\.rb$|/minitest\.rb$})'
  /opt/daruma.opt/ruby/bin/rake test:cmd
  /opt/daruma.opt/ruby/bin/rake test A=-v > "$TMPDIR/daruma-minitest-test.log" 2>&1 || { cat "$TMPDIR/daruma-minitest-test.log"; exit 1; }
  cat "$TMPDIR/daruma-minitest-test.log"
  # Refuse the misleading exit-zero 0-run result if the actual tests vanished.
  grep -E '^456 runs, 1317 assertions, 0 failures, 0 errors, 10 skips' "$TMPDIR/daruma-minitest-test.log"
  test "$(grep -c '^not yet$' "$TMPDIR/daruma-minitest-test.log")" = 10
  /opt/daruma.opt/ruby/bin/rake test:isolated > "$TMPDIR/daruma-minitest-isolated.log" 2>&1 || { cat "$TMPDIR/daruma-minitest-isolated.log"; exit 1; }
  cat "$TMPDIR/daruma-minitest-isolated.log"
  ! grep -F '# Bad tests:' "$TMPDIR/daruma-minitest-isolated.log"
  for f in assertions benchmark mock reporter spec test test_task; do grep -F "test/minitest/test_minitest_$f.rb" "$TMPDIR/daruma-minitest-isolated.log"; done
)
# Actual future consumer profile: both versions visible, native default 6
# remains, explicit selection and a locally locked Bundler 5.x suite works
# without loading the other installed version's plugins.
(
  export GEM_HOME='%{buildroot}%{gemdir}' GEM_PATH='%{buildroot}%{gemdir}:%{gemdir}'
  cd "$TMPDIR"
  %{ruby} -rrubygems -e 'abort unless Gem::Specification.find_all_by_name("minitest").map(&:full_name).sort==["minitest-5.26.2","minitest-6.1.0"]; require "minitest";abort unless Minitest::VERSION=="6.1.0";puts "native unpinned default 6.1.0 PASS"'
  %{ruby} -rrubygems -e 'gem "minitest","=5.26.2";require "minitest";abort unless Minitest::VERSION=="5.26.2" && Gem.loaded_specs.fetch("minitest").full_gem_path.start_with?(ARGV[0]);puts "explicit 5.26.2 activation PASS"' '%{buildroot}%{gemroot}'
  printf 'source "https://rubygems.org"\ngem "minitest", "=5.26.2"\n' > Gemfile
  /opt/daruma.opt/ruby/bin/bundle lock --local
  /opt/daruma.opt/ruby/bin/bundle exec ruby -e 'require "minitest/autorun"; abort unless Minitest::VERSION=="5.26.2";puts Gem.find_files("minitest/*_plugin.rb");class DarumaMinitestCoexist < Minitest::Test;def test_exact;assert_equal "5.26.2", Minitest::VERSION;end;end;at_exit{abort "contaminated" if $LOADED_FEATURES.any?{|f|f.include?("/minitest-6.1.0/")}}'
)

%files
%defattr(-,root,wheel,-)
%dir %{gemroot}
%dir %{gemroot}/lib
%dir %{gemroot}/lib/hoe
%dir %{gemroot}/lib/minitest
%{gemroot}/lib/hoe/minitest.rb
%{gemroot}/lib/minitest.rb
%{gemroot}/lib/minitest/assertions.rb
%{gemroot}/lib/minitest/autorun.rb
%{gemroot}/lib/minitest/benchmark.rb
%{gemroot}/lib/minitest/compress.rb
%{gemroot}/lib/minitest/error_on_warning.rb
%{gemroot}/lib/minitest/expectations.rb
%{gemroot}/lib/minitest/hell.rb
%{gemroot}/lib/minitest/manual_plugins.rb
%{gemroot}/lib/minitest/mock.rb
%{gemroot}/lib/minitest/parallel.rb
%{gemroot}/lib/minitest/pride.rb
%{gemroot}/lib/minitest/pride_plugin.rb
%{gemroot}/lib/minitest/spec.rb
%{gemroot}/lib/minitest/test.rb
%{gemroot}/lib/minitest/test_task.rb
%{gemroot}/lib/minitest/unit.rb
%{gemdir}/specifications/minitest-%{version}.gemspec
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/README.rdoc

%files doc
%defattr(-,root,wheel,-)
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/History.rdoc
%doc %{_defaultdocdir}/packages/%{name}/design_rationale.rb
