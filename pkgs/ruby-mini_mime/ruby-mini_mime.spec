# Daruma — a Nijida Studio project
# ODTS Epic #514, Item #515, native build Work #516
%global ruby /opt/daruma.opt/ruby/bin/ruby
%global gemdir /opt/daruma.opt/ruby/lib/ruby/gems/4.1.0
%global gemroot %{gemdir}/gems/mini_mime-%{version}
Name:           ruby-mini_mime
Version:        1.1.5
Release:        1
Summary:        Minimal MIME type lookup library for Ruby
License:        MIT
URL:            https://github.com/discourse/mini_mime
# Annotated tag v1.1.5, commit ad29352bf7b8fa547ea3058f2e97f3e8496f034a.
Source0:        https://github.com/discourse/mini_mime/archive/refs/tags/v%{version}.tar.gz#/mini_mime-%{version}.tar.gz
# SHA256: 920dcec03f599d654bed03a465801d85a3c4d9691c97fd5dc67ace013c1ad60e
Source1:        https://rubygems.org/gems/mini_mime-%{version}.gem
# SHA256: 8681b7e2e4215f2a159f9400b5816d85e9d8c6c6b491e96a12797e798f8bccef
# Release-date reference data for the unchanged upstream parity test ONLY.
# Neither of these historical gems is installed or included in binary RPMs.
Source2:        https://rubygems.org/gems/mime-types-3.5.0.gem
Source3:        https://rubygems.org/gems/mime-types-data-3.2023.0808.gem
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
Provides:       rubygem(mini_mime) = %{version}

%description
MiniMime is a dependency-free MIME type lookup library for Ruby. The
published MIME database and library are preserved without regeneration.

%package doc
Summary:        Original MiniMime documentation
Requires:       %{name} = %{version}-%{release}

%description doc
The original README and changelog.

%prep
printf '%%s  %%s\n' 920dcec03f599d654bed03a465801d85a3c4d9691c97fd5dc67ace013c1ad60e '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 8681b7e2e4215f2a159f9400b5816d85e9d8c6c6b491e96a12797e798f8bccef '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 5d9c39f04074b5b545aea4f6fa853160daf30070c6fd8c9fbb999779afb725e9 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' aad85663d2607e1f4b84e4b6aacff78ba3733bb958ee93189205e63f4f8ded9f '%{SOURCE3}' | /usr/bin/shasum -a 256 -c -
%setup -q -n mini_mime-%{version}
%{ruby} -rrubygems/package -rtmpdir -e '
  g=Gem::Package.new(ARGV[0]);g.verify;s=g.spec
  abort unless s.name=="mini_mime"&&s.version.to_s==ARGV[1]&&s.platform=="ruby"&&s.runtime_dependencies.empty?&&s.executables.empty?
  abort unless s.files.length==19
  Dir.mktmpdir("gem-verification",Dir.pwd){|d|g.extract_files(d);abort unless s.files.all?{|f|File.file?(f)&&File.binread(f)==File.binread(File.join(d,f))}}
  puts "All 19 published files match exact tag"
' '%{SOURCE1}' '%{version}'

%build
%{ruby} -rrubygems -e 'abort unless Gem::Specification.find_by_name("rake").version.to_s=="13.4.2";puts "Native Rake confirmed"'

%install
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE
install -d '%{buildroot}%{gemroot}/lib/db' '%{buildroot}%{gemroot}/lib/mini_mime' '%{buildroot}%{gemdir}/specifications'
for f in lib/mini_mime.rb lib/mini_mime/version.rb lib/db/content_type_mime.db lib/db/ext_mime.db; do
  install -m0644 "$f" '%{buildroot}%{gemroot}/'"$f"
done
%{ruby} -rrubygems/package -e 'g=Gem::Package.new(ARGV[0]);g.verify;s=g.spec;File.write(File.join(ARGV[1],s.spec_name),s.to_ruby)' '%{SOURCE1}' '%{buildroot}%{gemdir}/specifications'
install -d '%{buildroot}%{_defaultlicensedir}/%{name}' '%{buildroot}%{_defaultdocdir}/packages/%{name}'
install -m0644 LICENSE.txt '%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE.txt'
for f in README.md CHANGELOG; do install -m0644 "$f" '%{buildroot}%{_defaultdocdir}/packages/%{name}/'; done
test ! -e '%{buildroot}%{gemdir}/cache'
test "$(find '%{buildroot}%{gemroot}/lib' -type f | wc -l | tr -d '[:space:]')" = 4

