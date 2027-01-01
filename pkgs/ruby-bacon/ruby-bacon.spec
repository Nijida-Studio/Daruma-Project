# SPEC file for ruby-bacon
# Daruma — a Nijida Studio project
# Copyright (c) 2027 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Package Epic: #490
# https://github.com/Nijida-Studio/Daruma-Project/issues/490
# ODTS Item: #491
# https://github.com/Nijida-Studio/Daruma-Project/issues/491
# ODTS Native build Work: #493
# https://github.com/Nijida-Studio/Daruma-Project/issues/493
%global ruby /opt/daruma.opt/ruby/bin/ruby
%global ruby_gem /opt/daruma.opt/ruby/bin/gem
%global gemdir /opt/daruma.opt/ruby/lib/ruby/gems/4.1.0
Name:           ruby-bacon
Version:        1.2.0
Release:        1
%global gemroot %{gemdir}/gems/bacon-%{version}
Summary:        Small specification and test framework for Ruby
License:        MIT
URL:            https://github.com/chneukirchen/bacon
# Official tag 1.2, commit c3cb30491909789471d9947fbfe9517809fd2321.
Source0:        https://github.com/chneukirchen/bacon/archive/refs/tags/1.2.tar.gz#/bacon-%{version}.tar.gz
# SHA256: 4c16cefe2a638a181852efbe9e61321ab58269b0c8702e633ba1e74c6377033c
Source1:        https://rubygems.org/downloads/bacon-%{version}.gem
# SHA256 (published RubyGems API): 51d52d72a61729668ade581fe68fb10b9654027d2ac73203fbbcae73647b06b8
BuildArch:      noarch
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  ruby >= 4.1.0
BuildRequires:  ruby < 4.2
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Requires:       daruma-skeleton
Requires:       ruby >= 4.1.0
Requires:       ruby < 4.2
Provides:       rubygem(bacon) = %{version}

%description
Bacon is a lightweight specification framework with an executable test runner,
assertions, shared contexts and optional Autotest integration. It declares no
runtime gem dependencies. Daruma supplies it as a package-specific test provider.

%package doc
Summary:        Bacon original documentation and release history
Requires:       %{name} = %{version}-%{release}
%description doc
The upstream README, generated specification documentation and release history.

%prep
printf '%%s  %%s\n' 4c16cefe2a638a181852efbe9e61321ab58269b0c8702e633ba1e74c6377033c '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 51d52d72a61729668ade581fe68fb10b9654027d2ac73203fbbcae73647b06b8 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
%setup -q -n bacon-1.2
%{ruby} -rfileutils -rrubygems/package -rtmpdir -e '
  g=Gem::Package.new(ARGV[0]);g.verify;s=g.spec
  abort unless s.name=="bacon" && s.version.to_s==ARGV[1] && s.platform=="ruby" && s.executables==["bacon"] && s.runtime_dependencies.empty? && s.development_dependencies.empty? && s.files.size==15
  Dir.mktmpdir("bacon-verify",Dir.pwd) do |d|
    g.extract_files(d)
    files=s.files-["ChangeLog","RDOX"]
    abort unless files.size==13 && files.all?{|f|File.file?(f)&&File.binread(f)==File.binread(File.join(d,f))}
    abort unless ["ChangeLog","RDOX"].all?{|f|File.size?(File.join(d,f))}
  end
  puts "13 published files byte-identical to source tag; 2 generated upstream docs"
' '%{SOURCE1}' '%{version}'

%build
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE
%{ruby} -Ilib -rbacon -e 'abort unless Gem::Version.new(Bacon::VERSION)==Gem::Version.new("%{version}"); puts Bacon::VERSION'

%install
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE
export HOME="$PWD/daruma-home" TMPDIR="$PWD/daruma-tmp"
mkdir -p "$HOME" "$TMPDIR"
install -d '%{buildroot}%{gemdir}' '%{buildroot}%{_bindir}' '%{buildroot}%{_defaultlicensedir}/%{name}' '%{buildroot}%{_defaultdocdir}/packages/%{name}'
GEM_HOME='%{buildroot}%{gemdir}' GEM_PATH='%{buildroot}%{gemdir}' %{ruby} %{ruby_gem} install --local --no-document --no-user-install --bindir '%{buildroot}%{_bindir}' '%{SOURCE1}'
root='%{buildroot}%{gemroot}'
test -f '%{buildroot}%{gemdir}/specifications/bacon-%{version}.gemspec'
cache='%{buildroot}%{gemdir}/cache/bacon-%{version}.gem'
test -f "$cache"
/bin/rm -- "$cache"
install -m0644 "$root/COPYING" '%{buildroot}%{_defaultlicensedir}/%{name}/COPYING'
for f in README.rdoc ChangeLog RDOX; do install -m0644 "$root/$f" '%{buildroot}%{_defaultdocdir}/packages/%{name}/'; done
/bin/rm -- "$root/.travis.yml" "$root/COPYING" "$root/README.rdoc" "$root/ChangeLog" "$root/RDOX" "$root/Rakefile" "$root/bacon.gemspec"
/bin/rm -r -- "$root/test"
test "$(find "$root" -type f | wc -l | tr -d '[:space:]')" = 5

%check
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
export HOME="$PWD/daruma-home" TMPDIR="$PWD/daruma-tmp" LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE
# Original upstream .travis.yml invokes bin/bacon -Ilib --automatic --quiet;
# its Rakefile wraps this identical command. No obsolete RDoc alias required.
%{ruby} bin/bacon -Ilib --automatic --quiet
(
  cd "$TMPDIR"
  export GEM_HOME='%{buildroot}%{gemdir}' GEM_PATH='%{buildroot}%{gemdir}'
  %{ruby} -rbacon -e 's=Gem.loaded_specs.fetch("bacon");abort unless Gem::Version.new(Bacon::VERSION)==Gem::Version.new("%{version}") && s.full_gem_path.start_with?(ARGV[0]);puts s.full_name' '%{buildroot}%{gemroot}'
  printf 'describe "native consumer" do\n it("compares values") { (2+2).should.equal 4 }\nend\n' > smoke.rb
  '%{buildroot}%{_bindir}/bacon' --quiet smoke.rb
)

%files
%defattr(-,root,wheel,-)
%{_bindir}/bacon
%dir %{gemroot}
%dir %{gemroot}/bin
%{gemroot}/bin/bacon
%dir %{gemroot}/lib
%{gemroot}/lib/bacon.rb
%dir %{gemroot}/lib/autotest
%{gemroot}/lib/autotest/bacon.rb
%{gemroot}/lib/autotest/bacon_rspec.rb
%{gemroot}/lib/autotest/discover.rb
%{gemdir}/specifications/bacon-%{version}.gemspec
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING

%files doc
%defattr(-,root,wheel,-)
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.rdoc
%doc %{_defaultdocdir}/packages/%{name}/ChangeLog
%doc %{_defaultdocdir}/packages/%{name}/RDOX
