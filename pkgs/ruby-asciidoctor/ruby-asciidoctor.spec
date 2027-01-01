# SPEC file for ruby-asciidoctor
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
# ODTS Locale Item/Task: #433 / #434
#   https://github.com/Nijida-Studio/Daruma-Project/issues/433
#   https://github.com/Nijida-Studio/Daruma-Project/issues/434
# ODTS Ruby gem naming Item/Task: #442 / #443
#   https://github.com/Nijida-Studio/Daruma-Project/issues/442
#   https://github.com/Nijida-Studio/Daruma-Project/issues/443
# ODTS Upstream Minitest compatibility backport: #446
#   https://github.com/Nijida-Studio/Daruma-Project/issues/446
# ODTS Native Rake 13 compatibility: #482
#   https://github.com/Nijida-Studio/Daruma-Project/issues/482
# ODTS Maintained test-provider modernization: #511
#   https://github.com/Nijida-Studio/Daruma-Project/issues/511
# ODTS Native build/test acceptance: #397
#   https://github.com/Nijida-Studio/Daruma-Project/issues/397
%global ruby /opt/daruma.opt/ruby/bin/ruby
%global ruby_gem /opt/daruma.opt/ruby/bin/gem
%global gemdir /opt/daruma.opt/ruby/lib/ruby/gems/4.1.0
Name:           ruby-asciidoctor
Version:        2.0.26
Release:        6
%global gemroot %{gemdir}/gems/asciidoctor-%{version}
Summary:        Ruby-based AsciiDoc processor and publishing toolchain
License:        MIT
URL:            https://asciidoctor.org/
# Official annotated tag v2.0.26, commit 0b99b39c9df884d4aec13bba45f03cdbab505769 (unsigned).
Source0:        https://github.com/asciidoctor/asciidoctor/archive/refs/tags/v%{version}.tar.gz#/asciidoctor-%{version}.tar.gz
# SHA256: 25c22b934bc0ae2448f2d73d4b2eba0c59e0521cf5e893fb0b0ad54a461bf066
Source1:        https://rubygems.org/gems/asciidoctor-%{version}.gem
# SHA256 (published RubyGems API): 16e3accf1fc206bbd6335848649d7fd65f31d2daa60d85af13d47a8ee4b071c1
Source2:        daruma-asciidoctor-stage.sh
# Upstream a66e9a4e22113cd28da492b4a00701be3c80778f; context adapted to the pinned release.
Patch0:         asciidoctor-2.0.26-minitest-5.26-backport.patch
# Patch0 SHA256: 95d84f5633bbac2b301fdbe15d3df118f06b251f375610e87696fe77ac573979
# Upstream 77ecfcd25ef4e462d60358f7071763fb46d7bdba adapted; Daruma extension to 13.4.2.
Patch1:         asciidoctor-2.0.26-rake-13-backport.patch
# Patch1 SHA256: 0fad821ecf8784f9805da01dc5edc24f7cbf02b1870e0c16040e7ebec1a46065
# Upstream Cucumber harness and dependency updates, adapted to the pinned release.
# Daruma selects contemporary native Nokogiri and Tilt within tested compatible series.
Patch2:         asciidoctor-2.0.26-modern-test-providers.patch
# Patch2 SHA256: bc17e6b66ddfccb607376542ff01659565d960f6f4424da491b965609823cc78
BuildArch:      noarch
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  ruby >= 4.1.0-2
BuildRequires:  ruby < 4.2
# Native Ruby owns the bundled Rake; exact gem activation is checked below.
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
# Test-only providers from upstream release Gemfile/gemspec. These are not runtime or Virgin dependencies.
BuildRequires:  rubygem(concurrent-ruby) >= 1.3.8
BuildRequires:  rubygem(concurrent-ruby) < 1.4
BuildRequires:  rubygem(cucumber) >= 11.1.1
BuildRequires:  rubygem(cucumber) < 11.2
BuildRequires:  rubygem(erubi) >= 1.13.1
BuildRequires:  rubygem(erubi) < 1.14
BuildRequires:  rubygem(haml) >= 6.4.0
BuildRequires:  rubygem(haml) < 6.5
BuildRequires:  rubygem(minitest) >= 5.26.0
BuildRequires:  rubygem(minitest) < 5.27
BuildRequires:  rubygem(nokogiri) >= 1.20.0
BuildRequires:  rubygem(nokogiri) < 1.21
BuildRequires:  rubygem(slim) >= 5.2.2
BuildRequires:  rubygem(slim) < 5.3
BuildRequires:  rubygem(tilt) >= 2.10.0
BuildRequires:  rubygem(tilt) < 2.11
BuildRequires:  rubygem(asciimath) >= 2.0
BuildRequires:  rubygem(asciimath) < 3
BuildRequires:  rubygem(coderay) >= 1.1.0
BuildRequires:  rubygem(coderay) < 1.2
BuildRequires:  rubygem(net-ftp)
BuildRequires:  rubygem(open-uri-cached) >= 1.0.0
BuildRequires:  rubygem(open-uri-cached) < 1.1
BuildRequires:  rubygem(rouge) >= 5.1.0
BuildRequires:  rubygem(rouge) < 5.2
Requires:       daruma-skeleton
Requires:       drm-ruby >= 4.1.0
Requires:       drm-ruby < 4.2
Provides:       rubygem(asciidoctor) = %{version}
# Compatibility with the former preparation name and dependents such as libzypp.
Provides:       asciidoctor = %{version}-%{release}
Obsoletes:      asciidoctor < %{version}-%{release}

