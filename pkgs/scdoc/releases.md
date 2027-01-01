<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — scdoc

[Work task #406](https://github.com/Nijida-Studio/Daruma-Project/issues/406)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 1.11.5 | 1 | Historical bootstrap; locally installed 2026-12-30. | [#367](https://github.com/Nijida-Studio/Daruma-Project/issues/367) (completed) |
| 1.11.5 | 2 | Built, tested, locally signed and installed 2027-01-01; unpublished. | Package Epic [#398](https://github.com/Nijida-Studio/Daruma-Project/issues/398), Item [#399](https://github.com/Nijida-Studio/Daruma-Project/issues/399), Task [#400](https://github.com/Nijida-Studio/Daruma-Project/issues/400) |

## Source provenance

- Official [SourceHut release archive](https://git.sr.ht/~sircmpwn/scdoc/archive/1.11.5.tar.gz).

  SHA-256: `98780bbdf16c1bce89ef3a8c0f537ac6e4ea77087b609e7698857614488a2a62`
- Verified upstream tag commit `24be30ef17d5ca0162f11b35258c8fa2413d556a`, tag object `1ed7454466a55bd0d50ab547aec109c335b15096`; all 32 tracked files and executable modes matched tag checkout during bootstrap. No signature block was observed; do not describe the archive as cryptographically signed by upstream.
- Daruma dSYM helper SHA-256 `fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e` unchanged.
- Tracked bootstrap SPEC last Git commit inspected: `bba2f20c58f26e0b9230a8f3bab9f2239e93774d`. The **initial candidate build** SPEC is recorded in [commit cd5bf5b](https://github.com/Nijida-Studio/Daruma-Project/commit/cd5bf5b11a04858625b4e5bcb3d1fdc9c795a3ee), SHA-256 `15e1f5ef3066c704e9b6ead06de8a0d7363090e9e9180e16817d02d5e6781619`. The **rebuild** uses the exact SPEC in locally verified [commit a74ddc6](https://github.com/Nijida-Studio/Daruma-Project/commit/a74ddc651561032dcb65bd4957526e6d07bb804f), SHA-256 `7230bc650c65f7ecee8ac8ce608166376d66436e2935138b02e40876ae4fb3eb`. Subsequent issue-link comments are documentation-only; both artifact sets preserve the same upstream source and Daruma release, not a public release.

## Release records

### 1.11.5-1

RPM identities: `drm-scdoc`, `drm-scdoc-debug`.

Bootstrap provided the manual-page generator needed by RPM 6. The regular build and then-required SRPM replay each passed all 56 original cases. Installed runtime and combined debug RPM after approval. Keep the prior SPEC and history as the migration predecessor.

### 1.11.5-2

RPM identities: `scdoc`, `scdoc-debug`, `scdoc-debugsrc`.

Adopts upstream package name, increments Daruma release, separates the optional dSYM and source payload, and preserves earlier bootstrap capability names through bounded Provides/Obsoletes. Same upstream source, no patches. Native RPM 6 DBS build passed 56/56 original tests; no additional SRPM rebuild. Private extraction verified native binary, source bytes, matching symbols and original staged manual generation. Initial candidate artifacts are unsigned historical build evidence, not publication references.

#### Artifact checksums (initial candidate)

- **`scdoc-1.11.5-2.aarch64.rpm`**

  SHA-256: `03361d08fbd8afb577adedc35b686d3ed41e11d7115f143511e1c0fd5afb5816`

- **`scdoc-debug-1.11.5-2.aarch64.rpm`**

  SHA-256: `8fe683433744e928ca029c99cdd25b7f74fae446684a08b3674e7ed0fc1f262b`

- **`scdoc-debugsrc-1.11.5-2.aarch64.rpm`**

  SHA-256: `cc78a9ba1de9e667ccdac7260a27b59bef4771104a1e7270ee7ac26807877c58`

- **`scdoc-1.11.5-2.src.rpm`**

  SHA-256: `b8fea06734afe3ff639a39ea9944a1b9eec66f74d8c598ebcb15d78709f5f075`

#### Verified rebuild on the committed SPEC (2027-01-01)

Rebuilt with current commit `a74ddc651561032dcb65bd4957526e6d07bb804f` after documentation-only issue-link changes. Same Daruma release 2; no prior public release and no functional change. Normal native DBS/RPM6 build exited successfully, 9 original scripts / 56 PASS, no failures or skips. Audit repeated for native ARM64 runtime, original source bytes, matching dSYM UUID `91AE443D-D125-3BE7-8C33-D3A32EB8C25C`, and package-only LLDB source listing using the extracted source tree. At this build step, signing and installation had not yet been performed. Use the rebuilt artifact set together; do not mix the debug packages between builds. All stored RPM digests verified; the original rebuilt artifacts were unsigned before local signing.

#### Artifact checksums (rebuilt)

- **`scdoc-1.11.5-2.aarch64.rpm`**

  SHA-256: `22aee9a141b18838250e4e00916858dc5d38214ff2e4108d35c01d0334bc538d`

- **`scdoc-debug-1.11.5-2.aarch64.rpm`**

  SHA-256: `5252b0dac6a7f2343c99418deec7dee4317f2036d3861b9183413c61b7b57f1e`

- **`scdoc-debugsrc-1.11.5-2.aarch64.rpm`**

  SHA-256: `ced058d5fe4b9fbac7d2095b1ca89ce3ef3823cc6a93fa98c1ce091a896270a1`

- **`scdoc-1.11.5-2.src.rpm`**

  SHA-256: `bc702c913b87c823706975f24651c2cb1d2e1d7157bb92f0760e9289801a829d`

#### Local installation (2027-01-01)

The three matching rebuilt binary RPMs were signed with the local Daruma build key, verified against the trusted RPM keyring, and installed after a successful ordinary transaction test. The two previous prefixed packages were replaced; all other RPM inventory records stayed unchanged. Verification, RPM database integrity and native CLI smoke passed. The installed binary and dSYM UUID match, and LLDB listed installed debugsrc `main.c` without a source-map. This is local acceptance, not public release approval; clean-guest acceptance is still required.

One package identity is tracked by Epic [#398](https://github.com/Nijida-Studio/Daruma-Project/issues/398). Retain the historical bootstrap SPEC until clean-guest migration is accepted. Do not register another package or publish artifacts based on this documentation alone.
