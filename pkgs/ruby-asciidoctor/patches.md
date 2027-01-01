<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — ruby-asciidoctor

[Work task #428](https://github.com/Nijida-Studio/Daruma-Project/issues/428)

## Source patches

### Minitest 5.26 compatibility (release 4)

[Work task #446](https://github.com/Nijida-Studio/Daruma-Project/issues/446). Backport [upstream commit a66e9a4](https://github.com/asciidoctor/asciidoctor/commit/a66e9a4e22113cd28da492b4a00701be3c80778f), which changes exactly one development dependency in `asciidoctor.gemspec` from `~> 5.22.0` to `~> 5.26.0`. Minitest 5.22.x requires Ruby <4.0; the selected 5.26 series permits Ruby 4.1. The [local patch](asciidoctor-2.0.26-minitest-5.26-backport.patch) adapts only surrounding unchanged Nokogiri/Rake context to v2.0.26. No other dependency, runtime code, test source, assertion or test target changed. The pinned published original gem is unchanged and remains the binary staging input.

- **Verification:** the original upstream patch was downloaded from the exact commit; the backport applies at the original line with fuzz zero, no offset. Full-tree comparison showed exactly one changed line in `asciidoctor.gemspec`. Actual isolated RPM preparation rechecked both source hashes and the patch hash, then applied the patch successfully. Minitest 5.26.2 is a candidate, not an installed or verified test provider; original regression acceptance remains pending.
- **Retest condition:** remove the patch when the corresponding upstream release includes the dependency change; retain the full original suite and exact dependency checks.

SHA-256 (official upstream patch): `00fd8e3b123dd4962de9f659029caee0a6446eb6bf4b0dcb98bee841f4ae9f20`

SHA-256 (release-context backport): `95d84f5633bbac2b301fdbe15d3df118f06b251f375610e87696fe77ac573979`

### Native Rake 13 compatibility (release 5)

[Work task #482](https://github.com/Nijida-Studio/Daruma-Project/issues/482). Upstream [77ecfcd](https://github.com/asciidoctor/asciidoctor/commit/77ecfcd25ef4e462d60358f7071763fb46d7bdba) switches development-only Rake from `~>12.3.0` to `~>13.3.0`; that range excludes Ruby 4.1.0's bundled 13.4.2. The [Daruma backport](asciidoctor-2.0.26-rake-13-backport.patch) adapts the exact context and explicitly extends the range to `>=13.3.0,<14`. This is a Daruma test-harness adjustment, not an upstream runtime bug. No other dependency, test assertion or target changes.

- **Verification:** all 61 published Rake gem files correspond to the installed native Ruby provider and its original suite passed 602 tests. The Asciidoctor patches apply exactly; source-tree comparison against the original release shows only the Minitest and Rake development lines. Offline isolated Bundler activation pins and checks native 13.4.2. Full Asciidoctor regression acceptance remains pending due to unresolved providers.
- **Retest/removal condition:** replace the backport when a released upstream development range covers the matching native Rake, update the exact local Bundler pin on Ruby upgrades and require the complete unchanged suite.

SHA-256 (official upstream patch): `928e5dc968d64d9c4b342529aa29e1f44def7449c1a8f036efe494ffbfe8c853`

SHA-256 (Daruma patch): `0fad821ecf8784f9805da01dc5edc24f7cbf02b1870e0c16040e7ebec1a46065`

### Maintained test providers (release 6)

[Work task #511](https://github.com/Nijida-Studio/Daruma-Project/issues/511). The [release-context patch](asciidoctor-2.0.26-modern-test-providers.patch) backports the upstream Cucumber Rake integration from [6e44227](https://github.com/asciidoctor/asciidoctor/commit/6e44227b8f073e1e1b72464b488bf0a7541a3d2e), then selects Cucumber 11 as in [ee228be](https://github.com/asciidoctor/asciidoctor/commit/ee228be7e93c97ca5ff1f230987dabce5daa9f3b). Upstream updates include [concurrent-ruby 1.3](https://github.com/asciidoctor/asciidoctor/commit/781926e761984bb372b9f4fabc9b1f48fa296bce), [Erubi 1.13](https://github.com/asciidoctor/asciidoctor/commit/78f084bbcf13d3bbe0756d29bb399e9e2a27e441), [Slim 5.2](https://github.com/asciidoctor/asciidoctor/commit/864bc5b94fa3a7d8166b6874da84c58504d37d7f) and later [removal of the direct Tilt constraint](https://github.com/asciidoctor/asciidoctor/commit/70a7d354577c761b9c758968accbb7ed4795a873). Haml 6.4 and Rouge 5.1 correspond to the maintained upstream development profile. Daruma chooses the current compatible Tilt 2.10 and native Nokogiri 1.20 series rather than carrying the historical Ruby 2.7-compatible Nokogiri constraint; this range selection is a Daruma test-only adaptation. Minitest 5.26 and Rake 13.4.2 remain unchanged.

- **Verification:** all three source patches apply at fuzz zero. Original tree comparison shows only the development metadata and Cucumber Rake task differ; all production code and original test files are unchanged. The full original suite passed twice in private native staging, including the actual R6 source-derived offline test manifest: 2,766 runs, 5,687 assertions, 58 scenarios, 180 steps, zero failures, errors or skips. Native Nokogiri links Daruma XML libraries; no RubyGems host installation. The regular RPM build is still gated by packaged dependencies.
- **Retest/removal condition:** evaluate new upstream releases first, retire the backport where included upstream, and repeat the original complete suite on the installed RPM provider graph and later in the clean build guest.

SHA-256 (Daruma patch): `bc17e6b66ddfccb607376542ff01659565d960f6f4424da491b965609823cc78`

## Daruma packaging and test harness

### Native Ruby staging helper and redundant cache removal

[daruma-asciidoctor-stage.sh](daruma-asciidoctor-stage.sh) authenticates expected gem metadata, stages the official local gem with the specific Daruma Ruby interpreter, and installs the manual page and license. It rejects a non-isolated root and checks the wrapper's native Ruby shebang. The original local gem installation requires no network; its declared runtime gem dependency list is empty. The revised helper removes only the exact copied `cache/asciidoctor-<version>.gem` installer after staging; the SPEC no longer lists it. This saves 284,672 bytes of redundant payload for 2.0.26, while the original gem remains a verified source in the SRPM. This packaging choice is not an upstream bug patch.

- **Verification:** revised helper staged successfully, cache absent, staged gem activation resolved its own files plus bundled native Ruby logger, HTML and rendered manpage passed. Source-only rpm includes the authenticated original gem.
- **Retest condition:** verify fresh staged gem activation, CLI/manual pages and exact manifest on upgrade. RubyGems `gem pristine` may require fetching the cache again; RPM reinstall is preferred for the RPM-owned gem.

SHA-256: `0d8bf4e5f87d059d3a36f3865587c87f9ac38a4840e2caa3365cdf173e4e420d`

### Regression test manifest

The SPEC retains upstream `rake test:all` (unit tests and Cucumber feature tests), a locally resolved bundle and precise upstream test-provider ranges, with only the documented upstream Minitest compatibility backport in release 4. It constructs a separate test manifest without optional coverage and API documentation groups, leaving the original Gemfile and test files unchanged. No missing test provider is bypassed; the full regression suite remains an acceptance gate. The initial local probe used the existing Ruby toolchain and failed before assertions due to missing Nokogiri and Cucumber, not a confirmed source defect. See [knownerrors](knownerrors-2.0.26-1.md).

### Default and additional language payload (release 2)

[Work task #434](https://github.com/Nijida-Studio/Daruma-Project/issues/434). No source patch. The SPEC explicitly distinguishes the shared locale selector, the three default label files and default-language READMEs from 32 additional locale files and two other translated READMEs in `asciidoctor-lang`. Shared Ruby directories are not owned by either RPM; the main package owns private gem directories. The upstream `.yardopts` is a YARD API-documentation generator configuration, intentionally omitted from the staged runtime payload, still present in the authenticated source gem. The earlier helper and checksum are unchanged.

- **Verification:** actual explicit file manifests cover all 102 files, with no overlaps, hidden/cache files or optional package directory ownership. Default EN/DE/JA labels and all 35 upstream locale resources pass staged Asciidoctor CLI conversion. Upstream CLI requires explicit inclusion of `attributes.adoc` in the document (setting `lang` alone does not automatically load its label translations); the original selector and core behavior are unchanged. English remains the built-in fallback. Native manpage rendering passes. Full build/test acceptance is still blocked at the original dependency gate.
- **Retest condition:** whenever upstream changes source or label resources, update the exact one-owner manifests and repeat default-only and optional-language conversion; verify signed RPM installation/upgrade and unchanged full upstream regression suite in the intended environment.

### Canonical Ruby gem package name (release 3)

[Work task #443](https://github.com/Nijida-Studio/Daruma-Project/issues/443). No source patch. The RPM names follow the Daruma Ruby naming policy. The upstream gem, CLI, staged file manifests and language boundaries are unchanged. The former names remain versioned compatibility capabilities; obsolete older counterparts are declared without claiming a previously released binary. The original source, source hashes and cache-free staging helper are unchanged. See [release 3](releases.md#2026-3) and [acceptance limits](knownerrors-2.0.26-3.md).
