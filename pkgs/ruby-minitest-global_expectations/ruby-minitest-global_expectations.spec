# Daruma — a Nijida Studio project
# ODTS Epic #483, Item #484, native build Work #486
%global ruby /opt/daruma.opt/ruby/bin/ruby
%global gemdir /opt/daruma.opt/ruby/lib/ruby/gems/4.1.0
Name:           ruby-minitest-global_expectations
Version:        1.0.2
Release:        1
Summary:        Global expectation methods for Minitest objects
License:        MIT
URL:            https://github.com/jeremyevans/minitest-global_expectations
# Exact annotated tag 1.0.2, commit 4c88bdf4875761236866218be5254abd4baf8456.
Source0:        https://github.com/jeremyevans/minitest-global_expectations/archive/refs/tags/%{version}.tar.gz#/minitest-global_expectations-%{version}.tar.gz
# SHA256: 8dca30e284b4a258a31bd619b89ffd78a36f868bdce2e544b393284005cb43f2
Source1:        https://rubygems.org/gems/minitest-global_expectations-%{version}.gem
# SHA256: b0fda8574322d099d91196c74245ed07a257dbe61e4b6962ec1a71d0cee957e3
BuildArch:      noarch
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  ruby >= 4.1.0
BuildRequires:  ruby < 4.2
BuildRequires:  rubygem(minitest) >= 5.26
BuildRequires:  rubygem(minitest) < 6
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Requires:       daruma-skeleton
# Bundled genuine Minitest 6.1 satisfies upstream minitest >5.
Requires:       ruby >= 4.1.0
Requires:       ruby < 4.2
Provides:       rubygem(minitest-global_expectations) = %{version}
%global gemroot %{gemdir}/gems/minitest-global_expectations-%{version}

%description
Minitest global expectation methods for Ruby objects, including support
for Minitest 5 and 6. This is a package-specific test provider for Erubi.

%package doc
Summary:        Original Minitest global expectations documentation
Requires:       %{name} = %{version}-%{release}

%description doc
The original README and changelog.

%prep
printf '%%s  %%s\n' 8dca30e284b4a258a31bd619b89ffd78a36f868bdce2e544b393284005cb43f2 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' b0fda8574322d099d91196c74245ed07a257dbe61e4b6962ec1a71d0cee957e3 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
%setup -q -n minitest-global_expectations-%{version}
%{ruby} -rfileutils -rrubygems/package -rtmpdir -e '
  g=Gem::Package.new(ARGV[0]);g.verify;s=g.spec
  abort unless s.name=="minitest-global_expectations" && s.version.to_s==ARGV[1] && s.platform=="ruby" && s.runtime_dependencies.map{|d|[d.name,d.requirement.to_s]}==[["minitest","> 5"]] && s.development_dependencies.empty? && s.executables.empty?
  abort unless s.files.sort==%w[CHANGELOG MIT-LICENSE README.rdoc lib/minitest/global_expectations.rb lib/minitest/global_expectations/autorun.rb].sort
  Dir.mktmpdir("gem-verification",Dir.pwd){|d|g.extract_files(d);abort unless s.files.all?{|f|File.file?(f)&&File.binread(f)==File.binread(File.join(d,f))}}
  puts "All 5 published files match exact tag"
' '%{SOURCE1}' '%{version}'

%build
%{ruby} -rrubygems -e 'abort unless Gem::Specification.find_by_name("rake").version.to_s=="13.4.2"; abort unless Gem::Specification.find_by_name("minitest",">5").version.to_s=="6.1.0"; puts "Native Rake and Minitest confirmed"'

%install
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE
# The gem installer's target-root resolution cannot see the actual installed
# provider. Verify the genuine dependency before staging the original archive
# with RubyGems Package extraction and unmodified published specification.
%{ruby} -rfileutils -rrubygems/package -e '
  g=Gem::Package.new(ARGV[0]);g.verify;s=g.spec
  s.runtime_dependencies.each{|d| p=Gem::Specification.find_by_name(d.name,d.requirement);abort unless p.version.to_s=="6.1.0";puts "#{d} -> #{p.full_name}"}
  root=ARGV[1];dest=File.join(root,"gems",s.full_name);g.extract_files(dest);FileUtils.mkdir_p(File.join(root,"specifications"));File.write(File.join(root,"specifications",s.spec_name),s.to_ruby)
