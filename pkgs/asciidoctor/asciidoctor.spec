# SPEC file for asciidoctor
# Daruma — a Nijida Studio project
# Copyright (c) 2027 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
#
# -----------------------------------------------------------------------------
# ODTS Project Information:
# ODTS Package Epic: #424
#   https://github.com/Nijida-Studio/Daruma-Project/issues/424
# ODTS Item: #425
#   https://github.com/Nijida-Studio/Daruma-Project/issues/425
# ODTS Task: #430
#   https://github.com/Nijida-Studio/Daruma-Project/issues/430
# ODTS Native build/test acceptance: #397
#   https://github.com/Nijida-Studio/Daruma-Project/issues/397
%global ruby /opt/daruma.opt/ruby/bin/ruby
%global ruby_gem /opt/daruma.opt/ruby/bin/gem
%global gemdir /opt/daruma.opt/ruby/lib/ruby/gems/4.1.0
Name:           asciidoctor
Version:        2.0.26
Release:        1
Summary:        Ruby-based AsciiDoc processor and publishing toolchain
License:        MIT
URL:            https://asciidoctor.org/
# Official annotated tag v2.0.26, commit 0b99b39c9df884d4aec13bba45f03cdbab505769 (unsigned).
Source0:        https://github.com/asciidoctor/asciidoctor/archive/refs/tags/v%{version}.tar.gz#/asciidoctor-%{version}.tar.gz
# SHA256: 25c22b934bc0ae2448f2d73d4b2eba0c59e0521cf5e893fb0b0ad54a461bf066
Source1:        https://rubygems.org/gems/asciidoctor-%{version}.gem
# SHA256 (published RubyGems API): 16e3accf1fc206bbd6335848649d7fd65f31d2daa60d85af13d47a8ee4b071c1
Source2:        daruma-asciidoctor-stage.sh
BuildArch:      noarch
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-ruby >= 4.1.0
BuildRequires:  drm-ruby < 4.2
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
# Test-only providers from upstream release Gemfile/gemspec. These are not runtime or Virgin dependencies.
BuildRequires:  rubygem(concurrent-ruby) >= 1.1.0
BuildRequires:  rubygem(concurrent-ruby) < 1.2
BuildRequires:  rubygem(cucumber) >= 3.1.0
BuildRequires:  rubygem(cucumber) < 3.2
BuildRequires:  rubygem(erubi) >= 1.10.0
BuildRequires:  rubygem(erubi) < 1.11
BuildRequires:  rubygem(haml) >= 6.3.0
BuildRequires:  rubygem(haml) < 6.4
BuildRequires:  rubygem(minitest) >= 5.22.0
BuildRequires:  rubygem(minitest) < 5.23
BuildRequires:  rubygem(nokogiri) >= 1.13.0
BuildRequires:  rubygem(nokogiri) < 1.14
BuildRequires:  rubygem(rake) >= 12.3.0
BuildRequires:  rubygem(rake) < 12.4
BuildRequires:  rubygem(slim) >= 4.1.0
BuildRequires:  rubygem(slim) < 4.2
BuildRequires:  rubygem(tilt) >= 2.0.0
BuildRequires:  rubygem(tilt) < 2.1
BuildRequires:  rubygem(asciimath) >= 2.0
BuildRequires:  rubygem(asciimath) < 3
BuildRequires:  rubygem(coderay) >= 1.1.0
BuildRequires:  rubygem(coderay) < 1.2
BuildRequires:  rubygem(net-ftp)
BuildRequires:  rubygem(open-uri-cached) >= 1.0.0
BuildRequires:  rubygem(open-uri-cached) < 1.1
BuildRequires:  rubygem(rouge) >= 3.0
BuildRequires:  rubygem(rouge) < 4.0
Requires:       daruma-skeleton
Requires:       drm-ruby >= 4.1.0
Requires:       drm-ruby < 4.2
Provides:       rubygem(asciidoctor) = %{version}

