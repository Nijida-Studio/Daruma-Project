<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — ruby-builder

[Work task #451](https://github.com/Nijida-Studio/Daruma-Project/issues/451)

## Source patches

None. The upstream source and actual gem payload code are unchanged. No source defect, upstream fix or test modification is claimed.

## Daruma packaging and test harness

### Native Ruby staging and explicit payload

The [SPEC](ruby-builder.spec) verifies the two pinned source SHA-256 values and compares all 27 common source/gem files. The gem-only development lockfile is retained in Source1, not shipped as runtime data. RubyGems installs the local gem into RPM BUILDROOT only. The exact redundant cached `builder-3.3.0.gem` is removed, with common RubyGems directories owned by Ruby. Six runtime Ruby files and the installed gemspec are listed explicitly; the original license and optional readable upstream documentation are kept. Test code, RDoc template, Gemfile, Rakefile and other development infrastructure remain available in the SRPM and are not installed. No separate executable, debug or language subpackage is meaningful for this release. The upstream implementation's source language is English.

### Original test entrypoint

The tag's original unconstrained Gemfile is resolved with `bundle lock --local` against native Ruby's bundled Rake, Minitest and Bundler. The normal upstream CI entrypoint `bundle exec rake` runs all original unit tests unchanged. The actual native staged and extracted main-only XML consumers are additional checks, not substitutes; test results and warnings are recorded in [knownerrors](knownerrors-3.3.0-1.md). Retest the original target and exact package payload with the next upstream release or Ruby runtime change.
