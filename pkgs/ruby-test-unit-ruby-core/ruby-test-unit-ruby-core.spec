# Daruma — a Nijida Studio project
# Copyright (c) 2027 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# WEBrick test provider for https://github.com/Nijida-Studio/Daruma-Project/issues/444
%global ruby /opt/daruma.opt/ruby/bin/ruby
%global gemdir /opt/daruma.opt/ruby/lib/ruby/gems/4.1.0
%global gemroot %{gemdir}/gems/test-unit-ruby-core-%{version}
Name:           ruby-test-unit-ruby-core
Version:        1.0.16
Release:        1
Summary:        Additional Test::Unit assertions for Ruby standard libraries
License:        Ruby OR BSD-2-Clause
URL:            https://github.com/ruby/test-unit-ruby-core
# Release v1.0.16, commit f7ee59842274e59123ec264b313e4c6030e62518
Source0:        https://github.com/ruby/test-unit-ruby-core/archive/refs/tags/v%{version}.tar.gz#/test-unit-ruby-core-%{version}.tar.gz
Source1:        https://rubygems.org/gems/test-unit-ruby-core-%{version}.gem
BuildArch:      noarch
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  ruby >= 4.1.0-2
BuildRequires:  ruby < 4.2
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Requires:       daruma-skeleton
Requires:       ruby >= 4.1.0-2
Requires:       ruby < 4.2
Requires:       %{gemdir}/specifications/test-unit-3.8.0.gemspec
Provides:       rubygem(test-unit-ruby-core) = %{version}

%description
Ruby core assertions, executable lookup and environment helpers used by
standard library test suites including WEBrick.

%package doc
Summary:        Usage notes for Ruby core assertions
Requires:       %{name} = %{version}-%{release}
%description doc
Upstream README and usage examples.

%prep
printf '%%s  %%s\n' f032c2e0fc8f88f7e4314a95298cc2b9ee47f2a2a3865d33c581d7a56cccd72f '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 2f8bd142ef69a1a29637bc56804163ef9a0a398fd349bf9d4a3c67c4dfa82557 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
%setup -q -n test-unit-ruby-core-%{version}
%{ruby} -rrubygems/package -rtmpdir -rfileutils -e '
 g=Gem::Package.new(ARGV[0]);g.verify;s=g.spec
 abort unless s.name=="test-unit-ruby-core" && s.version.to_s=="%{version}" && s.platform=="ruby"
 abort unless s.files.sort==["lib/core_assertions.rb","lib/envutil.rb","lib/find_executable.rb","lib/memory_status.rb"]
 abort unless s.runtime_dependencies.map(&:name)==["test-unit"]
 Dir.mktmpdir{|t|g.extract_files(t);abort unless s.files.all?{|f|File.binread(f)==File.binread(File.join(t,f))}}
' '%{SOURCE1}'

%build
%{ruby} -rrubygems -e 's=Gem::Specification.find_by_name("test-unit",">= 3.7.2");abort unless s.loaded_from=="%{gemdir}/specifications/test-unit-3.8.0.gemspec"'

%install
install -d '%{buildroot}%{gemroot}/lib' '%{buildroot}%{gemdir}/specifications' '%{buildroot}%{_defaultlicensedir}/%{name}' '%{buildroot}%{_defaultdocdir}/packages/%{name}'
install -m0644 lib/core_assertions.rb lib/envutil.rb lib/find_executable.rb lib/memory_status.rb '%{buildroot}%{gemroot}/lib/'
install -m0644 BSDL COPYING '%{buildroot}%{_defaultlicensedir}/%{name}/'
install -m0644 README.md '%{buildroot}%{_defaultdocdir}/packages/%{name}/'
%{ruby} -rrubygems/package -e 'g=Gem::Package.new(ARGV[0]);g.verify;File.write(File.join(ARGV[1],g.spec.spec_name),g.spec.to_ruby)' '%{SOURCE1}' '%{buildroot}%{gemdir}/specifications'

%check
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin LC_ALL=en_US.UTF-8
unset RUBYOPT RUBYLIB GEM_HOME BUNDLE_GEMFILE BUNDLE_PATH
export GEM_PATH='%{gemdir}' HOME="$PWD/.home" TMPDIR="$PWD/.tmp"
mkdir -p "$HOME" "$TMPDIR"
bundle lock --local
bundle exec ruby -S rake test > "$HOME/test.log" 2>&1 || { cat "$HOME/test.log"; exit 1; }
cat "$HOME/test.log"
grep -F '12 tests, 19 assertions, 0 failures, 0 errors, 0 pendings, 0 omissions' "$HOME/test.log"
cd "$HOME"
GEM_PATH='%{buildroot}%{gemdir}:%{gemdir}' %{ruby} -rrubygems -e '
 gem "test-unit-ruby-core","=%{version}"
 require "core_assertions"
 abort unless Gem.loaded_specs.fetch("test-unit-ruby-core").full_gem_path=="%{buildroot}%{gemroot}"
 abort unless $LOADED_FEATURES.include?("%{buildroot}%{gemroot}/lib/core_assertions.rb")
'

%files
%defattr(-,root,wheel,-)
%dir %{gemroot}
%dir %{gemroot}/lib
%{gemroot}/lib/core_assertions.rb
%{gemroot}/lib/envutil.rb
%{gemroot}/lib/find_executable.rb
%{gemroot}/lib/memory_status.rb
%{gemdir}/specifications/test-unit-ruby-core-%{version}.gemspec
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/BSDL
%license %{_defaultlicensedir}/%{name}/COPYING

%files doc
%defattr(-,root,wheel,-)
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md

