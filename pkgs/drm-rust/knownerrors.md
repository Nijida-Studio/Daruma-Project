---
package: drm-rust
updated: 2026-12-27
---

# Known errors — drm-rust

Release-spanning technical history. Record known build, test, packaging, platform and runtime defects including verified workarounds. On source, OS, SDK or toolchain updates, check whether workarounds remain necessary. Keep existing identifiers; record superseding corrections instead of deleting history. Detailed work, patches and acceptance remain in the linked issues. Original test semantics must be preserved; candidate fixes do not imply host installation or release. No raw build logs are duplicated here.

Categories distinguish confirmed upstream behavior issues (report to the original project; original Daruma components report to Daruma), Daruma build/packaging integration issues (report to Daruma), and original behavior mitigated by the Daruma build (Daruma handles the integration while upstream status is tracked separately). Unresolved attribution stays explicit rather than automatically routing the report upstream. Empty categories are omitted.

## Upstream behavior issues

### RUST-001 — Case-distinct documentation names collide
- **Affected:** Rust 1.101.0 offline documentation on case-insensitive Darwin volumes.
- **Responsibility:** Rust upstream for the underlying rustdoc filename collision; Daruma for any packaged offline-documentation correction.
- **Disposition:** Accepted known filesystem limitation; Daruma-specific validation adjustment pending; upstream [rust-lang/rust#25879](https://github.com/rust-lang/rust/issues/25879) is open; [#76922](https://github.com/rust-lang/rust/issues/76922) was closed as a duplicate, not a confirmed fix. [#313](https://github.com/Nijida-Studio/Daruma-Project/issues/313), [#314](https://github.com/Nijida-Studio/Daruma-Project/issues/314).
- **Symptom / impact:** Seven case-distinct Hexagon documentation pairs resolve to one generated page; a link checker does not distinguish conflicting content.
- **Correction:** No user-visible correction is accepted or currently planned. Preserve original public API names, declarations and source references. A narrow Daruma validation adjustment is planned to report exactly the seven known version-specific case-folding collisions on case-insensitive filesystems, fail any additional collisions or unrelated wrong content, and verify distinct pages on case-sensitive filesystems. The original link checker remains insufficient on its own and is not silently suppressed.
- **Comparison:** [Homebrew Rust formula](https://github.com/Homebrew/homebrew-core/blob/main/Formula/r/rust.rb) and [MacPorts Rust Portfile](https://github.com/macports/macports-ports/blob/master/lang/rust/Portfile) disable documentation builds; neither demonstrates a correction. The upstream proposal for distinct filenames and disambiguation is not an accepted Daruma fix. See [#314 comparison](https://github.com/Nijida-Studio/Daruma-Project/issues/314#issuecomment-8115004402).
- **Retest:** Verify all unaffected pages and navigation, classify the exact known collisions separately on case-insensitive filesystems, and require distinct pages on case-sensitive filesystems. Revisit after upstream source or macOS filesystem changes and remove the local adjustment when no longer needed.

