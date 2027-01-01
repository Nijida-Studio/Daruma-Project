<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — ruby-erubi

[Work task #502](https://github.com/Nijida-Studio/Daruma-Project/issues/502)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | --- | --- | --- |
| 1.10.0 | 1 | Locally signed, installed and verified | [#500](https://github.com/Nijida-Studio/Daruma-Project/issues/500) |
| 1.13.1 | 1 | Locally signed, installed and verified | [#513](https://github.com/Nijida-Studio/Daruma-Project/issues/513) |

## Source provenance

[Official tag 1.10.0](https://github.com/jeremyevans/erubi/tree/1.10.0) is annotated unsigned tag `756517840d45cadd21747c7cd581d77b241ea569`, commit `d81b977f907e99fa7308df31427a5ba5c5f444ea`. All six files in the [published RubyGems archive](https://rubygems.org/gems/erubi/versions/1.10.0) match the exact tag byte for byte. Published gem SHA-256 verified; no independent signer-key claim.

**erubi-1.10.0.tar.gz**

SHA-256: `7405e1bc12a65590080d01fba845aad8566bb22dfe089e38a0355e20b6bce470`

**erubi-1.10.0.gem**

SHA-256: `543802c294f917653feb650e0e77cbc33018cdb2da7910294aa80220c7a78826`

## Release records

### 1.10.0-1 — 2027-01-01

Regular native DBS build completed with Ruby 4.1.0, Rake 13.4.2 and RDoc 8.2.0. Original CI `rake spec`, staged RPM and independently extracted RPM payload each pass on Minitest 5.26.2 and 6.1.0: 33 runs and 71 assertions per profile, zero failures/errors/skips. Eight main and three doc paths, disjoint, no cache archive, no other gem runtime dependencies. All five internal digests verified on each unsigned RPM/SRPM; The separately recorded local signing step followed this unsigned build.

**ruby-erubi.spec**

SHA-256: `e33f3d0ef084ed2d23dadca1dceffa122f81a573dbcefbd526c50e23bb7c10c3`

**ruby-erubi-1.10.0-1.noarch.rpm**

SHA-256: `9e039338f1c21ab41f7ef8bf37083657d3cdf75a3cb24dfbf6c57e4e9e621824`

**ruby-erubi-doc-1.10.0-1.noarch.rpm**

SHA-256: `7f9721197922457571bcdff7a5c9ed9748d3a49d235cac31311dfc967bbfeb5b`

**ruby-erubi-1.10.0-1.src.rpm**

SHA-256: `356092dd6c73dc6bbc4b387814b3a4669e710296ac45850b7485476fdab56e86`

#### Local signed installation — 2027-01-01

Both binary RPMs were signed with the local Daruma build key, fingerprint `3F803D27AC0044D69DE9081DBE712D95F2DC3C52`. All five digests and trusted signatures, regular transaction test, installation, `rpm -V` and `rpmdb --verifydb` passed. Only the two approved Erubi RPMs were added. Installed original suite with both Minitest 5.26.2 and 6.1.0: 33 runs, 71 assertions each, zero failures/errors/skips. No clean-guest acceptance or public release claimed.

**ruby-erubi-1.10.0-1.noarch.rpm (signed)**

SHA-256: `4f64ceb1d29168eb93970425c7d7be329682907164d581a62f294eaf39da2f30`

**ruby-erubi-doc-1.10.0-1.noarch.rpm (signed)**

SHA-256: `316a32c0f1ad2b69f06ec4899ae1bf9291acb2f00732eaab9e156c1cf9fb487f`

### 1.13.1-1

**2027-01-01 — Maintained provider update ([#513](https://github.com/Nijida-Studio/Daruma-Project/issues/513)).** Official [annotated tag 1.13.1](https://github.com/jeremyevans/erubi/tree/1.13.1) `9b7551df9630d4b0fdb1e52f6f9a6ec916bc531a`, commit `f1a0fb5bfb2a2604c0cf850d3c960bfc458421b6`, unsigned. All seven files in the [published gem](https://rubygems.org/gems/erubi/versions/1.13.1) match the pinned tag byte-for-byte. The upstream Rake fix is included; historical R1.10.0 patch is no longer applied. Original CI Rake task and staged/extracted RPM checks all passed separately on Minitest 5.26.2 and 6.1.0: 100 runs, 173 assertions per execution; zero failures, errors or skips. One additional library file, capture_block.rb, is explicitly owned. Main and doc have nine and three paths respectively, no overlaps, shared Ruby directory ownership or cache archives. All five digests on each candidate verified; no signatures yet. The installed 1.10.0-1 remains unchanged.

**erubi-1.13.1.tar.gz**

SHA-256: `451541e944eba5c25d02cca9fff2fdc5ee66bbacfb8c8c20e6384bf860579569`

**erubi-1.13.1.gem**

SHA-256: `a082103b0885dbc5ecf1172fede897f9ebdb745a4b97a5e8dc63953db1ee4ad9`

**SPEC**

SHA-256: `5984cf48a835cc3a6a74f43ea9b6462a8f7561e8c96c57276b9f318f9bf9b34f`

#### Artifact checksums (unsigned)

- **ruby-erubi-1.13.1-1.noarch.rpm**

  SHA-256: `435fba7d210469aa7f545c301446093cc5482f682ea622413211193d9554a65a`

- **ruby-erubi-doc-1.13.1-1.noarch.rpm**

  SHA-256: `5ff520ab94c94763966cc07de748cf9368f7c1cf9439479e55a90a8f32dca6c0`

- **ruby-erubi-1.13.1-1.src.rpm**

  SHA-256: `96209c5a5f0e9914cca5b138579033a75a86166dcf99925a124fdb2bb4ff3196`

**2027-01-01 — Local signed upgrade.** Both exact binary RPM candidates were signed by the local Daruma build key, verified against the trusted installed RPM keyring (all five digests and signature), and upgraded through the ordinary RPM6 test and actual transaction. Inventory changed only the two Erubi 1.10.0-1 packages to 1.13.1-1. RPM verification and database check passed. The installed gem provides `rubygem(erubi) = 1.13.1`; capture_block.rb has the expected owner. The unchanged original suite passed against the actual installed gem under both Minitest profiles, 100 runs / 173 assertions each, 0 failures, errors or skips.

- **ruby-erubi-1.13.1-1.noarch.rpm** (signed local copy)

  SHA-256: `6f5559038548fc590125703e341a55cc93f9acefece2b80cc37fc42044f422c2`

- **ruby-erubi-doc-1.13.1-1.noarch.rpm** (signed local copy)

  SHA-256: `a351a8a48d78c62d26382c2ca7d03f08306dc2e834d6e67777594150768829d4`
