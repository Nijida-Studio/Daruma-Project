<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — ruby-bacon

[Work task #494](https://github.com/Nijida-Studio/Daruma-Project/issues/494)

## Source patches

None.

## Daruma packaging and test harness

Native Ruby owns Rake 13.4.2. Bacon's original CI invokes `bin/bacon -Ilib --automatic --quiet` directly. Its Rake `test` task invokes the identical test runner, but the vintage Rakefile also references an obsolete RDoc alias for a documentation task. Daruma calls the unchanged original CI invocation with the actual Daruma Ruby, not an altered subset of tests, no historical Rake or modified source. No claim that the obsolete RDoc task was tested. The installed gemspec is from the published gem; its version `1.2.0` and upstream `Bacon::VERSION` `1.2` compare equal using RubyGems version semantics. The original published gem either generates or contains its original documentation; cache archive, tests, build files and CI config are not runtime payload. The explicit `bacon` launcher uses the native Ruby shebang. Recheck exact source comparison, original CI and extracted CLI on every update.
