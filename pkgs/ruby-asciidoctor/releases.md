<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — ruby-asciidoctor

[Work task #426](https://github.com/Nijida-Studio/Daruma-Project/issues/426)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 2.0.26 | 1 | Unpublished; source-only preparation, superseded by release 2 | [#397](https://github.com/Nijida-Studio/Daruma-Project/issues/397), [#430](https://github.com/Nijida-Studio/Daruma-Project/issues/430) |
| 2.0.26 | 2 | Unpublished; language partition verified in staging, superseded by release 3 | [#434](https://github.com/Nijida-Studio/Daruma-Project/issues/434), [#397](https://github.com/Nijida-Studio/Daruma-Project/issues/397) |
| 2.0.26 | 3 | Unpublished; canonical Ruby gem name, stage verified, superseded by release 4 | [#443](https://github.com/Nijida-Studio/Daruma-Project/issues/443), [#397](https://github.com/Nijida-Studio/Daruma-Project/issues/397) |
| 2.0.26 | 4 | Unpublished; upstream Minitest 5.26 backport, superseded by release 5 | [#446](https://github.com/Nijida-Studio/Daruma-Project/issues/446), [#397](https://github.com/Nijida-Studio/Daruma-Project/issues/397) |
| 2.0.26 | 5 | Unpublished; native Rake 13 test harness migration, superseded by release 6 | [#482](https://github.com/Nijida-Studio/Daruma-Project/issues/482), [#397](https://github.com/Nijida-Studio/Daruma-Project/issues/397) |

| 2.0.26 | 6 | Unpublished; modern test graph verified privately, provider RPMs pending | [#511](https://github.com/Nijida-Studio/Daruma-Project/issues/511), [#444](https://github.com/Nijida-Studio/Daruma-Project/issues/444), [#397](https://github.com/Nijida-Studio/Daruma-Project/issues/397) |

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

### 2.0.26-2

**2027-01-01 — Default-language and optional-language package split ([#434](https://github.com/Nijida-Studio/Daruma-Project/issues/434)).** The main manifest explicitly owns 68 files and 17 private directories. It retains the upstream generic selector `attributes.adoc` and EN/DE/JA attributes, and English/German/Japanese READMEs (upstream names the Japanese file `README-jp.adoc`). `asciidoctor-lang` owns 34 files: 32 additional locale attribute files and the French and Simplified Chinese READMEs. It requires the exact matching main package. Shared Ruby directories are not claimed. Source gem and staging helper unchanged; the unused upstream YARD generator configuration `.yardopts` is omitted from the staged binary payload only. No cached `.gem` is included in that payload.

The expanded SPEC's install and supplemental check sections succeeded in private staging. Native Ruby gem activation, manual rendering, and 38 locale-label assertions passed (three default-only, then all 35 with optional resources restored). An independent reconstruction from the actual explicit manifests passed English built-in fallback, default EN/DE/JA selection and optional French selection; all 102 staged files accounted for with no overlap. The original `rake test:all` target and dependencies remain unchanged. The ordinary `rpmbuild -ba` rejected unresolved BuildRequires (14 test gem providers) before build or test assertions; no binary artifact, signing, installation or clean-guest acceptance claimed. Exact SPEC [commit f86f66a](https://github.com/Nijida-Studio/Daruma-Project/commit/f86f66a13c3107f5fb1de0fad93b1cce58d5e038).

SHA-256 (SPEC): `f97d8515b187da24222b3821ec5731bfa3b2e7991bbc8058345ff4f72bc01a24`

#### Artifact checksums (unsigned source-only preparation)

- **`asciidoctor-2.0.26-2.src.rpm`**

  SHA-256: `2faee1cca7ab7925adf0533b3df3fb9e98481f28c442b73b8920e5f0b8502897`

RPM6 verified all five header and payload digests; source RPM unsigned. Contains both pinned original source files, exact SPEC and cache-free staging helper. Use release 2 for future acceptance, which remains tracked in #397.

### 2.0.26-3

**2027-01-01 — Canonical Ruby gem package name ([#443](https://github.com/Nijida-Studio/Daruma-Project/issues/443)).** Rename the unpublished Daruma package to `ruby-asciidoctor` and its optional language subpackage to `ruby-asciidoctor-lang`, keeping the same package Epic [#424](https://github.com/Nijida-Studio/Daruma-Project/issues/424). Earlier release records and source artifact names remain historical. Upstream gem identity `asciidoctor`, original CLI `asciidoctor`, asset paths, source files and shared-directory ownership are unchanged. The main package provides `rubygem(asciidoctor) = 2.0.26` and `asciidoctor = 2.0.26-3`; the optional package provides `asciidoctor-lang = 2.0.26-3` and depends on the exact new main package. Obsoletes apply only to older corresponding package versions. No old binary was accepted or installed; actual upgrade remains untested. The `asciidoctor` capability and executable are retained for existing dependents, including the planned libzypp recipe.

The expanded renamed SPEC installed and performed supplemental native checks in a fresh private stage. CLI gem activation, manual-page rendering, three default-language checks and all 35 locale checks passed (38 label assertions). Both explicit file manifests are byte-identical to release 2: 68 main files and 17 private directories, 34 optional language/README files, all 102 staged files accounted without overlap, no cached `.gem` or hidden build artefacts. A normal `rpmbuild -ba` rejected the same 14 unresolved original test-provider packages before build/test assertions. No binary RPM, signing, installation, clean-guest acceptance or public release claimed.

SHA-256 (SPEC): `c28a8296aea3fefb43a5071513e4b4afbee4969685dae3e0ebd313f04b70f052`

#### Artifact checksums (unsigned source-only preparation)

- **`ruby-asciidoctor-2.0.26-3.src.rpm`**

  SHA-256: `5aa90a079b242d96e3cf236238bbcd89c9e752f00fd5a094ff9e326203f2d9a1`

RPM6 verified all five header and payload digests; source RPM unsigned. Contains both pinned original source files, exact renamed SPEC and unchanged staging helper. Use release 3 for future acceptance, which remains tracked in #397.


### 2.0.26-4

**2027-01-01 — Upstream Minitest compatibility backport ([#446](https://github.com/Nijida-Studio/Daruma-Project/issues/446)).** Apply the one-line test dependency change from [upstream commit a66e9a4](https://github.com/asciidoctor/asciidoctor/commit/a66e9a4e22113cd28da492b4a00701be3c80778f), adapting only unchanged neighboring context to the pinned release. RPM BuildRequires are now Minitest >=5.26.0 and <5.27, matching the gemspec. No change to other providers, assertions, test targets, original gem payload, locale partition or runtime code. Both original source hashes remain unchanged. The backport applied exactly at fuzz zero; complete source-tree comparison confirms precisely one changed line. Isolated RPM preparation succeeded; the ordinary full `rpmbuild -ba` rejected 14 unresolved test-provider packages (exit 11), before any original test assertions. No binary RPM, signing, installation, clean-guest acceptance or public release claimed.

SHA-256 (SPEC): `77b618e301bb0e98debcc1bd1705f26750774fdad916964ddcc1d532ad54c145`

SHA-256 (original upstream patch): `00fd8e3b123dd4962de9f659029caee0a6446eb6bf4b0dcb98bee841f4ae9f20`

SHA-256 (release-context backport): `95d84f5633bbac2b301fdbe15d3df118f06b251f375610e87696fe77ac573979`

#### Artifact checksums (unsigned source-only preparation)

- **`ruby-asciidoctor-2.0.26-4.src.rpm`**

  SHA-256: `6c72e76a848177848dfc68617142bb979b08f504bee31e0326127d04c0704443`

RPM6 verified all five header and payload digests; source RPM unsigned. Contains both pinned original source files, exact SPEC, unchanged staging helper and the backported patch. Use release 4 for future acceptance, which remains tracked in #397.

### 2.0.26-5

**2027-01-01 — Native Rake 13 regression harness migration ([#482](https://github.com/Nijida-Studio/Daruma-Project/issues/482)).** Adapt the Rake-only change from [upstream commit 77ecfcd](https://github.com/asciidoctor/asciidoctor/commit/77ecfcd25ef4e462d60358f7071763fb46d7bdba) to the R4 gemspec, extending the upstream `~>13.3.0` range to `>=13.3.0,<14` for Daruma's bundled 13.4.2. BuildRequires use the actual owning Ruby package (`ruby >=4.1.0-2,<4.2`), not nonexistent standalone Rake RPM capabilities. The local offline Bundler profile pins 13.4.2 and checks the loaded gem version and path. No regression assertions, target, runtime payload, original source, or other test requirements changed. Complete original-source comparison found exactly the two development dependency lines from R4 and R5. Source preparation and unsigned source RPM succeeded; all five digests verified. Isolated offline Bundler activation of bundled Rake 13.4.2 succeeded. Ordinary `rpmbuild -ba` rejected 11 unresolved test-provider names (exit 11) before original tests; no binary RPM or acceptance claim. Retains #397/#444 gates.

SHA-256 (SPEC): `c9dfc7309b3dd82e7a70f1b0ed523b63442bd0324537d21abf0b0e2c83725bdf`

SHA-256 (official upstream Rake patch): `928e5dc968d64d9c4b342529aa29e1f44def7449c1a8f036efe494ffbfe8c853`

SHA-256 (Daruma Rake 13 backport): `0fad821ecf8784f9805da01dc5edc24f7cbf02b1870e0c16040e7ebec1a46065`

#### Artifact checksums (unsigned source-only preparation)

- **`ruby-asciidoctor-2.0.26-5.src.rpm`**

  SHA-256: `c7c835fce3f4d3d9280a3a7f30746e0690f5faaf5f9b4d3de3ec26fb1687a29b`

Source RPM includes both unchanged original source files, exact SPEC, staging helper and both test-only patches. Release 5 is superseded by release 6.

### 2.0.26-6

**2027-01-01 — Modern test-provider compatibility ([#511](https://github.com/Nijida-Studio/Daruma-Project/issues/511)).** Preserve the published gem and unchanged tests. Backport the [Cucumber Rake harness update](https://github.com/asciidoctor/asciidoctor/commit/6e44227b8f073e1e1b72464b488bf0a7541a3d2e) and later [Cucumber 11 update](https://github.com/asciidoctor/asciidoctor/commit/ee228be7e93c97ca5ff1f230987dabce5daa9f3b), along with maintained development dependency ranges. The [patch notes](patches.md) distinguish upstream changes and Daruma-only range selections. Three source files differ from v2.0.26 (gemspec, Gemfile and Cucumber Rake task); runtime files and original tests are unchanged.

Private native Ruby 4.1 acceptance feasibility used Cucumber 11.1.1, concurrent-ruby 1.3.8, Erubi 1.13.1, Haml 6.4.0, Nokogiri 1.20.0, Slim 5.2.2, Temple 0.10.7, Tilt 2.10.0, Rouge 5.1.0, AsciiMath 2.0.6, CodeRay 1.1.3, open-uri-cached 1.0.0, Minitest 5.26.2, Rake 13.4.2 and net-ftp 0.3.9. The original `rake test:all` passed twice: 2,766 unit tests / 5,687 assertions and 58 scenarios / 180 steps; zero failures, errors or skips. The second pass used the actual R6 source-derived offline Bundler profile. Nokogiri was compiled against Daruma libxml2 2.15.4 and libxslt 1.1.45; native XML and dynamic linkage confirmed. No host gem or RPM installation. Ordinary RPM build correctly rejected 11 unresolved direct provider package names before build (exit 11). The new source RPM includes the unchanged published gem and source, three test-only patches and unchanged stage helper.

SHA-256 (SPEC): `9ffc08390814d31ac3d8d040f720f9eac6b9c6e9f23375243f17bc79a3b928d9`

SHA-256 (modern test-provider patch): `bc17e6b66ddfccb607376542ff01659565d960f6f4424da491b965609823cc78`

#### Artifact checksums (unsigned source-only preparation)

- **`ruby-asciidoctor-2.0.26-6.src.rpm`**

  SHA-256: `4a72bf0b2a4d61a1f5af2f266fb0d920554f4f9183c4eb402b6433f64d03b986`

All five RPM6 digests passed; no OpenPGP signature is present. No binary RPM, local signed installation, clean-guest acceptance or public release yet.
