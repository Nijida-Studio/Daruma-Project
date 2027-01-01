# SPEC file for ruby-hoe
# Daruma — a Nijida Studio project
# Copyright (c) 2027 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
#
# -----------------------------------------------------------------------------
# ODTS Project Information:
# ODTS Package Epic: #461
#   https://github.com/Nijida-Studio/Daruma-Project/issues/461
# ODTS Item: #462
#   https://github.com/Nijida-Studio/Daruma-Project/issues/462
# ODTS Native build Work: #464
#   https://github.com/Nijida-Studio/Daruma-Project/issues/464
%global ruby /opt/daruma.opt/ruby/bin/ruby
%global ruby_gem /opt/daruma.opt/ruby/bin/gem
%global gemdir /opt/daruma.opt/ruby/lib/ruby/gems/4.1.0
Name:           ruby-hoe
Version:        4.7.2
Release:        1
%global gemroot %{gemdir}/gems/hoe-%{version}
Summary:        Ruby project Rake and RubyGems helper with project templates
License:        MIT
URL:            https://github.com/seattlerb/hoe
# Official v4.7.2 tag, unsigned commit 0a9d41bc67c2f417454e96728d55e4ab0e258de5.
Source0:        https://github.com/seattlerb/hoe/archive/refs/tags/v%{version}.tar.gz#/hoe-%{version}.tar.gz
# SHA256: d58190f881d5cf820c4a7413e2beec291603d0bbe4cc9b70999848f9c6f855af
Source1:        https://rubygems.org/gems/hoe-%{version}.gem
# SHA256 (published RubyGems API): 769e0d31d2fff860388404b78c118ef154b63d164e008c65e3d625f9522bdbae
BuildArch:      noarch
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  ruby >= 4.1.0
BuildRequires:  ruby < 4.2
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
# Rake ~> 13, Minitest (including minitest/test_task), RDoc 7..<9 and
# Bundler are actual native Ruby bundled providers, verified below.
# SimpleCov is an optional separate coverage task, not the original CI tests.
Requires:       daruma-skeleton
Requires:       ruby >= 4.1.0
Requires:       ruby < 4.2
Provides:       rubygem(hoe) = %{version}

%description
Hoe is a pure Ruby helper for Rake and RubyGems project build, test and
packaging tasks. It supplies the library, installed gem specification,
upstream sow executable and native wrapper, complete project templates and
license-bearing original README. The upstream gem's runtime requirement is
Rake ~> 13, provided by Daruma Ruby 4.1. Additional documentation is optional.
English is the source language; no separate translations are supplied.

%package doc
Summary:        Hoe project manual and change history
Requires:       %{name} = %{version}-%{release}

%description doc
The original Hoe PDF manual and release history. The upstream MIT license
is embedded in the original README supplied by the main RPM.

%prep
printf '%%s  %%s\n' d58190f881d5cf820c4a7413e2beec291603d0bbe4cc9b70999848f9c6f855af '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 769e0d31d2fff860388404b78c118ef154b63d164e008c65e3d625f9522bdbae '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
%setup -q -n hoe-%{version}
%{ruby} -rfileutils -rrubygems/package -rtmpdir -e '
  g=Gem::Package.new(ARGV[0]);s=g.spec
  abort unless s.name=="hoe" && s.version.to_s==ARGV[1] && s.platform=="ruby" && s.executables==["sow"]
  abort unless s.runtime_dependencies.map(&:name)==["rake"] && s.runtime_dependencies.first.requirement.to_s=="~> 13.0" && s.files.size==39
  Dir.mktmpdir("hoe-verify", Dir.pwd) do |d|
    g.extract_files(d)
    abort unless s.files.all?{|f|File.file?(f)&&File.binread(f)==File.binread(File.join(d,f))}
  end
  puts "All 39 published gem files byte-identical to source tag"
' '%{SOURCE1}' '%{version}'

%build
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE
%{ruby} -Ilib -rhoe -e 'abort unless Hoe::VERSION=="%{version}"; puts Hoe::VERSION'

%install
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/daruma-home" TMPDIR="$PWD/daruma-tmp"
mkdir -p "$HOME" "$TMPDIR"
%{ruby} -rrubygems -e 'abort unless Gem.default_dir==ARGV[0]; s=Gem::Specification.find_by_name("rake","~> 13.0"); puts s.full_name' '%{gemdir}'
install -d '%{buildroot}%{gemdir}' '%{buildroot}%{_bindir}' '%{buildroot}%{_defaultlicensedir}/%{name}' '%{buildroot}%{_defaultdocdir}/packages/%{name}'
# Guard private GEM_HOME; explicit --install-dir would ignore installed
# native dependency providers. Normal dependency checks remain enabled.
GEM_HOME='%{buildroot}%{gemdir}' GEM_PATH='%{buildroot}%{gemdir}:%{gemdir}' %{ruby} -rrubygems -e 'abort unless Gem.dir==ARGV[0]' '%{buildroot}%{gemdir}'
GEM_HOME='%{buildroot}%{gemdir}' GEM_PATH='%{buildroot}%{gemdir}:%{gemdir}' %{ruby} %{ruby_gem} install --local --no-document --no-user-install --bindir '%{buildroot}%{_bindir}' '%{SOURCE1}'
root='%{buildroot}%{gemroot}'
test -f '%{buildroot}%{gemdir}/specifications/hoe-%{version}.gemspec'
head -n1 '%{buildroot}%{_bindir}/sow' | grep -Fx '#!/opt/daruma.opt/ruby/bin/ruby -w'
cache='%{buildroot}%{gemdir}/cache/hoe-%{version}.gem'
test -f "$cache"
/bin/rm -- "$cache"
test ! -e "$cache"
# MIT license is embedded in the full original README, not a separate file.
install -m0644 "$root/README.rdoc" '%{buildroot}%{_defaultlicensedir}/%{name}/README.rdoc'
for f in History.rdoc Hoe.pdf; do install -m0644 "$root/$f" '%{buildroot}%{_defaultdocdir}/packages/%{name}/'; done
# Remove known development-only files. Keep the hidden .autotest.erb in
# the private runtime template tree, because sow copies and renders it.
/bin/rm -- "$root/.autotest" "$root/History.rdoc" "$root/Hoe.pdf" "$root/Manifest.txt" "$root/README.rdoc" "$root/Rakefile"
/bin/rm -r -- "$root/test"
test "$(find "$root/lib" -type f | wc -l | tr -d '[:space:]')" = 19
test "$(find "$root/template" -type f | wc -l | tr -d '[:space:]')" = 8
test -f "$root/template/.autotest.erb"

