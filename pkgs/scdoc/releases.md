# scdoc — release history

[Work task #406](https://github.com/Nijida-Studio/Daruma-Project/issues/406)

| Upstream version | Daruma release | RPM identity | Status | Work |
| --- | ---: | --- | --- | --- |
| 1.11.5 | 1 | `drm-scdoc`, `drm-scdoc-debug` | Bootstrap built, tested, installed 2026-12-30; historical. Not a public release claim. | [#367](https://github.com/Nijida-Studio/Daruma-Project/issues/367) (completed) |
| 1.11.5 | 2 | `scdoc`, `scdoc-debug`, `scdoc-debugsrc` | Local Stage 6 migration candidate built 2027-01-01. Unsigned, uninstalled, unpublished. Clean-guest upgrade/build acceptance pending. | Package Epic [#398](https://github.com/Nijida-Studio/Daruma-Project/issues/398), Item [#399](https://github.com/Nijida-Studio/Daruma-Project/issues/399), Task [#400](https://github.com/Nijida-Studio/Daruma-Project/issues/400) |

## Source provenance (both releases)

- Official [SourceHut release archive](https://git.sr.ht/~sircmpwn/scdoc/archive/1.11.5.tar.gz), SHA-256 `98780bbdf16c1bce89ef3a8c0f537ac6e4ea77087b609e7698857614488a2a62`.
- Verified upstream tag commit `24be30ef17d5ca0162f11b35258c8fa2413d556a`, tag object `1ed7454466a55bd0d50ab547aec109c335b15096`; all 32 tracked files and executable modes matched tag checkout during bootstrap. No signature block was observed; do not describe the archive as cryptographically signed by upstream.
- Daruma dSYM helper SHA-256 `fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e` unchanged.
- Tracked bootstrap SPEC last Git commit inspected: `bba2f20c58f26e0b9230a8f3bab9f2239e93774d`. The exact candidate build SPEC is recorded in [commit cd5bf5b](https://github.com/Nijida-Studio/Daruma-Project/commit/cd5bf5b11a04858625b4e5bcb3d1fdc9c795a3ee), SHA-256 `15e1f5ef3066c704e9b6ead06de8a0d7363090e9e9180e16817d02d5e6781619`. Subsequent issue-link comments are documentation-only; the recorded RPM hashes refer to the original build input, not a public release.

## Release 1

Bootstrap provided the manual-page generator needed by RPM 6. The regular build and then-required SRPM replay each passed all 56 original cases. Installed runtime and combined debug RPM after approval. Keep the prior SPEC and history as the migration predecessor.

## Release 2 (candidate)

Adopts upstream package name, increments Daruma release, separates the optional dSYM and source payload, and preserves earlier bootstrap capability names through bounded Provides/Obsoletes. Same upstream source, no patches. Native RPM 6 DBS build passed 56/56 original tests; no additional SRPM rebuild. Private extraction verified native binary, source bytes, matching symbols and original staged manual generation. Candidate artifact hashes (unsigned, not publication references):

| Artifact | SHA-256 |
| --- | --- |
| `scdoc-1.11.5-2.aarch64.rpm` | `03361d08fbd8afb577adedc35b686d3ed41e11d7115f143511e1c0fd5afb5816` |
| `scdoc-debug-1.11.5-2.aarch64.rpm` | `8fe683433744e928ca029c99cdd25b7f74fae446684a08b3674e7ed0fc1f262b` |
| `scdoc-debugsrc-1.11.5-2.aarch64.rpm` | `cc78a9ba1de9e667ccdac7260a27b59bef4771104a1e7270ee7ac26807877c58` |
| `scdoc-1.11.5-2.src.rpm` | `b8fea06734afe3ff639a39ea9944a1b9eec66f74d8c598ebcb15d78709f5f075` |

One package identity is tracked by Epic [#398](https://github.com/Nijida-Studio/Daruma-Project/issues/398). Keep the installed bootstrap release and pending replacement separate in the repository until the clean-guest migration is approved; do not register another package or publish a candidate based on this documentation alone.
