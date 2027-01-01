#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
set -eu
root=$1
gemfile=$2
version=$3
gemdir=$4
bindir=$5
mandir=$6
licensedir=$7
ruby=/opt/daruma.opt/ruby/bin/ruby
gem=/opt/daruma.opt/ruby/bin/gem
case "$root" in /*) test "$root" != / ;; *) exit 2 ;; esac
test -d "$root" && test ! -e "$root$bindir/asciidoctor"
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset RUBYOPT RUBYLIB GEM_HOME GEM_PATH RUBYGEMS_GEMDEPS BUNDLE_PATH BUNDLE_GEMFILE DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# Verify the official gem contains only platform-independent code and no gem runtime dependencies.
"$ruby" -rrubygems/package -e 's=Gem::Package.new(ARGV[0]).spec; abort unless s.name=="asciidoctor" && s.version.to_s==ARGV[1] && s.platform=="ruby" && s.runtime_dependencies.empty? && s.executables==["asciidoctor"]; abort unless Gem.default_dir==ARGV[2]' "$gemfile" "$version" "$gemdir"
install -d "$root$gemdir" "$root$bindir" "$root$mandir/man1" "$root$licensedir/asciidoctor"
# This installs only into RPM BUILDROOT (or an isolated private staging directory).
# Local-only mode, no global gem installation and no network dependency resolution.
GEM_HOME="$root$gemdir" GEM_PATH="$root$gemdir" "$ruby" "$gem" install --local --no-document --no-user-install --install-dir "$root$gemdir" --bindir "$root$bindir" "$gemfile"
gemroot="$root$gemdir/gems/asciidoctor-$version"
test -f "$root$gemdir/specifications/asciidoctor-$version.gemspec"
# The authenticated original gem remains Source1 in the SRPM.
# Remove only this redundant cached installer from the staged binary payload.
cache="$root$gemdir/cache/asciidoctor-$version.gem"
test -f "$cache"
/bin/rm -- "$cache"
test ! -e "$cache"
test -x "$root$bindir/asciidoctor"
install -m 0644 "$gemroot/LICENSE" "$root$licensedir/asciidoctor/LICENSE"
install -m 0644 "$gemroot/man/asciidoctor.1" "$root$mandir/man1/asciidoctor.1"
# RubyGems wrapper uses the Daruma interpreter, not /usr/bin/env or system Ruby.
head -n1 "$root$bindir/asciidoctor" | grep -Fx '#!/opt/daruma.opt/ruby/bin/ruby'
