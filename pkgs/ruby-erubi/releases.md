<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — ruby-erubi

[Work task #502](https://github.com/Nijida-Studio/Daruma-Project/issues/502)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | --- | --- | --- |
| 1.10.0 | 1 | Locally signed, installed and verified | [#500](https://github.com/Nijida-Studio/Daruma-Project/issues/500) |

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
