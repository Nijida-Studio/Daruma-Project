<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — ruby-minitest

[Work task #473](https://github.com/Nijida-Studio/Daruma-Project/issues/473)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 5.26.2 | 1 | Built, tested, signed and installed locally; unpublished | [#471](https://github.com/Nijida-Studio/Daruma-Project/issues/471) |

## Source provenance

- [Official upstream v5.26.2 tag](https://github.com/minitest/minitest/tree/v5.26.2), [commit 25f78c0](https://github.com/minitest/minitest/commit/25f78c0b6a8d5350320acaf328c6a37aea82d774), tree `ee65ba15c282a0b433e5bf6d10752801229f1e2e`. GitHub API reports unsigned commit; official codeload archive pinned and verified. No upstream signature claimed.

  SHA-256 (source archive): `fb59701c4c4cb78cb219dc14b7c04434eba4284710c329dd557cc6ebeed11b22`

- [Official RubyGems 5.26.2 gem](https://rubygems.org/gems/minitest/versions/5.26.2), Ruby platform; SHA-256 matches published version API. All 32 metadata-listed files are byte-identical to source tag, including all test sources. Tag additionally contains only CI configuration.

  SHA-256 (published gem): `f021118a6185b9ba9f5af71f2ba103ad770c75afde9f2ab8da512677c550cde3`

- Exact canonical [SPEC commit 28e1b4d](https://github.com/Nijida-Studio/Daruma-Project/commit/28e1b4d2fc41c88f46bcba0bc8b93bdf886f74a7).

  SHA-256 (SPEC): `3ad88238744175999362ffd66f51d5bffbd96f8f52372dc8ee19f3bdd8e127d4`

## Release records

### 5.26.2-1

**2027-01-01.** Initial native packaging for the approved narrow upstream Asciidoctor Minitest 5.26.x test dependency backport. The package provides `rubygem(minitest) = 5.26.2` and versioned private library/gemspec paths without replacing Ruby's existing Minitest6.1 executable, libraries or default activation. The authenticated gem's runtime dependency list is empty; published development metadata Hoe~4.3 and RDoc>=4,<7 is preserved exactly. Native Hoe4.7.2 and Rake13.4.2 run both actual upstream CI test targets. Initial unguarded original test invocation loaded the installed 6.1 plugins alongside 5.26.2, falsely showing zero runs/assertions with exit 0. Exact-version test environment excludes other Minitest versions' plugin paths without disabling plugin loading, changing upstream source/tests, or deleting host files. Authenticated candidate gem in private test GEM_HOME, actual genuine installed Hoe/Rake/RDoc files and gemspecs linked read-only; explicit 5.26.2 activation and guard reject a different version. The original complete verbose `rake test` passes 456 runs, 1317 assertions, 0 failures/errors, 10 original future stub6 cases skipped `not yet` by their own source condition; `rake test:isolated` all seven source files good, no bad. The original CI does not invoke old RDoc documentation tasks; its published development constraint remains unsatisfied by installed RDoc8.2 and is recorded separately, not misrepresented. Main and doc own 25 and 3 distinct paths, 18 source-identical library files, original license README and two documentation files; no overlap with installed Ruby RPM, cache or source-only development/tests. Actual extracted main-only version selection and locally locked Bundler 5.x autorun pass; unpinned native 6.1 autorun passes independently with both versions visible. All three RPMs pass five digest checks each; no signature present, no installation/public release claimed.

#### Artifact checksums (unsigned canonical build)

- **`ruby-minitest-5.26.2-1.noarch.rpm`**

  SHA-256: `dd4b4ba9f47cccf1be92b8f3a1cca247c6dafe38a7a27ae873f7182ed139e913`

- **`ruby-minitest-doc-5.26.2-1.noarch.rpm`**

  SHA-256: `fddd1141541fb7e18e27cf9b73dfb9f26f0340f8f6939ec892966007f1183dc3`

- **`ruby-minitest-5.26.2-1.src.rpm`**

  SHA-256: `5fd4147b9157aef945fb6e007c2cbe4ad93a34f02ab73a7684ffff142e599eed`

#### Signed local acceptance — 2027-01-01

Both binary RPMs were signed with the Daruma local build key, fingerprint `3F803D27AC0044D69DE9081DBE712D95F2DC3C52`. Normal RPM6 trusted signatures and five digest checks per package, test transaction, actual installation, package and database verification passed, including the owning Ruby RPM. Installed Ruby default Minitest 6.1.0 and local Bundler-pinned 5.26.2 each executed one real test and one assertion, with no failures, errors or skips; both gem directories coexist and the `rubygem(minitest)` capability resolves. No clean-guest acceptance or public release.

- **`ruby-minitest-5.26.2-1.noarch.rpm`**

  SHA-256: `2a859ef2798d18449d0ac24487a2ad4cc5f51e4621deaeb86c38df777150977c`

- **`ruby-minitest-doc-5.26.2-1.noarch.rpm`**

  SHA-256: `1e98a0e1cb484db47ab814689b809d333571c7adf8c9bf6d7a5ca6df30ab666e`
