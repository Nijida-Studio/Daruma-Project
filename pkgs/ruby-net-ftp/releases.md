<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — ruby-net-ftp

[Work task #459](https://github.com/Nijida-Studio/Daruma-Project/issues/459)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 0.3.9 | 1 | Built, tested, signed and installed locally; unpublished | [#457](https://github.com/Nijida-Studio/Daruma-Project/issues/457) |

## Source provenance

- [Official upstream v0.3.9 tag](https://github.com/ruby/net-ftp/tree/v0.3.9), [commit 4d48bec](https://github.com/ruby/net-ftp/commit/4d48bec568251d0a94190b7508106fb8ca4b7c1c), tree `4803b08762a31517269790aa27e425595b2bfd7b`. GitHub API reports a valid commit signature; official codeload archive pinned and verified. No independent signer-key validation is claimed.

  SHA-256 (source archive): `41c75c626be162060554e0aff8cb302dd36f69a241c83fa03c177157b719b96c`

- [Official RubyGems 0.3.9 gem](https://rubygems.org/gems/net-ftp/versions/0.3.9), Ruby platform; SHA-256 matches published version API. All 12 metadata-listed gem payload files are byte-identical to the source tag. The upstream tag additionally contains the bin/setup and tests, retained in Source0.

  SHA-256 (published gem): `307817ccf7f428f79d083f7e36dbb46a9d1d375e0d23027824de1866f0b13b65`

- Exact canonical [SPEC commit 3250558](https://github.com/Nijida-Studio/Daruma-Project/commit/3250558e36ae6b28d63be79e7397c48a111fecd1).

  SHA-256 (SPEC): `4b00d97e0ab49107c3eff916c4a4adb5eb940b319cc4c09ef5a5b99b5bbd72d6`

## Release records

### 0.3.9-1

**2027-01-01.** Initial native packaging for Asciidoctor's original tests under `ruby-net-ftp`, with `rubygem(net-ftp) = 0.3.9`. Native Ruby 4.1 supplies the gem's actual default `net-protocol` 0.4.0 and `time` 0.5.0 plus OpenSSL 4.1.0; the RPM depends on native Ruby rather than invented independent gem capability providers. Upstream tests use bundled Rake 13.4.2, Test::Unit 3.8.0 and Bundler 4.1.4. Ruby 4 makes `ostruct` bundled rather than default, so a separate local test Gemfile declares installed `ostruct` 0.6.3 in addition to the unchanged upstream Gemfile. Normal `bundle exec rake test`, all local/loopback original fixtures: 85 tests, 491 assertions, zero failures/errors/pendings/omissions/notifications in preliminary and normal full DBS. No source patches, test changes or bypass. The initial local RubyGems staging attempt with explicit `--install-dir` excluded installed default dependency providers; corrected by verifying private GEM_HOME and retaining normal dependency resolution without that option. Actual staged and extracted native gem activation plus ordinary local FTP NOOP/QUIT both passed. The one noarch main RPM owns 11 distinct paths, including a source-identical runtime file, original README and three license texts. No cache, CI/development files or shared RubyGems folders. Source0 and Source1 retained. Two RPMs pass five digest checks each; no signature present, no installation/public release claimed.

#### Artifact checksums (unsigned canonical build)

- **`ruby-net-ftp-0.3.9-1.noarch.rpm`**

  SHA-256: `ddffc035d35993cbf11d369d1938034608099be48bfe1d976f18ef6968a7cdb4`

- **`ruby-net-ftp-0.3.9-1.src.rpm`**

  SHA-256: `31bd89ed23191222ca7c0fe9d1e61bd814cc92db73d12cf5a25e2c6590518fc8`

#### Signed local acceptance — 2027-01-01

The binary RPM was signed with Daruma's local build key, fingerprint `3F803D27AC0044D69DE9081DBE712D95F2DC3C52`. Normal RPM6 trusted signature and five digest checks, test transaction, actual installation, package and database verification passed. Installed Ruby activates Net::FTP 0.3.9 (net-protocol 0.4.0, time 0.5.0, OpenSSL 4.1.0); the `rubygem(net-ftp)` capability resolves. No external connection, clean-guest acceptance or public release.

- **`ruby-net-ftp-0.3.9-1.noarch.rpm`**

  SHA-256: `38f8ef0d113851fb047fc1d54095b92bec877f2653addab0fe3ac5b87bc772cd`
