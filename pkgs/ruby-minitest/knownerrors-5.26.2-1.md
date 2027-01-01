<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — ruby-minitest 5.26.2-1

[Work task #474](https://github.com/Nijida-Studio/Daruma-Project/issues/474)

## Verification summary

2027-01-01. Original full official tag test `rake test` under authenticated source-equivalent staged candidate and exact version guard, native Ruby4.1.0, installed Hoe4.7.2, Rake13.4.2: **456 runs, 1317 assertions, 0 failures, 0 errors, 10 original upstream skips**. Verbose originals show all ten future stub6 tests skip `not yet` at `test/minitest/test_minitest_mock.rb:1200` when the upstream experimental STUB6 mode is inactive, as in ordinary CI. Original `rake test:isolated` all seven original files good/no bad, exit0. No new skipped test or changed assertion. Actual extracted version coexistence, native unpinned 6.1 autorun and pinned Bundler5.26.2 autorun each native test pass. Two nonempty noarch binaries and one SRPM; all 15 RPM6 digest checks pass; unsigned. Main/doc contain 25+3 unique paths; installed native Ruby manifest overlap zero.

## Known errors

### MINITEST-001 — Cross-version RubyGems plugin discovery

- **Classification:** unresolved ownership/upstream design; observed compatibility issue, not claimed accepted upstream defect.
- **Affected:** Minitest 5.26.2 visible concurrently with native 6.1.0 in unbundled autorun.
- **Symptom / impact:** `Gem.find_files` may discover another installed version's plugins even after candidate activation, leading to mixed imports and a false exit-zero run with zero tests/assertions.
- **Correction / workaround:** use a project-local Bundler-resolved dependency or isolated gem environment exposing only the selected version plus its required providers. The original verification uses exact version activation and an explicit mixed-import guard; see [patches.md](patches.md).
- **Verification / status:** mitigation verified by complete original Minitest5 test suite, clean local Bundler5 and unpinned native6 autorun consumers. Not an upstream source patch. Unbundled5 autorun with both visible remains not recommended.

## Acceptance and limitations

### Local migration

Both binary RPMs were locally signed, installed and verified on 2027-01-01. Normal RPM6 signature, digest, transaction, package (including Ruby) and database checks passed; installed Minitest 6.1.0 default and Bundler-pinned 5.26.2 each passed a real autorun test and assertion. All native bundled Minitest6 files/specification/wrapper have no overlap with proposed 5.x RPM ownership and remain Ruby-owned. Native unpinned selection 6.1, explicit 5.26.2 activation and actual version-aware Bundler/protected test invocation verified in isolation.

### Clean-guest acceptance

Pending clean-guest and actual installed-package integration with Rake12.3.3 and Asciidoctor's approved original test manifest backport. Verify both native default6 and version-aware5 test behavior. No public release claimed.

### Other limitations

- Published development metadata requires RDoc>=4,<7, unsatisfied by native RDoc8.2. The original functional CI installs only Hoe, runs `rake test`/`rake test:isolated`, and does not invoke old-RDoc documentation tasks. No claim of that separate development/documentation profile or fake capability; metadata preserved intact.
- No separate executable for upstream 5.26.2, no fabricated translations/debug artifacts. English is the upstream source language. Versioned ABI path dictates native Ruby4.1.x requirement. Reinstall via RPM rather than relying on gem pristine, which may fetch discarded source installer.
