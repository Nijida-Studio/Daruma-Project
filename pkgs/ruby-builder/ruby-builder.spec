# SPEC file for ruby-builder
# Daruma — a Nijida Studio project
# Copyright (c) 2027 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
#
# -----------------------------------------------------------------------------
# ODTS Project Information:
# ODTS Package Epic: #447
#   https://github.com/Nijida-Studio/Daruma-Project/issues/447
# ODTS Item: #448
#   https://github.com/Nijida-Studio/Daruma-Project/issues/448
# ODTS Native build Work: #450
#   https://github.com/Nijida-Studio/Daruma-Project/issues/450
%global ruby /opt/daruma.opt/ruby/bin/ruby
%global ruby_gem /opt/daruma.opt/ruby/bin/gem
%global gemdir /opt/daruma.opt/ruby/lib/ruby/gems/4.1.0
Name:           ruby-builder
Version:        3.3.0
Release:        1
%global gemroot %{gemdir}/gems/builder-%{version}
Summary:        Ruby structured XML markup and event builder library
License:        MIT
URL:            https://github.com/rails/builder
# Official tag v3.3.0, unsigned commit 789896b306e36a5fe166388413b16e9323260601.
Source0:        https://github.com/rails/builder/archive/refs/tags/v%{version}.tar.gz#/builder-%{version}.tar.gz
# SHA256: e6c6445383f1bffa05932428147143417e0937ea40906226b6ac39599a16fd7c
Source1:        https://rubygems.org/gems/builder-%{version}.gem
# SHA256 (published RubyGems API): 497918d2f9dca528fdca4b88d84e4ef4387256d984b8154e9d5d3fe5a9c8835f
BuildArch:      noarch
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  ruby >= 4.1.0
BuildRequires:  ruby < 4.2
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
# Rake, Bundler and Minitest are bundled in the native Ruby RPM; verify the
# resolved local versions in %check. No stand-alone test gem provider needed.
Requires:       daruma-skeleton
Requires:       ruby >= 4.1.0
Requires:       ruby < 4.2
Provides:       rubygem(builder) = %{version}

%description
Builder is a pure Ruby library for creating structured XML markup and XML
output events. Its upstream gem declares no runtime gem dependencies. The
main RPM supplies the native Ruby-compatible library, gem specification and
license. Optional reading material is separate; development and test sources
remain in the source RPM. English is the upstream source language.

%package doc
Summary:        Builder library documentation and release notes
Requires:       %{name} = %{version}-%{release}

%description doc
The original Builder README, changelog and historical release notes.

%prep
printf '%%s  %%s\n' e6c6445383f1bffa05932428147143417e0937ea40906226b6ac39599a16fd7c '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 497918d2f9dca528fdca4b88d84e4ef4387256d984b8154e9d5d3fe5a9c8835f '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
%setup -q -n builder-%{version}
# Compare every published file to the tag except the gem-only development
# lockfile (the original tag's unconstrained Gemfile governs its test task).
%{ruby} -rfileutils -rrubygems/package -rtmpdir -e '
  g=Gem::Package.new(ARGV[0]); s=g.spec
  abort unless s.name=="builder" && s.version.to_s==ARGV[1] && s.platform=="ruby" && s.runtime_dependencies.empty? && s.executables.empty?
  abort unless s.files.size==28 && s.files.include?("Gemfile.lock")
  Dir.mktmpdir("builder-verify", Dir.pwd) do |d|
    g.extract_files(d)
    files=s.files.reject{|f|f=="Gemfile.lock"}
    abort unless files.size==27 && files.all?{|f|File.file?(f)&&File.binread(f)==File.binread(File.join(d,f))}
    abort if File.exist?("Gemfile.lock")
  end
  puts "27 matching upstream tag/gem files; only gem development lockfile additional"
' '%{SOURCE1}' '%{version}'

%build
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE
%{ruby} -Ilib -rbuilder/version -e 'abort unless Builder::VERSION=="%{version}"; puts Builder::VERSION'

