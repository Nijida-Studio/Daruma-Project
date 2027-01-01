# Daruma — a Nijida Studio project
# ODTS Epic #497, Item #498, native build Work #500
%global ruby /opt/daruma.opt/ruby/bin/ruby
%global gemdir /opt/daruma.opt/ruby/lib/ruby/gems/4.1.0
%global gemroot %{gemdir}/gems/erubi-%{version}
Name:           ruby-erubi
Version:        1.10.0
Release:        1
Summary:        Small ERB-compatible template engine for Ruby
License:        MIT
URL:            https://github.com/jeremyevans/erubi
# Tag 1.10.0, commit d81b977f907e99fa7308df31427a5ba5c5f444ea.
Source0:        https://github.com/jeremyevans/erubi/archive/refs/tags/%{version}.tar.gz#/erubi-%{version}.tar.gz
# SHA256: 7405e1bc12a65590080d01fba845aad8566bb22dfe089e38a0355e20b6bce470
Source1:        https://rubygems.org/gems/erubi-%{version}.gem
# SHA256: 543802c294f917653feb650e0e77cbc33018cdb2da7910294aa80220c7a78826
# Upstream 7fedb8c: retain Rake <10 only on Ruby <2.4; historical CI filename.
Patch0:         erubi-1.10.0-rake13-ci.patch
BuildArch:      noarch
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  ruby >= 4.1.0
BuildRequires:  ruby < 4.2
BuildRequires:  rubygem(minitest) >= 5.26
BuildRequires:  rubygem(minitest) < 6
BuildRequires:  rubygem(minitest-global_expectations) = 1.0.2
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
BuildRequires:  %{__patch}
Requires:       daruma-skeleton
Requires:       ruby >= 4.1.0
Requires:       ruby < 4.2
Provides:       rubygem(erubi) = %{version}

%description
Erubi is a small ERB-compatible template engine for Ruby and a simplified
fork of Erubis. It has no additional runtime gem dependencies.

%package doc
Summary:        Original Erubi documentation
Requires:       %{name} = %{version}-%{release}

%description doc
The original README and changelog.

%prep
printf '%%s  %%s\n' 7405e1bc12a65590080d01fba845aad8566bb22dfe089e38a0355e20b6bce470 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 543802c294f917653feb650e0e77cbc33018cdb2da7910294aa80220c7a78826 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 45dbd0b875c9ce670f9777a1f706170570306ba6529155fd68a2a1ff3aa0e62e '%{PATCH0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n erubi-%{version}
%{ruby} -rrubygems/package -rtmpdir -e '
  g=Gem::Package.new(ARGV[0]);g.verify;s=g.spec
  abort unless s.name=="erubi"&&s.version.to_s==ARGV[1]&&s.platform=="ruby"&&s.runtime_dependencies.empty?&&s.executables.empty?
  abort unless s.development_dependencies.map{|d|[d.name,d.requirement.to_s]}==[["minitest",">= 0"],["minitest-global_expectations",">= 0"]]
  abort unless s.files.sort==%w[CHANGELOG MIT-LICENSE README.rdoc Rakefile lib/erubi.rb lib/erubi/capture_end.rb].sort
  Dir.mktmpdir("gem-verification",Dir.pwd){|d|g.extract_files(d);abort unless s.files.all?{|f|File.file?(f)&&File.binread(f)==File.binread(File.join(d,f))}}
  puts "All 6 published files match exact tag"
' '%{SOURCE1}' '%{version}'
%{__patch} -p1 --fuzz=0 < '%{PATCH0}'

%build
%{ruby} -rrubygems -e 'abort unless Gem::Specification.find_by_name("rake").version.to_s=="13.4.2"&&Gem::Specification.find_by_name("rdoc").version.to_s=="8.2.0";puts "Native Rake and RDoc confirmed"'

%install
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE
%{ruby} -rrubygems/package -rfileutils -e '
  g=Gem::Package.new(ARGV[0]);g.verify;s=g.spec;abort unless s.runtime_dependencies.empty?
  root=ARGV[1];dest=File.join(root,"gems",s.full_name);g.extract_files(dest);FileUtils.mkdir_p(File.join(root,"specifications"));File.write(File.join(root,"specifications",s.spec_name),s.to_ruby)
