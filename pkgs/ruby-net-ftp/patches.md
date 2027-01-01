<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — ruby-net-ftp

[Work task #458](https://github.com/Nijida-Studio/Daruma-Project/issues/458)

## Source patches

None. All 12 published gem files are byte-identical to the pinned source tag. No source defect, upstream fix or test modification is claimed.

## Daruma packaging and test harness

### Ruby 4 test prerequisite

The original upstream tests require `ostruct`; Ruby 4.1 includes it as a bundled but no longer default gem. The unchanged upstream Gemfile omitted it, and Bundler's strict default resolution stopped before test assertions. The [SPEC](ruby-net-ftp.spec) copies the original Gemfile into a separate test manifest, adding only the installed test prerequisite `ostruct`; resolves with `bundle lock --local`; and runs the same original `rake test` target with all assertions retained. Native Test::Unit reports 85 tests, 491 assertions, 0 failures/errors/pendings/omissions/notifications. This is Daruma test-environment configuration, not an upstream source patch. Retest whether upstream has declared this prerequisite when updating Net::FTP or the native Ruby release.

### RubyGems staged installation and payload

An explicit `gem install --install-dir` caused RubyGems' installer to ignore the already-installed default gem dependencies. The final SPEC instead verifies explicit private `GEM_HOME` and uses local-only installation while native default gems are visible through GEM_PATH. Dependency checks remain enabled; no global installation, `--ignore-dependencies`, or downloaded provider is used. It removes only the exact cached installer of this gem and known source-only development/CI files from BUILDROOT; authenticated original sources remain in the SRPM. Shared RubyGems directories stay owned by Ruby. One runtime file, regenerated installed gemspec, small README and three license texts are deliberately included in the main RPM. The English upstream source is authoritative; separate translation, debug and doc subpackages would add no meaningful split. Verified native staged and extracted gem activation and ordinary loopback FTP commands. Retest actual dependency resolution, path ownership and original complete suite on future upgrades.