%install
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export HOME="$PWD/daruma-home" TMPDIR="$PWD/daruma-tmp"
mkdir -p "$HOME" "$TMPDIR"
# RubyGems is scoped to the disposable BUILDROOT; no global installation.
%{ruby} -rrubygems -e 'abort unless Gem.default_dir==ARGV[0]' '%{gemdir}'
install -d '%{buildroot}%{gemdir}' '%{buildroot}%{_defaultlicensedir}/%{name}' '%{buildroot}%{_defaultdocdir}/packages/%{name}'
GEM_HOME='%{buildroot}%{gemdir}' GEM_PATH='%{buildroot}%{gemdir}' %{ruby} %{ruby_gem} install --local --no-document --no-user-install --install-dir '%{buildroot}%{gemdir}' '%{SOURCE1}'
root='%{buildroot}%{gemroot}'
test -f '%{buildroot}%{gemdir}/specifications/builder-%{version}.gemspec'
# The exact authenticated Source1 is retained in the SRPM, not a binary cache.
cache='%{buildroot}%{gemdir}/cache/builder-%{version}.gem'
test -f "$cache"
/bin/rm -- "$cache"
test ! -e "$cache"
# Preserve readable documentation and license, but do not package tests or
# development-only files. These are all available from the authentic sources.
install -m0644 "$root/MIT-LICENSE" '%{buildroot}%{_defaultlicensedir}/%{name}/MIT-LICENSE'
for f in README.md CHANGES; do install -m0644 "$root/$f" '%{buildroot}%{_defaultdocdir}/packages/%{name}/'; done
install -d '%{buildroot}%{_defaultdocdir}/packages/%{name}/releases'
for f in builder-1.2.4.rdoc builder-2.0.0.rdoc builder-2.1.1.rdoc; do install -m0644 "$root/doc/releases/$f" '%{buildroot}%{_defaultdocdir}/packages/%{name}/releases/'; done
/bin/rm -- "$root/CHANGES" "$root/Gemfile" "$root/Gemfile.lock" "$root/MIT-LICENSE" "$root/README.md" "$root/Rakefile" "$root/builder.blurb" "$root/builder.gemspec"
/bin/rm -r -- "$root/doc" "$root/rakelib" "$root/test"
test "$(find "$root" -type f | wc -l | tr -d '[:space:]')" = 6

%check
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
export HOME="$PWD/daruma-home" TMPDIR="$PWD/daruma-tmp" LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# Exact source-tag Gemfile, local resolution; default upstream CI entrypoint.
/opt/daruma.opt/ruby/bin/bundle lock --local
/opt/daruma.opt/ruby/bin/bundle exec %{ruby} -rrubygems -e '%%w[rake minitest bundler].each{|g| puts Gem.loaded_specs.fetch(g).full_name}'
/opt/daruma.opt/ruby/bin/bundle exec rake
# Supplementary staged activation and real XML, without loading source-tree code.
(
  cd "$TMPDIR"
  export GEM_HOME='%{buildroot}%{gemdir}' GEM_PATH='%{buildroot}%{gemdir}:%{gemdir}'
  %{ruby} -rrubygems -rbuilder -e '
    s=Gem.loaded_specs.fetch("builder"); abort unless s.version.to_s=="%{version}" && s.full_gem_path.start_with?(ARGV[0]) && s.runtime_dependencies.empty?
    xml=Builder::XmlMarkup.new; xml.root(lang: "ja"){xml.text("日本語 & <xml>")}
    abort xml.target! unless xml.target! == "<root lang=\"ja\"><text>日本語 &amp; &lt;xml&gt;</text></root>"
    puts xml.target!; puts "staged Builder activation and XML PASS"
  ' '%{buildroot}%{gemroot}'
)

%files
%defattr(-,root,wheel,-)
%dir %{gemroot}
%dir %{gemroot}/lib
%dir %{gemroot}/lib/builder
%{gemroot}/lib/builder.rb
%{gemroot}/lib/builder/version.rb
%{gemroot}/lib/builder/xchar.rb
%{gemroot}/lib/builder/xmlbase.rb
%{gemroot}/lib/builder/xmlevents.rb
%{gemroot}/lib/builder/xmlmarkup.rb
%{gemdir}/specifications/builder-%{version}.gemspec
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/MIT-LICENSE

%files doc
%defattr(-,root,wheel,-)
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%doc %{_defaultdocdir}/packages/%{name}/CHANGES
%dir %{_defaultdocdir}/packages/%{name}/releases
%doc %{_defaultdocdir}/packages/%{name}/releases/builder-1.2.4.rdoc
%doc %{_defaultdocdir}/packages/%{name}/releases/builder-2.0.0.rdoc
%doc %{_defaultdocdir}/packages/%{name}/releases/builder-2.1.1.rdoc