%description
Asciidoctor is a pure Ruby text processor that converts AsciiDoc to HTML,
DocBook and manual pages. The original published gem (no runtime gem
requirements) is packaged under the native Daruma Ruby gem repository,
with the CLI available at the standard executable path. Optional converters
and syntax highlighters are separate from this core package. English, German
and Japanese label resources are included in the main package.

%package lang
Summary:        Additional Asciidoctor language resources
Requires:       %{name} = %{version}-%{release}
Provides:       asciidoctor-lang = %{version}-%{release}
Obsoletes:      asciidoctor-lang < %{version}-%{release}

%description lang
Additional upstream Asciidoctor locale attribute files and translated
README documents; the default English, German and Japanese resources and
the shared selector belong to the main package.

%prep
printf '%%s  %%s\n' 25c22b934bc0ae2448f2d73d4b2eba0c59e0521cf5e893fb0b0ad54a461bf066 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 16e3accf1fc206bbd6335848649d7fd65f31d2daa60d85af13d47a8ee4b071c1 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
%setup -q -n asciidoctor-%{version}
printf '%%s  %%s\n' 95d84f5633bbac2b301fdbe15d3df118f06b251f375610e87696fe77ac573979 '%{PATCH0}' | /usr/bin/shasum -a 256 -c -
/usr/bin/patch -p1 -F 0 < '%{PATCH0}'
printf '%%s  %%s\n' 0fad821ecf8784f9805da01dc5edc24f7cbf02b1870e0c16040e7ebec1a46065 '%{PATCH1}' | /usr/bin/shasum -a 256 -c -
/usr/bin/patch -p1 -F 0 < '%{PATCH1}'
printf '%%s  %%s\n' bc17e6b66ddfccb607376542ff01659565d960f6f4424da491b965609823cc78 '%{PATCH2}' | /usr/bin/shasum -a 256 -c -
/usr/bin/patch -p1 -F 0 < '%{PATCH2}'

%build
# Pure Ruby; the official versioned gem is byte-for-byte corroborated by the source release.
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE
%{ruby} -Ilib bin/asciidoctor --version

