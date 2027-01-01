<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — ruby-bacon

[Work task #495](https://github.com/Nijida-Studio/Daruma-Project/issues/495)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | --- | --- | --- |
| 1.2.0 | 1 | Locally signed, installed and verified | [#493](https://github.com/Nijida-Studio/Daruma-Project/issues/493) |

## Source provenance

Official [1.2 tag](https://github.com/chneukirchen/bacon/tree/1.2), commit `c3cb30491909789471d9947fbfe9517809fd2321`. 13 identical files in the release gem and source tag; 2 generated documentation files (`ChangeLog`, `RDOX`) are published only in the gem. SHA-256 verified against the downloaded official source and published RubyGems metadata. No independent signer-key claim.

**bacon-1.2.0.tar.gz**

SHA-256: `4c16cefe2a638a181852efbe9e61321ab58269b0c8702e633ba1e74c6377033c`

**bacon-1.2.0.gem**

SHA-256: `51d52d72a61729668ade581fe68fb10b9654027d2ac73203fbbcae73647b06b8`

## Release records

### 1.2.0-1 — 2027-01-01

Native DBS, Ruby 4.1.0; original upstream CI 50 tests, 408 assertions, no failures/errors; staged and independent extracted executable consumer each passes 1 test / 1 assertion. No source patches, no cache archive, no shared ownership. Initial preflight halted because upstream `Bacon::VERSION` is `1.2` while the gem metadata uses `1.2.0`; packaging compares normalized versions. Accepted final workspace contains the following unsigned artifact checksums (all five internal RPM digests verified; signatures not present).

**ruby-bacon.spec**

SHA-256: `15e673fa9fb22a82d1e0f8e69a32e77cca526bfcfb712e5b7b0f7ad2272f8d7f`

**ruby-bacon-1.2.0-1.noarch.rpm**

SHA-256: `199aa227ec8a5f9056e277c493e346fecbd6571781a566eaa92242e8d5e126db`

**ruby-bacon-doc-1.2.0-1.noarch.rpm**

SHA-256: `f7dcc646722559fe00e20369e80a483ae050e7ad5d6e275adff5c793a9b53311`

**ruby-bacon-1.2.0-1.src.rpm**

SHA-256: `9d261a33b046a534eb96cbbb4ab55ed426ff7ac9937f66d46130a6fbb4a30b97`

#### Local signed installation — 2027-01-01

Both binary RPMs were signed with the local Daruma build key, fingerprint `3F803D27AC0044D69DE9081DBE712D95F2DC3C52`. All five digests and trusted signatures, regular transaction test, installation, `rpm -V` and `rpmdb --verifydb` passed. Only the four explicitly approved Bacon and Minitest plugin binary RPMs were added. No public release or clean-guest acceptance is claimed.
Installed CLI consumer: 1 specification, 1 requirement, zero failures/errors.

**ruby-bacon-1.2.0-1.noarch.rpm (signed)**

SHA-256: `bcdebbf1b0fff339c730f0abdd64e3086b222d9b357807eec557b8993c432e96`

**ruby-bacon-doc-1.2.0-1.noarch.rpm (signed)**

SHA-256: `66c6a1907acb7416b8da20ce6209eabd075e4723d038210d4a120c645a32bed0`