' '%{SOURCE1}' '%{buildroot}%{gemdir}'
root='%{buildroot}%{gemroot}'
install -d '%{buildroot}%{_defaultlicensedir}/%{name}' '%{buildroot}%{_defaultdocdir}/packages/%{name}'
install -m0644 "$root/MIT-LICENSE" '%{buildroot}%{_defaultlicensedir}/%{name}/MIT-LICENSE'
for f in README.rdoc CHANGELOG; do install -m0644 "$root/$f" '%{buildroot}%{_defaultdocdir}/packages/%{name}/'; done
# Rakefile is an upstream development recipe, retained in source RPM only.
/bin/rm -- "$root/MIT-LICENSE" "$root/README.rdoc" "$root/CHANGELOG" "$root/Rakefile"
test ! -e '%{buildroot}%{gemdir}/cache'
test "$(find "$root/lib" -type f | wc -l | tr -d '[:space:]')" = 2

%check
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE COVERAGE
native_gem_path=$(%{ruby} -rrubygems -e 'puts Gem.path.join(":")')
for v in 5.26.2 6.1.0; do
  H="$PWD/daruma-test-$v"
  mkdir -p "$H/home" "$H/tmp" "$H/consumer/test"
  (
    export HOME="$H/home" TMPDIR="$H/tmp" BUNDLE_GEMFILE="$H/Gemfile"
    cp .travis.gemfile "$BUNDLE_GEMFILE"
    # RDoc was formerly implicit; the original Rakefile requires rdoc/task.
    printf '\ngem "rdoc"\ngem "minitest", "= %%s"\n' "$v" >> "$BUNDLE_GEMFILE"
    bundle lock --local
    bundle exec %{ruby} -e 'require "rake";require "minitest";require "rdoc/task";abort unless Rake::VERSION=="13.4.2"&&Minitest::VERSION==ARGV[0]&&RDoc::VERSION=="8.2.0";puts "Native Rake #{Rake::VERSION}, Minitest #{Minitest::VERSION}, RDoc #{RDoc::VERSION}"' "$v"
    bundle exec rake spec > "$H/original.log" 2>&1 || { cat "$H/original.log"; exit 1; }
    cat "$H/original.log"
    grep -F '33 runs, 71 assertions, 0 failures, 0 errors, 0 skips' "$H/original.log"
    cp test/test.rb "$H/consumer/test/"
    cd "$H/consumer"
    export GEM_PATH='%{buildroot}%{gemdir}:'"$native_gem_path" BUNDLE_GEMFILE="$PWD/Gemfile"
    printf 'source "https://rubygems.org"\ngem "minitest", "= %%s"\ngem "minitest-global_expectations", "= 1.0.2"\ngem "erubi", "= %%s"\n' "$v" '%{version}' > "$BUNDLE_GEMFILE"
    bundle lock --local
    bundle exec %{ruby} -e 'require "erubi";abort unless File.realpath($LOADED_FEATURES.grep(/\/erubi\.rb$/).first).start_with?(ARGV[0]);puts "Exact staged Erubi activation"' '%{buildroot}%{gemroot}'
    bundle exec %{ruby} test/test.rb > "$H/staged.log" 2>&1 || { cat "$H/staged.log"; exit 1; }
    cat "$H/staged.log"
    grep -F '33 runs, 71 assertions, 0 failures, 0 errors, 0 skips' "$H/staged.log"
  )
done

%files
%defattr(-,root,wheel,-)
%dir %{gemroot}
%dir %{gemroot}/lib
%dir %{gemroot}/lib/erubi
%{gemroot}/lib/erubi.rb
%{gemroot}/lib/erubi/capture_end.rb
%{gemdir}/specifications/erubi-%{version}.gemspec
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/MIT-LICENSE

%files doc
%defattr(-,root,wheel,-)
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.rdoc
%doc %{_defaultdocdir}/packages/%{name}/CHANGELOG