%install
install -d '%{buildroot}'
export HOME="$PWD/daruma-home" TMPDIR="$PWD/daruma-tmp"
mkdir -p "$HOME" "$TMPDIR"
/bin/sh '%{SOURCE2}' '%{buildroot}' '%{SOURCE1}' '%{version}' '%{gemdir}' '%{_bindir}' '%{_mandir}' '%{_defaultlicensedir}'
# Upstream YARD documentation-generator configuration is not installed runtime data.
rm -f '%{buildroot}%{gemroot}/.yardopts'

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
# Verify the default locale payload independently and then restore the optional
# files only in a private copy. Upstream explicitly includes attributes.adoc;
# setting the `lang` attribute alone does not automatically load translations.
(
  locale_stage="$(mktemp -d "$TMPDIR/asciidoctor-locales.XXXXXXXX")"
  cp -R '%{buildroot}/.' "$locale_stage/"
  export GEM_HOME="$locale_stage%{gemdir}" GEM_PATH="$locale_stage%{gemdir}:%{gemdir}"
  locale_dir="$locale_stage%{gemroot}/data/locale"
  cli="$locale_stage%{_bindir}/asciidoctor"
  for file in "$locale_dir"/attributes-*.adoc; do
    case "${file##*/}" in
      attributes-en.adoc|attributes-de.adoc|attributes-ja.adoc) : ;;
      *) rm "$file" ;;
    esac
  done
  rm "$locale_stage%{gemroot}/README-fr.adoc" "$locale_stage%{gemroot}/README-zh_CN.adoc"
  test "$(find "$locale_dir" -type f | wc -l | tr -d '[:space:]')" = 4
  check_locale() {
    lang="$1"; caption="$2"
    printf '= Locale probe\n:lang: %%s\n:toc:\ninclude::%%s/attributes.adoc[]\n\n== Section\n\nWARNING: locale test\n' "$lang" "$locale_dir" | "$cli" -o - - > "$locale_stage/result.html"
    grep -F "<div class=\"title\">$caption</div>" "$locale_stage/result.html"
  }
  check_locale en Warning
  check_locale de Warnung
  check_locale ja 警告
  # Re-add only optional language files from the original stage.
  for file in '%{buildroot}%{gemroot}/data/locale'/attributes-*.adoc; do
    case "${file##*/}" in
      attributes-en.adoc|attributes-de.adoc|attributes-ja.adoc) : ;;
      *) cp -p "$file" "$locale_dir/" ;;
    esac
  done
  cp -p '%{buildroot}%{gemroot}/README-fr.adoc' '%{buildroot}%{gemroot}/README-zh_CN.adoc' "$locale_stage%{gemroot}/"
  test "$(find "$locale_dir" -type f | wc -l | tr -d '[:space:]')" = 36
  for file in "$locale_dir"/attributes-*.adoc; do
    lang="${file##*/attributes-}"; lang="${lang%.adoc}"
    caption="$(sed -n 's/^:warning-caption: //p' "$file")"
    test -n "$caption"
    check_locale "$lang" "$caption"
  done
)
# The upstream release runs test:all (unit + Cucumber features). Use only installed,
# matching gems; do not download on build and do not bypass unresolved test providers.
# Coverage and API documentation are excluded by the ordinary upstream release profile.
# Bundler resolves excluded groups when generating a lockfile; preserve the release
# test dependency groups in a separate local manifest without optional coverage/docs.
# The upstream Gemfile and test files remain unchanged.
%{ruby} -e 'src=File.read("Gemfile"); src=src.sub(/^group :docs do\n.*?^end\n/m, ""); src=src.sub(/^group :coverage do\n.*?^end unless .*\n/m, ""); abort if src.include?("group :docs") || src.include?("group :coverage"); File.write("Gemfile.daruma-tests",src)'
export BUNDLE_GEMFILE="$PWD/Gemfile.daruma-tests" BUNDLE_WITHOUT=coverage:docs BUNDLE_FORCE_RUBY_PLATFORM=true SOURCE_DATE_EPOCH=1521504000
# Pin the proven bundled Rake for this local regression profile, within Patch1 range.
printf '\ngem "rake", "= 13.4.2"\n' >> Gemfile.daruma-tests
%{ruby} -rrubygems -e 's=Gem::Specification.find_by_name("rake","= 13.4.2"); abort unless s.full_gem_path=="%{gemdir}/gems/rake-13.4.2"'
/opt/daruma.opt/ruby/bin/bundle lock --local
/opt/daruma.opt/ruby/bin/bundle exec %{ruby} -rrake -e 's=Gem.loaded_specs.fetch("rake"); abort unless Rake::VERSION=="13.4.2" && s.full_gem_path=="%{gemdir}/gems/rake-13.4.2"; puts "Native Rake #{Rake::VERSION}: #{s.full_gem_path}"'
/opt/daruma.opt/ruby/bin/bundle exec %{ruby} -w /opt/daruma.opt/ruby/bin/rake test:all

