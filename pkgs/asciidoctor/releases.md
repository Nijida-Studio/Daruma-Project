<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — asciidoctor

[Work task #426](https://github.com/Nijida-Studio/Daruma-Project/issues/426)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 2.0.26 | 1 | Unpublished; source-only preparation, binary acceptance pending | [#397](https://github.com/Nijida-Studio/Daruma-Project/issues/397), [#430](https://github.com/Nijida-Studio/Daruma-Project/issues/430) |

## Source provenance

- [Official GitHub release v2.0.26](https://github.com/asciidoctor/asciidoctor/releases/tag/v2.0.26), annotated tag object `edf57ea1eaba0911ac55e363395021713ae7055f`, commit `0b99b39c9df884d4aec13bba45f03cdbab505769`, tree `13562782778928e43bbae8c7a81917d4aeb1067f`. The tag is unsigned; no cryptographic author signature is claimed. Original archive: `https://github.com/asciidoctor/asciidoctor/archive/refs/tags/v2.0.26.tar.gz`.

  SHA-256: `25c22b934bc0ae2448f2d73d4b2eba0c59e0521cf5e893fb0b0ad54a461bf066`

- [Official RubyGems version 2.0.26](https://rubygems.org/gems/asciidoctor/versions/2.0.26), gem archive `https://rubygems.org/gems/asciidoctor-2.0.26.gem`; SHA-256 corroborated by the official RubyGems API. All 99 upstream gem metadata-listed payload files matched the pinned GitHub archive. No independent upstream signature claimed.

  SHA-256: `16e3accf1fc206bbd6335848649d7fd65f31d2daa60d85af13d47a8ee4b071c1`

## Release records

### 2.0.26-1

**2027-01-01 — Initial native preparation.** Official source and gem packaged as inputs to a noarch SPEC, with fixed Daruma Ruby 4.1 runtime and native wrapper. Isolated gem installation, activation with native Ruby's bundled logger, and actual libzypp manpages `zypp-NameReqPrv.1`, `zypp.conf.5` and `locks.5` rendered through Asciidoctor and mandoc. The original `rake test:all` entrypoint did not execute its test assertions because prerequisites were missing. The first SRPM contains source and initial packaging helper; no binary RPM was produced. Initial SPEC [commit cd5bf5b](https://github.com/Nijida-Studio/Daruma-Project/commit/cd5bf5b11a04858625b4e5bcb3d1fdc9c795a3ee).

SHA-256 (initial SPEC): `ef4879c7468485295c48954e8f7f870bcc759cc9c914b0411058a764948fc60f`

#### Artifact checksums (initial unsigned source-only preparation)

- **`asciidoctor-2.0.26-1.src.rpm`**

  SHA-256: `e97bb5c3e4829268091eda39cf0b7660d70f71741712eb54edc5bfe5f56da105`

**2027-01-01 — Revised, still unpublished preparation (#430).** Remove only the redundant staged 284,672-byte `cache/asciidoctor-2.0.26.gem` from the prospective binary payload and its `%files` entry. The authenticated Source1 remains in the SRPM. Original source, test BuildRequires, assertions and ordinary test target unchanged. Fresh revised staging succeeded with no `.gem` archive in the stage; native gem activation, HTML conversion and rendered manpage passed. SPEC parses and source-only RPM built, with the same version/release because no binary package had been released or installed. Exact recipe [commit 58f7a8b](https://github.com/Nijida-Studio/Daruma-Project/commit/58f7a8bacf4613e73ffec851c9b4480ffcdb8eb1).

SHA-256 (revised SPEC): `7da832c0c3984b580ec02eb50766212574e34f2cce7d943a3dcd56ad888654f9`

#### Artifact checksums (revised unsigned source-only preparation)

- **`asciidoctor-2.0.26-1.src.rpm`**

  SHA-256: `dc7ea5581e3d351a1ff24239d4ae5dcc05e85cfe9d2e17aff952929147defe67`

Five RPM6 digest checks passed; no OpenPGP signature is present. The SRPM includes both original upstream source files, the revised SPEC and staging helper. Use the revised preparation for the future acceptance build rather than the earlier same-NEVRA SRPM. No binary artifact, signing, installation, clean-guest acceptance, or public release confirmed.
