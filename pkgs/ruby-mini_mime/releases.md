<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — ruby-mini_mime

[Work task #518](https://github.com/Nijida-Studio/Daruma-Project/issues/518)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 1.1.5 | 1 | Locally signed, installed and verified | [#516](https://github.com/Nijida-Studio/Daruma-Project/issues/516) |

## Source provenance

[Official tag v1.1.5](https://github.com/discourse/mini_mime/tree/v1.1.5), annotated unsigned tag `03f3cc946a383c1a5b04715bb6841bcb563c56a1`, commit `ad29352bf7b8fa547ea3058f2e97f3e8496f034a`. All 19 published [RubyGems files](https://rubygems.org/gems/mini_mime/versions/1.1.5) match the exact tag byte-for-byte; published gem checksums verified. 1.1.5 is the latest published release compatible with Cucumber 11's ~>1.1 requirement; a newer main-branch version change does not constitute a published compatible release.

**mini_mime-1.1.5.tar.gz**

SHA-256: `920dcec03f599d654bed03a465801d85a3c4d9691c97fd5dc67ace013c1ad60e`

**mini_mime-1.1.5.gem**

SHA-256: `8681b7e2e4215f2a159f9400b5816d85e9d8c6c6b491e96a12797e798f8bccef`

The two fixed release-date functional test inputs are official published [MIME::Types](https://rubygems.org/gems/mime-types/versions/3.5.0) and [MIME::Types data](https://rubygems.org/gems/mime-types-data/versions/3.2023.0808); neither is a binary RPM or runtime dependency.

**mime-types-3.5.0.gem**

SHA-256: `5d9c39f04074b5b545aea4f6fa853160daf30070c6fd8c9fbb999779afb725e9`

**mime-types-data-3.2023.0808.gem**

SHA-256: `aad85663d2607e1f4b84e4b6aacff78ba3733bb958ee93189205e63f4f8ded9f`

## Release records

### 1.1.5-1

**2027-01-01 — Initial native packaging ([#516](https://github.com/Nijida-Studio/Daruma-Project/issues/516)).** Original runtime and both published databases unchanged. Native DBS completed; the original Rake functional suite and the identical staged and separately extracted test files each passed with Minitest 5.26.2 and 6.1.0 (9 runs, 23 assertions per profile, 0 failures, errors or skips). Exact release-date reference parity runs rather than the reduced eight-test suite that omits comparison. Current-data parity fails even after upstream database regeneration; see the known-errors record. Eleven main paths and three document paths, disjoint, no shared directory ownership, hidden development files or gem cache. No historical comparator appears in either binary. Five unsigned digests verified on each RPM.

**SPEC**

SHA-256: `b666928c62b21f414b2566dc9bfccfac7b25f0e960bf673fa4a03b9c23ead878`

#### Artifact checksums (unsigned)

- **ruby-mini_mime-1.1.5-1.noarch.rpm**

  SHA-256: `7c51f08624c32cf9fef752683e9d925e5211242dc08bcd49a2474d45bff2cd40`

- **ruby-mini_mime-doc-1.1.5-1.noarch.rpm**

  SHA-256: `bc13e9729134f90410266b8343078cb42fb2b4326ef103df80b5c0635e4f5489`

- **ruby-mini_mime-1.1.5-1.src.rpm**

  SHA-256: `570271e1adcd4556f6995af99877b3096c32278b701420d8164d14f23705e628`

**2027-01-01 — Local signed installation.** Both exact binary RPM candidates were signed by the local Daruma build key, verified against the trusted installed RPM keyring and installed by the ordinary RPM6 test and actual transaction. Inventory changed only by the two new packages; RPM and database verification passed. The installed gem provides `rubygem(mini_mime) = 1.1.5`; the original database has the expected file owner. Both complete original installed functional profiles passed (9 runs, 23 assertions, zero failures, errors or skips). The historical comparator gems are not system-wide installed.

- **ruby-mini_mime-1.1.5-1.noarch.rpm** (signed local copy)

  SHA-256: `1a7a502227169153332eb9f05e064953297a0f0cb47d1f84e379fd6c9d6a6c40`

- **ruby-mini_mime-doc-1.1.5-1.noarch.rpm** (signed local copy)

  SHA-256: `33bd9a0eb2410b9debd58b5c75c7ee30b72de67e0d2fdf2da8f3a10670d30249`