%files
%defattr(-,root,wheel,-)
%{_bindir}/asciidoctor
%{gemdir}/specifications/asciidoctor-%{version}.gemspec
%{_mandir}/man1/asciidoctor.1*
%license %{_defaultlicensedir}/asciidoctor/LICENSE
%dir %{gemroot}
%{gemroot}/CHANGELOG.adoc
%{gemroot}/LICENSE
%{gemroot}/README-de.adoc
%{gemroot}/README-jp.adoc
%{gemroot}/README.adoc
%{gemroot}/asciidoctor.gemspec
%dir %{gemroot}/bin
%{gemroot}/bin/asciidoctor
%dir %{gemroot}/data
%dir %{gemroot}/data/locale
%{gemroot}/data/locale/attributes-de.adoc
%{gemroot}/data/locale/attributes-en.adoc
%{gemroot}/data/locale/attributes-ja.adoc
%{gemroot}/data/locale/attributes.adoc
%dir %{gemroot}/data/reference
%{gemroot}/data/reference/syntax.adoc
%dir %{gemroot}/data/stylesheets
%{gemroot}/data/stylesheets/asciidoctor-default.css
%{gemroot}/data/stylesheets/coderay-asciidoctor.css
%dir %{gemroot}/lib
%dir %{gemroot}/lib/asciidoctor
%{gemroot}/lib/asciidoctor.rb
%{gemroot}/lib/asciidoctor/abstract_block.rb
%{gemroot}/lib/asciidoctor/abstract_node.rb
%{gemroot}/lib/asciidoctor/attribute_list.rb
%{gemroot}/lib/asciidoctor/block.rb
%{gemroot}/lib/asciidoctor/callouts.rb
%dir %{gemroot}/lib/asciidoctor/cli
%{gemroot}/lib/asciidoctor/cli.rb
%{gemroot}/lib/asciidoctor/cli/invoker.rb
%{gemroot}/lib/asciidoctor/cli/options.rb
%{gemroot}/lib/asciidoctor/convert.rb
%dir %{gemroot}/lib/asciidoctor/converter
%{gemroot}/lib/asciidoctor/converter.rb
%{gemroot}/lib/asciidoctor/converter/composite.rb
%{gemroot}/lib/asciidoctor/converter/docbook5.rb
%{gemroot}/lib/asciidoctor/converter/html5.rb
%{gemroot}/lib/asciidoctor/converter/manpage.rb
%{gemroot}/lib/asciidoctor/converter/template.rb
%dir %{gemroot}/lib/asciidoctor/core_ext
%{gemroot}/lib/asciidoctor/core_ext.rb
%dir %{gemroot}/lib/asciidoctor/core_ext/float
%{gemroot}/lib/asciidoctor/core_ext/float/truncate.rb
%dir %{gemroot}/lib/asciidoctor/core_ext/hash
%{gemroot}/lib/asciidoctor/core_ext/hash/merge.rb
%dir %{gemroot}/lib/asciidoctor/core_ext/match_data
%{gemroot}/lib/asciidoctor/core_ext/match_data/names.rb
%{gemroot}/lib/asciidoctor/core_ext/nil_or_empty.rb
%dir %{gemroot}/lib/asciidoctor/core_ext/regexp
%{gemroot}/lib/asciidoctor/core_ext/regexp/is_match.rb
%{gemroot}/lib/asciidoctor/document.rb
%{gemroot}/lib/asciidoctor/extensions.rb
%{gemroot}/lib/asciidoctor/helpers.rb
%{gemroot}/lib/asciidoctor/inline.rb
%{gemroot}/lib/asciidoctor/list.rb
%{gemroot}/lib/asciidoctor/load.rb
%{gemroot}/lib/asciidoctor/logging.rb
%{gemroot}/lib/asciidoctor/parser.rb
%{gemroot}/lib/asciidoctor/path_resolver.rb
%{gemroot}/lib/asciidoctor/reader.rb
%{gemroot}/lib/asciidoctor/rouge_ext.rb
%{gemroot}/lib/asciidoctor/rx.rb
%{gemroot}/lib/asciidoctor/section.rb
%{gemroot}/lib/asciidoctor/stylesheets.rb
%{gemroot}/lib/asciidoctor/substitutors.rb
%dir %{gemroot}/lib/asciidoctor/syntax_highlighter
%{gemroot}/lib/asciidoctor/syntax_highlighter.rb
%{gemroot}/lib/asciidoctor/syntax_highlighter/coderay.rb
%{gemroot}/lib/asciidoctor/syntax_highlighter/highlightjs.rb
%{gemroot}/lib/asciidoctor/syntax_highlighter/html_pipeline.rb
%{gemroot}/lib/asciidoctor/syntax_highlighter/prettify.rb
%{gemroot}/lib/asciidoctor/syntax_highlighter/pygments.rb
%{gemroot}/lib/asciidoctor/syntax_highlighter/rouge.rb
%{gemroot}/lib/asciidoctor/table.rb
%{gemroot}/lib/asciidoctor/timings.rb
%{gemroot}/lib/asciidoctor/version.rb
%{gemroot}/lib/asciidoctor/writer.rb
%dir %{gemroot}/man
%{gemroot}/man/asciidoctor.1
%{gemroot}/man/asciidoctor.adoc

