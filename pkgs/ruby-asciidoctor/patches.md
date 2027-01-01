<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — ruby-asciidoctor

[Work task #428](https://github.com/Nijida-Studio/Daruma-Project/issues/428)

## Source patches

None. The official gem and corresponding source are unchanged. No source defect or upstream patch is claimed.

## Daruma packaging and test harness

### Native Ruby staging helper and redundant cache removal

[daruma-asciidoctor-stage.sh](daruma-asciidoctor-stage.sh) authenticates expected gem metadata, stages the official local gem with the specific Daruma Ruby interpreter, and installs the manual page and license. It rejects a non-isolated root and checks the wrapper's native Ruby shebang. The original local gem installation requires no network; its declared runtime gem dependency list is empty. The revised helper removes only the exact copied `cache/asciidoctor-<version>.gem` installer after staging; the SPEC no longer lists it. This saves 284,672 bytes of redundant payload for 2.0.26, while the original gem remains a verified source in the SRPM. This packaging choice is not an upstream bug patch.

- **Verification:** revised helper staged successfully, cache absent, staged gem activation resolved its own files plus bundled native Ruby logger, HTML and rendered manpage passed. Source-only rpm includes the authenticated original gem.
- **Retest condition:** verify fresh staged gem activation, CLI/manual pages and exact manifest on upgrade. RubyGems `gem pristine` may require fetching the cache again; RPM reinstall is preferred for the RPM-owned gem.

SHA-256: `0d8bf4e5f87d059d3a36f3865587c87f9ac38a4840e2caa3365cdf173e4e420d`

### Regression test manifest

The SPEC retains upstream `rake test:all` (unit tests and Cucumber feature tests), a locally resolved bundle and precise upstream test-provider ranges. It constructs a separate test manifest without optional coverage and API documentation groups, leaving the original Gemfile and test files unchanged. No missing test provider is bypassed; the full regression suite remains an acceptance gate. The initial local probe used the existing Ruby toolchain and failed before assertions due to missing Nokogiri and Cucumber, not a confirmed source defect. See [knownerrors](knownerrors-2.0.26-1.md).

### Default and additional language payload (release 2)

[Work task #434](https://github.com/Nijida-Studio/Daruma-Project/issues/434). No source patch. The SPEC explicitly distinguishes the shared locale selector, the three default label files and default-language READMEs from 32 additional locale files and two other translated READMEs in `asciidoctor-lang`. Shared Ruby directories are not owned by either RPM; the main package owns private gem directories. The upstream `.yardopts` is a YARD API-documentation generator configuration, intentionally omitted from the staged runtime payload, still present in the authenticated source gem. The earlier helper and checksum are unchanged.

- **Verification:** actual explicit file manifests cover all 102 files, with no overlaps, hidden/cache files or optional package directory ownership. Default EN/DE/JA labels and all 35 upstream locale resources pass staged Asciidoctor CLI conversion. Upstream CLI requires explicit inclusion of `attributes.adoc` in the document (setting `lang` alone does not automatically load its label translations); the original selector and core behavior are unchanged. English remains the built-in fallback. Native manpage rendering passes. Full build/test acceptance is still blocked at the original dependency gate.
- **Retest condition:** whenever upstream changes source or label resources, update the exact one-owner manifests and repeat default-only and optional-language conversion; verify signed RPM installation/upgrade and unchanged full upstream regression suite in the intended environment.

### Canonical Ruby gem package name (release 3)

[Work task #443](https://github.com/Nijida-Studio/Daruma-Project/issues/443). No source patch. The RPM names follow the Daruma Ruby naming policy. The upstream gem, CLI, staged file manifests and language boundaries are unchanged. The former names remain versioned compatibility capabilities; obsolete older counterparts are declared without claiming a previously released binary. The original source, source hashes and cache-free staging helper are unchanged. See [release 3](releases.md#2026-3) and [acceptance limits](knownerrors-2.0.26-3.md).
