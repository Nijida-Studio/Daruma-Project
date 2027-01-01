<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — ruby

[Work task #441](https://github.com/Nijida-Studio/Daruma-Project/issues/441)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 4.1.0 | 1 | Historical bootstrap, locally installed | [#158](https://github.com/Nijida-Studio/Daruma-Project/issues/158) |
| 4.1.0 | 2 | Initial rejected; corrected native build/audit passed, locally signed and installed 2027-01-01, unpublished | [#440](https://github.com/Nijida-Studio/Daruma-Project/issues/440) |

## Source provenance

- Official source: https://cache.ruby-lang.org/pub/ruby/4.1/ruby-4.1.0.tar.xz. Exact archive retained from verified bootstrap; no unsupported detached signature claim.

  SHA-256: `8376efd7f7bc01d7ab3af91da06f84eac2116092a06f1d01123eef4c0aba0236`

- Six pinned official RubyGems RSpec closure archives are independently checked in the [SPEC](ruby.spec). All seven source hashes and existing helper matched before build.
- Historical bootstrap SPEC: [drm-ruby.spec](../drm-ruby/drm-ruby.spec), SHA-256 `09bc1d0028a9f6474abe49ae480e4ffd7e1e52f6814b5803656a7b44223c9a17`.
- Initial migration SPEC build commit `199fc392e97b1398a3f9c32f4059d84f85721f75`; SHA-256 `9893cd66c4ecfbb2d8226e348f7dfa9c93b6cf8ec563f49f687754a5878b2693`.
- Corrected SPEC build commit `3d6f3e3253cef3fa6227d7a8a66c2fbbac722655`; SHA-256 `492480d4cca07c04b96cab80c0ae644c00ff755ff2322cddba69bd5462cdfdc2`.
- Upstream interpreter revision reported by native build: `149c31e378` (2026-12-25).

## Release records

### 4.1.0-1

2026-12-27: historical bootstrap [#158](https://github.com/Nijida-Studio/Daruma-Project/issues/158), regular DBS and separate extracted SRPM verification passed. Regular build: bootstrap 2,163 pass; tool 319 tests, 11 skips; test-all 42,479 tests, 185 skips; isolated username test 1 pass; RubySpec 3,479 files and 33,911 examples; syntax-suggest 171 examples; YJIT/ZJIT 205 tests, 1 skip. Zero unexpected failures/errors. Installed three historical RPMs with native runtime, C extension, shared/static embedding, RubyGems/Bundler and 100 matching Mach-O/dSYM pairs verified. No public release implied.

#### Artifact checksums

- **`drm-ruby-4.1.0-1.aarch64.rpm`**

  SHA-256: `78135d80173b5740845dc0399109e1195816ac41f392532a162f469d913bfd7f`
- **`drm-ruby-devel-4.1.0-1.aarch64.rpm`**

  SHA-256: `645417db60d06d54c8528a04ea3b3795e94fde3bd78d55091b9ac689eb5272bc`
- **`drm-ruby-debug-4.1.0-1.aarch64.rpm`**

  SHA-256: `88bcf64c8c6dcad44e360d56288256eb033b99cdfac5dc991e38f606008ff8a1`
- **`drm-ruby-4.1.0-1.src.rpm`**

  SHA-256: `f9560c0fa73f6fbb6238ed651a713283418a36371014ba4860d14040af7c52d2`

### 4.1.0-2

2027-01-01: migration to upstream name and versioned legacy Provides/Obsoletes. Separate static-devel, doc and debugsrc outputs. Runtime prefix and feature switches unchanged. Removed 39 copied bundled .gem cache archives only in BUILDROOT; retain cache directory, installed bundled code and metadata. Exact source, normal DBS all original tests; no additional SRPM replay. Initial normal build exit 0. Bootstrap 2,163 pass; tool 319 tests, 1,504 assertions, 11 skips; test-all 42,504 tests, 8,962,661 assertions, 186 skips; separate username 1 test, 3 assertions; RubySpec 3,479 files, 33,911 examples, 384,122 expectations, 0 tagged; syntax-suggest 171 examples; dedicated YJIT/ZJIT 205 tests, 8,699 assertions, 1 skip. Zero failures/errors. Six binary RPMs and SRPM, all five digest checks valid; unsigned. Private audit exit 0 for intended inspection of this **rejected** candidate: 82 gems individually activated; private local gem installation and Bundler lock/check/require; interpreter, YJIT and ZJIT independently return 338350; native C extension and explicitly linked shared/static embedding; actual English, German fallback and Japanese IRB locales; 100 strict code-verified ARM64 Mach-O and corresponding dSYM UUIDs; 1,628 debug source files, including 1,502 byte-identical direct upstream archive paths; package-only LLDB core and BigDecimal source lookup. No unwanted runtime paths or duplicate ownership. Raw shared pkgconf consumer reproducibly failed because the historical .pc omitted its own nonstandard library path. Do not install or mix this artifact set.

#### Artifact checksums (rejected initial build)


- **`ruby-4.1.0-2.aarch64.rpm`**

  SHA-256: `52f70a1f6c1b0364ea60ca26a04a5c37c6ec2188d5e169cc12390e5cf82ef971`
- **`ruby-debug-4.1.0-2.aarch64.rpm`**

  SHA-256: `2a38e67e25ef95229ad4f37c90895cb63cee83171615f6302ccadfdfe5e9ade0`
- **`ruby-debugsrc-4.1.0-2.aarch64.rpm`**

  SHA-256: `c8148fbead0bb07648cd8212feefe557424f3b35f2112c3430da4a598b4a9a26`
- **`ruby-devel-4.1.0-2.aarch64.rpm`**

  SHA-256: `1c1bd905e14d98d09102175ee95cee4081013044c84eb0975d6c96b0935997fe`
- **`ruby-doc-4.1.0-2.aarch64.rpm`**

  SHA-256: `0fc8ffbd3e034aba64ab2e65154280201755c6a83039517eea8957dc00d90fdd`
- **`ruby-static-devel-4.1.0-2.aarch64.rpm`**

  SHA-256: `430a404d68f7b75b2ff7aabc9a5859812964a23988d4e9f3d126d55e632ad72d`
- **`ruby-4.1.0-2.src.rpm`**

  SHA-256: `041f9b31b0dee6c9a04c996ccbb266830a88182c2adc196bf2f70d1b02ba6799`


#### Corrected build (2027-01-01)

The same unpublished release is being rebuilt with a narrow shared `ruby-4.1.pc` prefix-library-path correction and new optional `ruby-static-4.1.pc` in static-devel. Raw staged native embedding probes are added after all original upstream tests. Private copies already link and run correctly; final corrected normal build and extraction audit passed. Corrected build and audit logs, SHA-256 respectively `a00f5c7e4eb49c1fa45bb8f33c2c978830bb0386149495a93d96ce5e37769037` and `161e4faddb19a28a377157f7ad809d73297165f3e667cf2958ac9f1756852c37`.

Original upstream test results (all unexpected failures/errors zero):

- PASS all 2163 tests
- 319 tests, 1504 assertions, 0 failures, 0 errors, 11 skips
- 42492 tests, 8964380 assertions, 0 failures, 0 errors, 186 skips
- 1 tests, 3 assertions, 0 failures, 0 errors, 0 skips
- 3479 files, 33911 examples, 376102 expectations, 0 failures, 0 errors, 0 tagged
- 171 examples, 0 failures
- 205 tests, 8699 assertions, 0 failures, 0 errors, 1 skips


Additive raw shared/static pkgconf staged checks passed; extracted candidate repeats both using only raw metadata flags and staged prefix, with correct native dylib/archive linkage and execution. All five RPM digest fields valid; unsigned. Private audit verified 82 individual gems activate with empty cache; native extension, explicit and raw pkgconf shared/static C, interpreter/YJIT/ZJIT 338350 with exact enabled states, offline local gem and Bundler lock/check/require, actual IRB English/German fallback/Japanese, two compressed man pages and package-only ri Array documentation. No duplicate owned paths or hidden/transient runtime files. All 100 signed ARM64 Mach-O and corresponding dSYM UUIDs match. Package-only LLDB core main.c and bundled BigDecimal source lookup succeeded. Exact corrected SPEC and eight source members recovered from source RPM, no replay. No host package transaction or publication performed in this work.

Payload manifest entries: ruby 3625, ruby-debug 932, ruby-debugsrc 1932, ruby-devel 215, ruby-doc 13373, ruby-static-devel 2. Debugsrc source archive path matches 1502 byte identical 1502 generated/changed []. Verified 100 native signed Mach-O+dSYM UUID pairs; provider owners ['drm-gmp', 'drm-libffi', 'drm-libyaml', 'drm-openssl', 'drm-zlib'].

#### Artifact checksums (corrected build only)

- **`ruby-4.1.0-2.aarch64.rpm`**

  SHA-256: `3088df17c83b1445399ef771956e843b31c2f4b0c656a177b678a2a52433cddc`
- **`ruby-debug-4.1.0-2.aarch64.rpm`**

  SHA-256: `52ad49b4cdaf25580f216d5d31ee391465e9c5ea6b928a34cfce2c179e7cc9cb`
- **`ruby-debugsrc-4.1.0-2.aarch64.rpm`**

  SHA-256: `7da30ad9315d62e4b052dfb877209c91d1005964d236345da78c7553ce607cf4`
- **`ruby-devel-4.1.0-2.aarch64.rpm`**

  SHA-256: `218081f4b866a2892dc63ff121aa1c8503f6cae732e7a6cd228da4f64f31a5a5`
- **`ruby-doc-4.1.0-2.aarch64.rpm`**

  SHA-256: `2de3efe93a6ff26115748997e5fd366e3843ef05c83e65425f1a33fea424d5f4`
- **`ruby-static-devel-4.1.0-2.aarch64.rpm`**

  SHA-256: `2322b3d33eec813972a7f50c22cd741f322e8d1a52f35694724b4aeac647c739`
- **`ruby-4.1.0-2.src.rpm`**

  SHA-256: `14c4073b3ac3f049fdfb4d1bd72f9b4ef799b2f8ef0cd6dc68c11029d08cb21f`

#### Local installation (2027-01-01)

All six exact corrected binary RPMs were signed with the existing local Daruma build key, verified against the trusted RPM keyring and installed after a successful ordinary upgrade transaction test. Only three predecessor `drm-ruby` RPMs were replaced by six new packages. All package verification and RPM database integrity checks passed; old main/devel/debug capabilities resolve to the new packages. Actual installed Ruby 4.1.0, RubyGems/Bundler 4.1.4, JSON/logger/BigDecimal/OpenSSL/Psych and both JITs passed native smoke checks. There are 82 gemspecs; Ruby owns common RubyGems cache/gems/specifications directories and no cached `.gem` files are installed. Raw installed `ruby-4.1` and `ruby-static-4.1` pkgconf flags compiled and ran native C consumers; static consumer has no libruby dylib linkage. Installed dylib/dSYM UUID `2C1EBF9C-4D46-3E2B-9CC1-8B0B261EEA41` matches; LLDB listed the installed `eval.c` at `ruby_init` without source mapping or process launch. Clean-guest acceptance and public release remain pending.

#### Artifact checksums (locally signed binary RPMs)

- **`ruby-4.1.0-2.aarch64.rpm`**

  SHA-256: `aeba75d24627eb72c52fe3bee9123ae99767fcddcd2fac5b653edc51d806317c`

- **`ruby-debug-4.1.0-2.aarch64.rpm`**

  SHA-256: `d07ea81a90fa96db0c631b2cdbdf970e6c18a17109b77c3f31d846c9fddebd3e`

- **`ruby-debugsrc-4.1.0-2.aarch64.rpm`**

  SHA-256: `c0a88a86a1e3b2d1e6fa922488a713eef0c1596e7e918c2173a1bdc554714f84`

- **`ruby-devel-4.1.0-2.aarch64.rpm`**

  SHA-256: `de1d83ad3f5f73104a91fa2eb655f8869aa20a315d98a7b19b0d8fcae5f57e86`

- **`ruby-doc-4.1.0-2.aarch64.rpm`**

  SHA-256: `9a135f62f22b673d0dc7447bddb725613852f6c77518b32bb0e98db9d45b9b5c`

- **`ruby-static-devel-4.1.0-2.aarch64.rpm`**

  SHA-256: `f448251171667262a8a9fa384e237b1874fbcad4c2400b23aea845024f778e3f`
