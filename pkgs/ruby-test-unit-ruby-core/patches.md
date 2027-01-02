<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — ruby-test-unit-ruby-core

[Work task #614](https://github.com/Nijida-Studio/Daruma-Project/issues/614)

## Source patches

None.

## Daruma packaging and test harness

The Ruby RPM owns the actual test-unit 3.8.0 gemspec. Its path is a runtime requirement and the SPEC checks activation. The upstream local Bundler and Rake test target runs unchanged.

All four published files matched the release tag. DBS and the extracted RPM each passed 12 tests with 19 assertions, zero failures, errors or omissions. WEBrick passed 152 tests with 815 assertions against this extracted RPM.
