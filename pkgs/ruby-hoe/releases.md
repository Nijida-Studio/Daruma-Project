<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — ruby-hoe

[Work task #466](https://github.com/Nijida-Studio/Daruma-Project/issues/466)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 4.7.2 | 1 | Built, tested, signed and installed locally; unpublished | [#464](https://github.com/Nijida-Studio/Daruma-Project/issues/464) |

## Source provenance

- [Official upstream v4.7.2 tag](https://github.com/seattlerb/hoe/tree/v4.7.2), [commit 0a9d41b](https://github.com/seattlerb/hoe/commit/0a9d41bc67c2f417454e96728d55e4ab0e258de5), tree `78e41aec9518674f67b886e9b7539e761b4cdd12`. GitHub API reports unsigned commit; official codeload archive pinned and verified. No upstream signature claimed.

  SHA-256 (source archive): `d58190f881d5cf820c4a7413e2beec291603d0bbe4cc9b70999848f9c6f855af`

- [Official RubyGems 4.7.2 gem](https://rubygems.org/gems/hoe/versions/4.7.2), Ruby platform; SHA-256 matches published version API. All 39 metadata-listed gem payload files are byte-identical to the source tag. The upstream tag additionally contains the CI configuration.

  SHA-256 (published gem): `769e0d31d2fff860388404b78c118ef154b63d164e008c65e3d625f9522bdbae`

- Exact canonical [SPEC commit eeb4e93](https://github.com/Nijida-Studio/Daruma-Project/commit/eeb4e932d3130c9a72e0b50891f3789da487d88f).

  SHA-256 (SPEC): `c509eccf32b421a65c6e3bf1dd2949305e71beb8bf0a598ef165e327041b7d17`

## Release records

### 4.7.2-1

**2027-01-01.** Initial native packaging for Minitest test/build dependency as `ruby-hoe`, with `rubygem(hoe) = 4.7.2`. Upstream requires Rake~13.0; native Ruby 4.1 provides exact Rake13.4.2 and owns its CLI wrapper. Existing bundled Minitest6.1.0 provides `minitest/test_task` and `hoe/minitest`; RDoc8.2 is within this Hoe release's published development range 7..<9. Original CI `rake test` passes 38 runs, 140 assertions, zero failures/errors/skips; `rake test:isolated` passes all five listed original files, no bad files, exit 0. Both preliminary and regular native DBS checks pass. No source patches, test changes or bypass. Separate SimpleCov coverage target not run because it is not the ordinary upstream CI test target. Initial local recipe's wrapper check missed the preserved upstream `-w` warning flag and was corrected to require the exact native wrapper shebang. The final package retains 19 library files, eight templates (including hidden functional `.autotest.erb`), original `sow`, native wrapper, installed gemspec, source-identical license-bearing README; optional doc contains original PDF and history. Main and doc own 40 and 3 distinct paths, respectively. No shared RubyGems ownership, installer cache, development or original package test files. Actual staged and extracted main-only native gem activation, CLI help and isolated `sow` project generation passed. All three RPMs pass five digest checks each; no signature present, no installation/public release claimed.

#### Artifact checksums (unsigned canonical build)

- **`ruby-hoe-4.7.2-1.noarch.rpm`**

  SHA-256: `a76b4b783b1e7f6d9c1c344146baf83f1e9f0d7d6721d225c7b353e81e7f27b7`

- **`ruby-hoe-doc-4.7.2-1.noarch.rpm`**

  SHA-256: `a714226a4e665b5dcf0f42df515ec251862fd8d6646fdf9eef0105e13c829c33`

- **`ruby-hoe-4.7.2-1.src.rpm`**

  SHA-256: `fd7b3b09301070ee92220db5aad5ef66e12e292d6d31d8b78edeb464e28eb59e`

#### Signed local acceptance — 2027-01-01

Both binary RPMs were signed with the Daruma local build key, fingerprint `3F803D27AC0044D69DE9081DBE712D95F2DC3C52`. Normal RPM6 trusted signatures and five digest checks per package, test transaction, actual installation, package and database verification passed. Installed Ruby activates Hoe 4.7.2 and Rake 13.4.2; the `rubygem(hoe)` capability resolves. No clean-guest acceptance or public release.

- **`ruby-hoe-4.7.2-1.noarch.rpm`**

  SHA-256: `cced4c1c1540ec4ada47d5e65f2fcf63d00df99e89aedeb5a24957780d59e267`

- **`ruby-hoe-doc-4.7.2-1.noarch.rpm`**

  SHA-256: `3c5ccdf6a6cad18272b7428000e36049376542d7991280783a15fb6adbd86e93`
