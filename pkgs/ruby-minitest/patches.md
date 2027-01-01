<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — ruby-minitest

[Work task #472](https://github.com/Nijida-Studio/Daruma-Project/issues/472)

## Source patches

None. All 32 published gem files including all tests are byte-identical to the pinned source tag. The separate Asciidoctor upstream manifest backport is not a patch to Minitest.

## Daruma packaging and test harness

### Version-aware native test environment

The unguarded original test run incorrectly discovered installed Minitest6.1 plugins using RubyGems' `Gem.find_files`, even with source 5.26.2 on the load path or explicit 5.26.2 activation. Both implementations were loaded, producing method-redefinition warnings and a misleading zero-run exit0 test result. The [SPEC](ruby-minitest.spec) guards the authentic candidate in a disposable private GEM_HOME, exposing the actual native installed Rake13.4.2, Hoe4.7.2 and RDoc8.2 library paths and gemspecs through private links. It explicitly activates 5.26.2 before original tests, rejects imports from another version and asserts the exact nonzero original test totals and existing skip reasons. Original plugin loading remains active; source/tests and all host Ruby paths are untouched. The authentic published gem includes all exact source-tag test files. Both original CI test targets (`rake test` and `rake test:isolated`) run with full original assertions; verbose reporting shows all ten original `not yet` stub6 skips. No new skip or workaround to pass an assertion.

Actual consumer test with both versions visible: unpinned default 6.1 and explicitly selected Minitest5 library activation pass; the actual locally locked Bundler `minitest = 5.26.2` autorun executes cleanly, as does independent unpinned native6 autorun. The version-aware Bundler profile prevents contamination without disabling plugins. Unbundled Minitest5 autorun with both visible can still encounter the upstream plugin collision; use an isolated gem environment or project-specific bundle.

### Packaging and development metadata

The native staged GEM_HOME is explicit; original gem installer retained in Source1 and omitted from binary cache. Versioned candidate owns 18 library files and gemspec, original README carries MIT license, optional doc has history and design rationale. No replacement of Ruby-owned native6 paths, no fake capability. Upstream gem development metadata remains Hoe~4.3 and RDoc>=4,<7. Actual original CI installs only Hoe and runs both functional targets, not the documentation task which requests old RDoc; native Hoe4.7.2's own RDoc8 range is satisfied. Older RDoc development/documentation profile remains unfulfilled and must not be reported as tested; no runtime dependency on RDoc or source test gate removed. Retest both original suites and native coexistence on upgrade.
