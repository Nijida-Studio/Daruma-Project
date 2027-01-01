# Daruma — a Nijida Studio project
# ODTS Epic #521, Item #522, native build Work #523
%global ruby /opt/daruma.opt/ruby/bin/ruby
%global gemdir /opt/daruma.opt/ruby/lib/ruby/gems/4.1.0
%global gemroot %{gemdir}/gems/memoist3-%{version}
Name:           ruby-memoist3
Version:        1.0.0
Release:        1
Summary:        Ruby method memoization library
License:        MIT
URL:            https://github.com/honzasterba/memoist
# No version tag; exact release-matching upstream commit below.
Source0:        https://github.com/honzasterba/memoist/archive/b7014f3dd1f345007ba831e31d33b949738ce7e9.tar.gz#/memoist-b7014f3dd1f345007ba831e31d33b949738ce7e9.tar.gz
# SHA256: 994066e28fa953716b07f56f52177b03145c02859bdcc968e5af5edc3ef42096
Source1:        https://rubygems.org/gems/memoist3-%{version}.gem
# SHA256: 686e42402cf150a362050c23143dc57b0ef88f8c344943ff8b7845792b50d56f
BuildArch:      noarch
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  ruby >= 4.1.0-2
BuildRequires:  ruby < 4.2
BuildRequires:  rubygem(minitest) >= 5.26
BuildRequires:  rubygem(minitest) < 6
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Requires:       daruma-skeleton
Requires:       ruby >= 4.1.0
Requires:       ruby < 4.2
Provides:       rubygem(memoist3) = %{version}

%description
Memoist3 is a Ruby 3-compatible fork of Memoist for memoizing method
invocations. The published gem is named memoist3 and the library is
loaded using require "memoist". No additional runtime gems are needed.

%package doc
Summary:        Original Memoist3 documentation
Requires:       %{name} = %{version}-%{release}

%description doc
The original README and changelog.

%prep
printf '%%s  %%s\n' 994066e28fa953716b07f56f52177b03145c02859bdcc968e5af5edc3ef42096 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 686e42402cf150a362050c23143dc57b0ef88f8c344943ff8b7845792b50d56f '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
%setup -q -n memoist-b7014f3dd1f345007ba831e31d33b949738ce7e9
%{ruby} -rrubygems/package -rtmpdir -e '
  g=Gem::Package.new(ARGV[0]);g.verify;s=g.spec
  abort unless s.name=="memoist3"&&s.version.to_s==ARGV[1]&&s.platform=="ruby"&&s.runtime_dependencies.empty?&&s.executables.empty?
  abort unless s.files.length==13
  Dir.mktmpdir("gem-verification",Dir.pwd){|d|g.extract_files(d);abort unless s.files.all?{|f|File.file?(f)&&File.binread(f)==File.binread(File.join(d,f))}}
  puts "All 13 published files match exact commit"
' '%{SOURCE1}' '%{version}'

%build
%{ruby} -rrubygems -e 'abort unless Gem::Specification.find_by_name("rake").version.to_s=="13.4.2";puts "Native Rake confirmed"'

%install
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE
install -d '%{buildroot}%{gemroot}/lib/memoist' '%{buildroot}%{gemdir}/specifications'
for f in lib/memoist.rb lib/memoist/version.rb; do install -m0644 "$f" '%{buildroot}%{gemroot}/'"$f"; done
%{ruby} -rrubygems/package -e 'g=Gem::Package.new(ARGV[0]);g.verify;s=g.spec;File.write(File.join(ARGV[1],s.spec_name),s.to_ruby)' '%{SOURCE1}' '%{buildroot}%{gemdir}/specifications'
install -d '%{buildroot}%{_defaultlicensedir}/%{name}' '%{buildroot}%{_defaultdocdir}/packages/%{name}'
install -m0644 LICENSE.md '%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE.md'
for f in README.md CHANGELOG.md; do install -m0644 "$f" '%{buildroot}%{_defaultdocdir}/packages/%{name}/'; done
test ! -e '%{buildroot}%{gemdir}/cache'
test "$(find '%{buildroot}%{gemroot}/lib' -type f | wc -l | tr -d '[:space:]')" = 2

%check
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE COVERAGE
H="$PWD/daruma-test"
mkdir -p "$H/home" "$H/tmp" "$H/consumer"
(
  export HOME="$H/home" TMPDIR="$H/tmp" GEM_PATH='%{gemdir}' BUNDLE_GEMFILE="$H/Gemfile"
  # Original functional Rake task, exact installed Minitest in its upstream range;
  # benchmark-ips is for the independent script/benchmark.rb, not functional tests.
  printf 'source "https://rubygems.org"\ngem "minitest", "= 5.26.2"\ngem "rake", "= 13.4.2"\n' > "$BUNDLE_GEMFILE"
  bundle lock --local
  bundle exec %{ruby} -e 'require "minitest";abort unless Minitest::VERSION=="5.26.2"'
  bundle exec rake test > "$H/original.log" 2>&1 || { cat "$H/original.log"; exit 1; }
  cat "$H/original.log"
  grep -F '32 runs, 152 assertions, 0 failures, 0 errors, 0 skips' "$H/original.log"
  cp -R test "$H/consumer/"
  cd "$H/consumer"
  export GEM_PATH='%{buildroot}%{gemdir}:%{gemdir}' BUNDLE_GEMFILE="$PWD/Gemfile"
  cp "$H/Gemfile" "$BUNDLE_GEMFILE"
  printf '\ngem "memoist3", "= %%s"\n' '%{version}' >> "$BUNDLE_GEMFILE"
  bundle lock --local
  bundle exec %{ruby} -e 'require "memoist";abort unless Gem.loaded_specs["memoist3"].full_gem_path.start_with?(ARGV[0]);puts "Exact staged Memoist3 activation"' '%{buildroot}%{gemroot}'
  bundle exec %{ruby} -Itest -e 'Dir["test/**/*_test.rb"].sort.each{|f| require File.expand_path(f)}' > "$H/staged.log" 2>&1 || { cat "$H/staged.log"; exit 1; }
  cat "$H/staged.log"
  grep -F '32 runs, 152 assertions, 0 failures, 0 errors, 0 skips' "$H/staged.log"
)

%files
%defattr(-,root,wheel,-)
%dir %{gemroot}
%dir %{gemroot}/lib
%dir %{gemroot}/lib/memoist
%{gemroot}/lib/memoist.rb
%{gemroot}/lib/memoist/version.rb
%{gemdir}/specifications/memoist3-%{version}.gemspec
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE.md

%files doc
%defattr(-,root,wheel,-)
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%doc %{_defaultdocdir}/packages/%{name}/CHANGELOG.md
