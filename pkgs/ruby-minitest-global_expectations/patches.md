<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — ruby-minitest-global_expectations

[Work task #487](https://github.com/Nijida-Studio/Daruma-Project/issues/487)

## Source patches

None. Published metadata requires `minitest >5`; both Minitest versions are verified in the unchanged test suite.

## Daruma packaging and test harness

The exact published gem payload and metadata are staged through RubyGems Package after verifying the real installed Minitest requirement; no synthetic provider, globally installed gem, replaced shared files or gem cache. The test-specific gem homes expose actual installed dependencies, including Prism 2.3.0 and drb 2.3.2 for Minitest 6.1.0. The original CI `bundle exec rake` is executed without modifying the original Gemfile or assertions. A second local Bundler consumer uses the exact staged RPM gem and unchanged original test file. Documentation and license are explicit RPM paths. Retest both Minitest profiles when updating Ruby or this package.