%check
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE COVERAGE
native_gem_path='%{gemdir}'
reference="$PWD/daruma-reference"
mkdir -p "$reference/gems" "$reference/home" "$reference/tmp"
(
  export HOME="$reference/home" TMPDIR="$reference/tmp" GEM_HOME="$reference/gems" GEM_PATH="$reference/gems:$native_gem_path"
  # Genuine offline installation, only into the private reference fixture.
  # The published release database corresponds to this exact historical reference.
  /opt/daruma.opt/ruby/bin/gem install --local --no-document '%{SOURCE3}'
  /opt/daruma.opt/ruby/bin/gem install --local --no-document '%{SOURCE2}'
)
for v in 5.26.2 6.1.0; do
  H="$PWD/daruma-test-$v"
  mkdir -p "$H/home" "$H/tmp" "$H/consumer"
  (
    export HOME="$H/home" TMPDIR="$H/tmp" GEM_HOME="$reference/gems" GEM_PATH="$reference/gems:$native_gem_path" BUNDLE_GEMFILE="$H/Gemfile"
    # Preserve the full functional test including the conditional MIME::Types
    # comparison. Lint and benchmark tools are separate upstream CI targets.
    printf 'source "https://rubygems.org"\ngem "minitest", "= %%s"\ngem "rake", "= 13.4.2"\ngem "logger"\ngem "mime-types", "= 3.5.0"\ngem "mime-types-data", "= 3.2023.0808"\n' "$v" > "$BUNDLE_GEMFILE"
    bundle lock --local
    bundle exec %{ruby} -e 'require "mime/types/columnar";require "minitest";abort unless Gem.loaded_specs["mime-types"].version.to_s=="3.5.0"&&Gem.loaded_specs["mime-types-data"].version.to_s=="3.2023.0808"&&Minitest::VERSION==ARGV[0];puts "Exact release-date MIME comparison provider"' "$v"
    bundle exec rake test > "$H/original.log" 2>&1 || { cat "$H/original.log"; exit 1; }
    cat "$H/original.log"
    grep -F '9 runs, 23 assertions, 0 failures, 0 errors, 0 skips' "$H/original.log"
    cp -R test "$H/consumer/"
    cd "$H/consumer"
    export GEM_PATH='%{buildroot}%{gemdir}:'"$reference/gems:$native_gem_path" BUNDLE_GEMFILE="$PWD/Gemfile"
    cp "$H/Gemfile" "$BUNDLE_GEMFILE"
    printf '\ngem "mini_mime", "= %%s"\n' '%{version}' >> "$BUNDLE_GEMFILE"
    bundle lock --local
    bundle exec %{ruby} -e 'require "mini_mime";abort unless File.realpath($LOADED_FEATURES.grep(/\/mini_mime\.rb$/).first).start_with?(ARGV[0]);puts "Exact staged MiniMime activation"' '%{buildroot}%{gemroot}'
    bundle exec %{ruby} -Itest -e 'Dir["test/**/*_test.rb"].sort.each { |f| require File.expand_path(f) }' > "$H/staged.log" 2>&1 || { cat "$H/staged.log"; exit 1; }
    cat "$H/staged.log"
    grep -F '9 runs, 23 assertions, 0 failures, 0 errors, 0 skips' "$H/staged.log"
  )
done

%files
%defattr(-,root,wheel,-)
%dir %{gemroot}
%dir %{gemroot}/lib
%dir %{gemroot}/lib/db
%dir %{gemroot}/lib/mini_mime
%{gemroot}/lib/mini_mime.rb
%{gemroot}/lib/mini_mime/version.rb
%{gemroot}/lib/db/content_type_mime.db
%{gemroot}/lib/db/ext_mime.db
%{gemdir}/specifications/mini_mime-%{version}.gemspec
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE.txt

%files doc
%defattr(-,root,wheel,-)
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%doc %{_defaultdocdir}/packages/%{name}/CHANGELOG