%description
Asciidoctor is a pure Ruby text processor that converts AsciiDoc to HTML,
DocBook and manual pages. The original published gem (no runtime gem
requirements) is packaged under the native Daruma Ruby gem repository,
with the CLI available at the standard executable path. Optional converters
and syntax highlighters are separate from this core package.

%prep
printf '%%s  %%s\n' 25c22b934bc0ae2448f2d73d4b2eba0c59e0521cf5e893fb0b0ad54a461bf066 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 16e3accf1fc206bbd6335848649d7fd65f31d2daa60d85af13d47a8ee4b071c1 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
%setup -q -n asciidoctor-%{version}

%build
# Pure Ruby; the official versioned gem is byte-for-byte corroborated by the source release.
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE
%{ruby} -Ilib bin/asciidoctor --version

%install
install -d '%{buildroot}'
export HOME="$PWD/daruma-home" TMPDIR="$PWD/daruma-tmp"
mkdir -p "$HOME" "$TMPDIR"
/bin/sh '%{SOURCE2}' '%{buildroot}' '%{SOURCE1}' '%{version}' '%{gemdir}' '%{_bindir}' '%{_mandir}' '%{_defaultlicensedir}'

%check
export PATH=/opt/daruma.opt/ruby/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
export HOME="$PWD/daruma-home" TMPDIR="$PWD/daruma-tmp" LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# Supplemental staged CLI + manpage smoke is not a replacement for upstream tests.
(
  export GEM_HOME='%{buildroot}%{gemdir}' GEM_PATH='%{buildroot}%{gemdir}:%{gemdir}'
  %{ruby} -rrubygems -e 'require "asciidoctor"; s=Gem.loaded_specs.fetch("asciidoctor"); abort unless s.version.to_s=="%{version}" && s.full_gem_path.start_with?("%{buildroot}%{gemdir}/") && s.runtime_dependencies.empty?'
  '%{buildroot}%{_bindir}/asciidoctor' --version
  cat > "$TMPDIR/daruma-probe.1.txt" <<'ADOC'
= daruma-probe(1)
:doctype: manpage
:manmanual: Daruma test manual
:mansource: Daruma

== NAME

daruma-probe - native Asciidoctor acceptance probe

== DESCRIPTION

A *native Ruby* manpage.
ADOC
  '%{buildroot}%{_bindir}/asciidoctor' -D "$TMPDIR" -b manpage -d manpage "$TMPDIR/daruma-probe.1.txt"
  /usr/bin/mandoc -Tascii "$TMPDIR/daruma-probe.1" > "$TMPDIR/daruma-probe.rendered"
  grep -F 'native Asciidoctor acceptance probe' "$TMPDIR/daruma-probe.rendered"
)
# The upstream release runs test:all (unit + Cucumber features). Use only installed,
# matching gems; do not download on build and do not bypass unresolved test providers.
# Coverage and API documentation are excluded by the ordinary upstream release profile.
# Bundler resolves excluded groups when generating a lockfile; preserve the release
# test dependency groups in a separate local manifest without optional coverage/docs.
# The upstream Gemfile and test files remain unchanged.
%{ruby} -e 'src=File.read("Gemfile"); src=src.sub(/^group :docs do\n.*?^end\n/m, ""); src=src.sub(/^group :coverage do\n.*?^end unless .*\n/m, ""); abort if src.include?("group :docs") || src.include?("group :coverage"); File.write("Gemfile.daruma-tests",src)'
export BUNDLE_GEMFILE="$PWD/Gemfile.daruma-tests" BUNDLE_WITHOUT=coverage:docs SOURCE_DATE_EPOCH=1521504000
/opt/daruma.opt/ruby/bin/bundle lock --local
/opt/daruma.opt/ruby/bin/bundle exec %{ruby} -w /opt/daruma.opt/ruby/bin/rake test:all

%files
%defattr(-,root,wheel,-)
%{_bindir}/asciidoctor
%{gemdir}/gems/asciidoctor-%{version}/
%{gemdir}/specifications/asciidoctor-%{version}.gemspec
%{_mandir}/man1/asciidoctor.1*
%license %{_defaultlicensedir}/asciidoctor/LICENSE
