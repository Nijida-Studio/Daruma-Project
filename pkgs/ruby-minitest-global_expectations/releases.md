<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — ruby-minitest-global_expectations

[Work task #488](https://github.com/Nijida-Studio/Daruma-Project/issues/488)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | --- | --- | --- |
| 1.0.2 | 1 | Locally signed, installed and verified | [#486](https://github.com/Nijida-Studio/Daruma-Project/issues/486) |

## Source provenance

[Official tag 1.0.2](https://github.com/jeremyevans/minitest-global_expectations/tree/1.0.2) resolves to annotated unsigned tag `5c83847682122616ff59e05893cf3931bf829ce3` and commit `4c88bdf4875761236866218be5254abd4baf8456`. All five files in the published [RubyGems archive](https://rubygems.org/gems/minitest-global_expectations/versions/1.0.2) are byte-identical to the source tag. The official published RubyGems SHA matches; no independent signer identity is claimed.

`minitest-global_expectations-1.0.2.tar.gz`

SHA-256: `8dca30e284b4a258a31bd619b89ffd78a36f868bdce2e544b393284005cb43f2`

`minitest-global_expectations-1.0.2.gem`

SHA-256: `b0fda8574322d099d91196c74245ed07a257dbe61e4b6962ec1a71d0cee957e3`

## Release records

### 1.0.2-1 — 2027-01-01

Native DBS complete, original `bundle exec rake` under both real Minitest 5.26.2 (1 run, 34 assertions) and bundled 6.1.0 (1 run, 36 assertions), Rake 13.4.2, 0 failures/errors/skips; same original test file against each exact staged gem succeeds. Main 9 paths, doc 3 paths, disjoint, no cache or shared directory ownership. All five RPM digests match. The original build artifacts were unsigned before the separately recorded local signing step.

`ruby-minitest-global_expectations.spec`

SHA-256: `f6839ccd60242d56b69b814f07a6a73fd513a045b1c1fdf055775dee8ab9e526`

`ruby-minitest-global_expectations-1.0.2-1.noarch.rpm`

SHA-256: `af4166f7f237c8b9e3c58a4ac42b371eda7149074ca73ec4a4eb04c7306090af`

`ruby-minitest-global_expectations-doc-1.0.2-1.noarch.rpm`

SHA-256: `ca23c525b399a5838b2042fd8c0aea405333c87d259346228953d3726bbaeea6`

`ruby-minitest-global_expectations-1.0.2-1.src.rpm`

SHA-256: `842b460f3c2b463da3c8f9922e6d79fccbfbd84931a4a32977b33a4be7ff75b3`

#### Local signed installation — 2027-01-01

Both binary RPMs were signed with the local Daruma build key, fingerprint `3F803D27AC0044D69DE9081DBE712D95F2DC3C52`. All five digests and trusted signatures, regular transaction test, installation, `rpm -V` and `rpmdb --verifydb` passed. Only the four explicitly approved Bacon and Minitest plugin binary RPMs were added. No public release or clean-guest acceptance is claimed.
Unchanged installed-gem test: Minitest 5.26.2, 1 run/34 assertions; Minitest 6.1.0, 1 run/36 assertions; zero failures/errors/skips.

**ruby-minitest-global_expectations-1.0.2-1.noarch.rpm (signed)**

SHA-256: `e2dc2b77e101e4002ecab24932b3c16f5e7757282bb81beaacec315ced0fa5c4`

**ruby-minitest-global_expectations-doc-1.0.2-1.noarch.rpm (signed)**

SHA-256: `31d334c0861c4eaec8281fca336576cef466f763b82a5a70a3538010c606d256`