%check
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
export HOME="$PWD/daruma-home" TMPDIR="$PWD/daruma-tmp" LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
%{ruby} -rrubygems -e '%%w[rake minitest rdoc bundler].each{|g|puts Gem::Specification.find_by_name(g).full_name};abort unless Gem::Requirement.new("~> 13.0").satisfied_by?(Gem::Specification.find_by_name("rake").version); abort unless Gem::Requirement.new(">= 7.0","< 9").satisfied_by?(Gem::Specification.find_by_name("rdoc").version)'
# Original native CI target and isolated target. No test assertions changed.
/opt/daruma.opt/ruby/bin/rake test >daruma-hoe-test.log 2>&1 || { cat daruma-hoe-test.log; exit 1; }
cat daruma-hoe-test.log
/opt/daruma.opt/ruby/bin/rake test:isolated >daruma-hoe-isolated.log 2>&1 || { cat daruma-hoe-isolated.log; exit 1; }
cat daruma-hoe-isolated.log
! grep -F '# Bad tests:' daruma-hoe-isolated.log
for f in test_hoe.rb test_hoe_debug.rb test_hoe_package.rb test_hoe_publish.rb test_hoe_test.rb; do grep -F "test/$f" daruma-hoe-isolated.log; done
# Supplemental staged activation and actual new project generation in an
# isolated HOME and directory; no existing projects or user data touched.
(
  cd "$TMPDIR"
  export GEM_HOME='%{buildroot}%{gemdir}' GEM_PATH='%{buildroot}%{gemdir}:%{gemdir}'
  %{ruby} -rrubygems -rhoe -e 's=Gem.loaded_specs.fetch("hoe");abort unless s.version.to_s=="%{version}" && s.full_gem_path.start_with?(ARGV[0]) && s.runtime_dependencies.first.name=="rake";puts s.full_gem_path;puts Gem.loaded_specs.fetch("rake").full_name' '%{buildroot}%{gemroot}'
  '%{buildroot}%{_bindir}/sow' --help | grep -F 'Usage: sow'
  '%{buildroot}%{_bindir}/sow' -C "$TMPDIR" darumahoeprobe
  for f in .autotest History.txt Manifest.txt README.txt Rakefile bin/darumahoeprobe lib/darumahoeprobe.rb test/test_darumahoeprobe.rb; do test -f "$TMPDIR/darumahoeprobe/$f"; done
  test -f "$HOME/.hoe_template/default/.autotest.erb"
  echo 'staged Hoe activation and isolated sow project generation PASS'
)

%files
%defattr(-,root,wheel,-)
%{_bindir}/sow
%dir %{gemroot}
%dir %{gemroot}/bin
%{gemroot}/bin/sow
%dir %{gemroot}/lib
%dir %{gemroot}/lib/hoe
%{gemroot}/lib/hoe.rb
%{gemroot}/lib/hoe/clean.rb
%{gemroot}/lib/hoe/compiler.rb
%{gemroot}/lib/hoe/cov.rb
%{gemroot}/lib/hoe/debug.rb
%{gemroot}/lib/hoe/deps.rb
%{gemroot}/lib/hoe/flay.rb
%{gemroot}/lib/hoe/flog.rb
%{gemroot}/lib/hoe/gem_prelude_sucks.rb
%{gemroot}/lib/hoe/git.rb
%{gemroot}/lib/hoe/inline.rb
%{gemroot}/lib/hoe/newb.rb
%{gemroot}/lib/hoe/package.rb
%{gemroot}/lib/hoe/publish.rb
%{gemroot}/lib/hoe/racc.rb
%{gemroot}/lib/hoe/rake.rb
%{gemroot}/lib/hoe/rdoc.rb
%{gemroot}/lib/hoe/signing.rb
%{gemroot}/lib/hoe/test.rb
%dir %{gemroot}/template
%dir %{gemroot}/template/bin
%dir %{gemroot}/template/lib
%dir %{gemroot}/template/test
%{gemroot}/template/.autotest.erb
%{gemroot}/template/History.txt.erb
%{gemroot}/template/Manifest.txt.erb
%{gemroot}/template/README.txt.erb
%{gemroot}/template/Rakefile.erb
%{gemroot}/template/bin/file_name.erb
%{gemroot}/template/lib/file_name.rb.erb
%{gemroot}/template/test/test_file_name.rb.erb
%{gemdir}/specifications/hoe-%{version}.gemspec
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/README.rdoc

%files doc
%defattr(-,root,wheel,-)
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/History.rdoc
%doc %{_defaultdocdir}/packages/%{name}/Hoe.pdf