%files lang
%defattr(-,root,wheel,-)
%{gemroot}/README-fr.adoc
%{gemroot}/README-zh_CN.adoc
%{gemroot}/data/locale/attributes-ar.adoc
%{gemroot}/data/locale/attributes-be.adoc
%{gemroot}/data/locale/attributes-bg.adoc
%{gemroot}/data/locale/attributes-ca.adoc
%{gemroot}/data/locale/attributes-cs.adoc
%{gemroot}/data/locale/attributes-da.adoc
%{gemroot}/data/locale/attributes-es.adoc
%{gemroot}/data/locale/attributes-fa.adoc
%{gemroot}/data/locale/attributes-fi.adoc
%{gemroot}/data/locale/attributes-fr.adoc
%{gemroot}/data/locale/attributes-hu.adoc
%{gemroot}/data/locale/attributes-id.adoc
%{gemroot}/data/locale/attributes-it.adoc
%{gemroot}/data/locale/attributes-ko.adoc
%{gemroot}/data/locale/attributes-nb.adoc
%{gemroot}/data/locale/attributes-nl.adoc
%{gemroot}/data/locale/attributes-nn.adoc
%{gemroot}/data/locale/attributes-pl.adoc
%{gemroot}/data/locale/attributes-pt.adoc
%{gemroot}/data/locale/attributes-pt_BR.adoc
%{gemroot}/data/locale/attributes-ro.adoc
%{gemroot}/data/locale/attributes-ru.adoc
%{gemroot}/data/locale/attributes-sr.adoc
%{gemroot}/data/locale/attributes-sr_Latn.adoc
%{gemroot}/data/locale/attributes-sv.adoc
%{gemroot}/data/locale/attributes-sw.adoc
%{gemroot}/data/locale/attributes-th.adoc
%{gemroot}/data/locale/attributes-tr.adoc
%{gemroot}/data/locale/attributes-uk.adoc
%{gemroot}/data/locale/attributes-vi.adoc
%{gemroot}/data/locale/attributes-zh_CN.adoc
%{gemroot}/data/locale/attributes-zh_TW.adoc