' '%{SOURCE1}' '%{buildroot}%{gemdir}'
root='%{buildroot}%{gemroot}'
install -d '%{buildroot}%{_defaultlicensedir}/%{name}' '%{buildroot}%{_defaultdocdir}/packages/%{name}'
install -m0644 "$root/MIT-LICENSE" '%{buildroot}%{_defaultlicensedir}/%{name}/MIT-LICENSE'
for f in README.rdoc CHANGELOG; do install -m0644 "$root/$f" '%{buildroot}%{_defaultdocdir}/packages/%{name}/'; done
/bin/rm -- "$root/MIT-LICENSE" "$root/README.rdoc" "$root/CHANGELOG"
test ! -e '%{buildroot}%{gemdir}/cache'
test "$(find "$root/lib" -type f | wc -l | tr -d '[:space:]')" = 2

%check
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE COVERAGE
for v in 5.26.2 6.1.0; do
  H="$PWD/daruma-test-$v"
  mkdir -p "$H/gems" "$H/specifications" "$H/home" "$H/tmp"
  providers="minitest-$v rake-13.4.2"
  if test "$v" = 6.1.0; then providers="$providers prism-2.3.0 drb-2.3.2"; ln -s '%{gemdir}/extensions' "$H/extensions"; fi
  for n in $providers; do
    test -d "%{gemdir}/gems/$n" && test -f "%{gemdir}/specifications/$n.gemspec"
    ln -s "%{gemdir}/gems/$n" "$H/gems/$n"
    ln -s "%{gemdir}/specifications/$n.gemspec" "$H/specifications/$n.gemspec"
  done
  (
    export HOME="$H/home" TMPDIR="$H/tmp" GEM_HOME="$H" GEM_PATH="$H" BUNDLE_GEMFILE="$PWD/.ci.gemfile"
    /bin/rm -f .ci.gemfile.lock
    bundle lock --local
    bundle exec %{ruby} -e 'require "minitest";require "rake";abort unless Minitest::VERSION==ARGV[0]&&Rake::VERSION=="13.4.2";puts "Minitest #{Minitest::VERSION}, Rake #{Rake::VERSION}"' "$v"
    bundle exec rake > "$H/original.log" 2>&1 || { cat "$H/original.log"; exit 1; }
    cat "$H/original.log"
    if test "$v" = 5.26.2; then n=34; else n=36; fi
    grep -F "1 runs, $n assertions, 0 failures, 0 errors, 0 skips" "$H/original.log"
    # Exercise exact staged plugin in both isolated Bundler profiles. Unchanged
    # upstream test file is copied outside source tree so its relative source
    # lib path does not override the staged gem. Resolve actual gem metadata.
    mkdir -p "$H/consumer/test"
    cp test/minitest_global_expectations_test.rb "$H/consumer/test/"
    ln -s '%{buildroot}%{gemroot}' "$H/gems/minitest-global_expectations-%{version}"
    ln -s '%{buildroot}%{gemdir}/specifications/minitest-global_expectations-%{version}.gemspec' "$H/specifications/minitest-global_expectations-%{version}.gemspec"
    printf 'source "https://rubygems.org"\ngem "minitest", "=%s"\ngem "minitest-global_expectations", "=%s"\n' "$v" '%{version}' > "$H/consumer/Gemfile"
    cd "$H/consumer"
    export BUNDLE_GEMFILE="$PWD/Gemfile"
    bundle lock --local
    bundle exec %{ruby} -e 'require "minitest/global_expectations";abort unless File.realpath($LOADED_FEATURES.grep(/global_expectations\.rb$/).first).start_with?(ARGV[0]); puts "Exact staged plugin activation"' '%{buildroot}%{gemroot}'
    bundle exec %{ruby} -w -W:strict_unused_block test/minitest_global_expectations_test.rb > "$H/staged.log" 2>&1 || { cat "$H/staged.log"; exit 1; }
    cat "$H/staged.log"
    grep -F "1 runs, $n assertions, 0 failures, 0 errors, 0 skips" "$H/staged.log"
  )
done

%files
%defattr(-,root,wheel,-)
%dir %{gemroot}
%dir %{gemroot}/lib
%dir %{gemroot}/lib/minitest
%dir %{gemroot}/lib/minitest/global_expectations
%{gemroot}/lib/minitest/global_expectations.rb
%{gemroot}/lib/minitest/global_expectations/autorun.rb
%{gemdir}/specifications/minitest-global_expectations-%{version}.gemspec
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/MIT-LICENSE

%files doc
%defattr(-,root,wheel,-)
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.rdoc
%doc %{_defaultdocdir}/packages/%{name}/CHANGELOG
