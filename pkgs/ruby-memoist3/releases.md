<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — ruby-memoist3

[Work task #525](https://github.com/Nijida-Studio/Daruma-Project/issues/525)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 1.0.0 | 1 | Locally signed, installed and verified; clean-guest acceptance pending | [#523](https://github.com/Nijida-Studio/Daruma-Project/issues/523) |

## Source provenance

[Official upstream commit b7014f3](https://github.com/honzasterba/memoist/commit/b7014f3dd1f345007ba831e31d33b949738ce7e9), 2022-01-09, was identified by comparison with the [published RubyGems archive](https://rubygems.org/gems/memoist3/versions/1.0.0). All 13 published files match the commit byte-for-byte; no corresponding version tag exists. The later upstream README-only commit does not match the published gem. No cryptographic author signature is claimed. 1.0.0 is the latest published compatible Memoist3 release.

**memoist-b7014f3dd1f345007ba831e31d33b949738ce7e9.tar.gz**

SHA-256: `994066e28fa953716b07f56f52177b03145c02859bdcc968e5af5edc3ef42096`

**memoist3-1.0.0.gem**

SHA-256: `686e42402cf150a362050c23143dc57b0ef88f8c344943ff8b7845792b50d56f`

## Release records

### 1.0.0-1

**2027-01-01 — Initial native packaging ([#523](https://github.com/Nijida-Studio/Daruma-Project/issues/523)).** Native DBS completed; original Rake functional suite and identical staged and independently extracted tests each passed with native Minitest 5.26.2 and Rake 13.4.2 (32 runs, 152 assertions, zero failures, errors or skips). Eight main paths and three document paths, disjoint, no shared directory ownership, hidden development files or gem cache. The runtime gem name remains memoist3 and the require name remains memoist. All five unsigned digests verified on each RPM.

**SPEC**

SHA-256: `73e0f4c80391ce9828b2b97a3b55efbe588027c6c1ce69d6dc3ff7708171f71f`

#### Artifact checksums (unsigned)

- **ruby-memoist3-1.0.0-1.noarch.rpm**

  SHA-256: `915d98e60f0c90ad8fc12d5bde3f372a7ce6794c56edf33ade3e8fed259eca08`

- **ruby-memoist3-doc-1.0.0-1.noarch.rpm**

  SHA-256: `ea502631c966241a9875c7af65b2b45e48b2ef8290dc2f2617306c60f5336210`

- **ruby-memoist3-1.0.0-1.src.rpm**

  SHA-256: `f07327a6a709da38df7f4ca904e290916a56f981a08f8772d062cd78dee2cb9d`

**2027-01-01 — Local signed installation.** Both binary RPMs passed trusted signature and digest verification with the Daruma local build key, the normal RPM transaction test and installation. RPM verification and database verification passed. The original installed-gem suite passed 32 runs, 152 assertions, no failures, errors or skips; the actual installed gem path and RPM capability `rubygem(memoist3) = 1.0.0` were confirmed. No clean-guest or public release claim.

#### Artifact checksums (locally signed)

- **ruby-memoist3-1.0.0-1.noarch.rpm**

  SHA-256: `6a91e4b911dad015a8135675a8ba20fd2d5510c03b3498fc2fce74d161d69f99`

- **ruby-memoist3-doc-1.0.0-1.noarch.rpm**

  SHA-256: `dfc4fea65302bcd9ef2f5bb709c97a8a6c9a766e244227810452379bc333d461`
