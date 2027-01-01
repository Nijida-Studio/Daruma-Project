<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — ruby-erubi

[Work task #501](https://github.com/Nijida-Studio/Daruma-Project/issues/501)

## Source patches

### Patch0 — erubi-1.10.0-rake13-ci.patch

**Symptom:** The original CI Gemfile rejects native Rake 13.4.2.

**Root cause:** Historical CI constrained Rake to less than 10 for all Ruby versions.

**Correction:** Backport [upstream 7fedb8c](https://github.com/jeremyevans/erubi/commit/7fedb8c9657a2ca3bd1269b6695a2ea059690d29), adapting the filename to the actual historical `.travis.gemfile`. Retain the old constraint on Ruby <2.4; permit current Rake on later Ruby. No application source or functional tests are altered.

**Affected:** Test harness / upstream compatibility (PB).

**Ownership and upstream status:** Upstream fix already exists; Daruma applies the narrow historical backport for the version required by Asciidoctor.

**Verification:** Zero-fuzz application; two original native Rake profiles each 33 runs, 71 assertions, zero failures/errors/skips.

**Retest/removal condition:** Remove when updating to a source version carrying the upstream change; verify both Minitest profiles.

SHA-256: `45dbd0b875c9ce670f9777a1f706170570306ba6529155fd68a2a1ff3aa0e62e`

### 1.13.1 — upstream fix included

The historical Patch0 is retained for 1.10.0 only. The official 1.13.1 source uses .ci.gemfile and already contains the conditional Rake constraint, so no active source patch is needed. The unchanged original tests passed on both native Minitest versions with 100 runs and 173 assertions each.

## Daruma packaging and test harness

RDoc is explicitly declared in a private test Gemfile because the unchanged upstream Rakefile loads `rdoc/task`, formerly implicitly available but no longer a default gem in Ruby 4.0+. Test profiles select installed Minitest 5.26.2 and 6.1.0 and native Rake 13.4.2, RDoc 8.2.0 and Minitest global expectations 1.0.2. The source suite, staged and independently extracted gem passed unchanged. The real published metadata and library files are preserved. No cache archives, hidden/transient files or shared directory ownership; original Rakefile is kept in source RPM only, not runtime. Documentation and license paths are explicit. Additional warning/coverage targets are not part of the original CI default; their providers are not installed.
