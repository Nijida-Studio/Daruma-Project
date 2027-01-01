<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — ruby

[Work task #441](https://github.com/Nijida-Studio/Daruma-Project/issues/441)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 4.1.0 | 1 | Historical bootstrap, locally installed | [#158](https://github.com/Nijida-Studio/Daruma-Project/issues/158) |
| 4.1.0 | 2 | Migration candidate, building | [#440](https://github.com/Nijida-Studio/Daruma-Project/issues/440) |

## Source provenance

- Official source: https://cache.ruby-lang.org/pub/ruby/4.1/ruby-4.1.0.tar.xz. Exact archive retained from verified bootstrap; no unsupported detached signature claim.

  SHA-256: `8376efd7f7bc01d7ab3af91da06f84eac2116092a06f1d01123eef4c0aba0236`

- Six pinned official RubyGems RSpec closure archives are independently checked in the [SPEC](ruby.spec). All seven source hashes and existing helper matched before build.
- Historical bootstrap SPEC: [drm-ruby.spec](../drm-ruby/drm-ruby.spec), SHA-256 `09bc1d0028a9f6474abe49ae480e4ffd7e1e52f6814b5803656a7b44223c9a17`.
- Current migration SPEC build commit `199fc392e97b1398a3f9c32f4059d84f85721f75`; SHA-256 `9893cd66c4ecfbb2d8226e348f7dfa9c93b6cf8ec563f49f687754a5878b2693`.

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

2027-01-01: migration to upstream name and versioned legacy Provides/Obsoletes. Separate static-devel, doc and debugsrc outputs. Runtime prefix and feature switches unchanged. Removed 39 copied bundled .gem cache archives only in BUILDROOT; retain cache directory, installed bundled code and metadata. Exact source, normal DBS all original tests; no additional SRPM replay. Build pending.
