<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — ruby-builder

[Work task #452](https://github.com/Nijida-Studio/Daruma-Project/issues/452)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 3.3.0 | 1 | Built, tested, signed and installed locally; unpublished | [#450](https://github.com/Nijida-Studio/Daruma-Project/issues/450) |

## Source provenance

- [Official upstream v3.3.0 tag](https://github.com/rails/builder/tree/v3.3.0), [commit 789896b](https://github.com/rails/builder/commit/789896b306e36a5fe166388413b16e9323260601), tree `d911bdc077fc84ea8a3246e89bb7853e1a372bb5`. Official tag archive fetched via codeload; GitHub commit verification reports unsigned. No independent upstream signature claimed.

  SHA-256 (source archive): `e6c6445383f1bffa05932428147143417e0937ea40906226b6ac39599a16fd7c`

- [Official RubyGems 3.3.0 gem](https://rubygems.org/gems/builder/versions/3.3.0), non-yanked, Ruby platform, SHA-256 matches published version API; 27 metadata-listed files are byte-identical to the source tag. The 28th is the gem-only development `Gemfile.lock` specifying Minitest 5.23.1 / Rake 13.2.1 / Bundler 2.5.9; it is not in the upstream tag, whose Gemfile has unconstrained Minitest and Rake. All source material remains in the SRPM.

  SHA-256 (published gem): `497918d2f9dca528fdca4b88d84e4ef4387256d984b8154e9d5d3fe5a9c8835f`

- Exact canonical [SPEC commit 73e017d](https://github.com/Nijida-Studio/Daruma-Project/commit/73e017dfcfb2850fddf569ba0b18a74ddaffb97a).

  SHA-256 (SPEC): `abce7b03b0e70434ab2d43594b8b7a71a1abc7ade9c5b91bb510ce47e36432b8`

## Release records

### 3.3.0-1

**2027-01-01.** Initial native packaging of Builder for the Cucumber dependency chain, as `ruby-builder` with `rubygem(builder) = 3.3.0`. Runtime requires Daruma Ruby 4.1 series, which supplies the compatible native test toolchain (Rake 13.4.2, Minitest 6.1.0, Bundler 4.1.4). The official unchanged tag Gemfile resolves locally, then ordinary upstream CI `bundle exec rake` runs `test_all`/`test_units`: 96 runs, 185 assertions, zero failures/errors/skips, in both the preliminary test and full native DBS build. No source patches, test changes or bypass. Native staging and extracted main-only Ruby gem activation produce real Japanese/Unicode XML with correctly escaped `&` and `<`. The noarch main and optional doc RPMs own 12 and 7 distinct paths respectively, with source-identical six runtime files, five documentation files and license. No cache, test files, development lockfile, shared RubyGems directories, debug or fabricated language packages. All three RPMs pass five RPM6 digest checks each; no signature present. No binary installation or public release confirmed.

#### Artifact checksums (unsigned canonical build)

- **`ruby-builder-3.3.0-1.noarch.rpm`**

  SHA-256: `8265dc1d8400eca729a24545765cecb83987ba237d0ae43023dfc397ba3f74c0`

- **`ruby-builder-doc-3.3.0-1.noarch.rpm`**

  SHA-256: `b469e7d1af63fa0e75c2faaa399f916ae54d011941aedc8381dbceed14c6080c`

- **`ruby-builder-3.3.0-1.src.rpm`**

  SHA-256: `7345675cc574519c33bb7456577b5bacfcfa36a29e4abaf3a92cddf8011b16b2`

#### Signed local acceptance — 2027-01-01

Both binary RPMs were signed with the Daruma local build key, fingerprint `3F803D27AC0044D69DE9081DBE712D95F2DC3C52`. Normal RPM6 trusted signature and five digest checks, test transaction, actual installation, RPM verification and database verification passed. Installed Ruby 4.1 activates Builder 3.3.0 and produces correctly escaped Japanese XML; the `rubygem(builder)` capability resolves. No public release or clean-guest acceptance.

- **`ruby-builder-3.3.0-1.noarch.rpm`**

  SHA-256: `68e166001fbc9c2a044bd24cda935f4d10a67fa54f4c7bf2997b07c9ec6859b3`

- **`ruby-builder-doc-3.3.0-1.noarch.rpm`**

  SHA-256: `a026bad7b05c132aaab29c541d22e84fea409b444037c84d8f44a557edca167a`
