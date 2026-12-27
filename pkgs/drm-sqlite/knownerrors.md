---
package: drm-sqlite
updated: 2026-12-27
---

# Known errors — drm-sqlite

Release-spanning technical history. Record known build, test, packaging, platform and runtime defects including verified workarounds. On source, OS, SDK or toolchain updates, check whether workarounds remain necessary. Keep existing identifiers; record superseding corrections instead of deleting history. Detailed work, patches and acceptance remain in the linked issues. Original test semantics must be preserved; candidate fixes do not imply host installation or release. No raw build logs are duplicated here.

Categories distinguish confirmed upstream behavior issues (report to the original project; original Daruma components report to Daruma), Daruma build/packaging integration issues (report to Daruma), and original behavior mitigated by the Daruma build (Daruma handles the integration while upstream status is tracked separately). Unresolved attribution stays explicit rather than automatically routing the report upstream. Empty categories are omitted.

## Daruma build and packaging issues

### SQLITE-001 — Tcl callback removal harness failure
- **Affected:** SQLite 3.55.0 on Darwin arm64.
- **Responsibility:** Daruma for the build/packaging integration; link applicable upstream evidence without assuming upstream responsibility.
- **Disposition:** Candidate correction verified; host installation remains separate.
- **Symptom / impact:** Original Tcl harness tests fail unexpectedly during callback removal.
- **Correction / verification:** Correct callback argument typing; original test expectations retained. Canonical suites passed both the regular and independent 3.55.0-4 builds. [#274](https://github.com/Nijida-Studio/Daruma-Project/issues/274), [#276 receipt](https://github.com/Nijida-Studio/Daruma-Project/issues/276#issuecomment-8104769677).
- **Retest:** Track candidate disposition and repeat affected original tests after toolchain/Tcl/source changes.

## Behavior issues addressed by the Daruma build

### SQLITE-002 — Large-session allocation accounting discrepancy
- **Affected:** SQLite 3.55.0 on Darwin arm64.
- **Responsibility:** Daruma for package integration and the documented correction/workaround; original upstream/platform defect remains distinct.
- **Disposition:** Candidate correction verified; host installation remains separate.
- **Symptom / impact:** Original session assertions pass but teardown memory accounting is incorrect.
- **Correction / verification:** Corrected accounting in the candidate; unchanged canonical suites passed in both builds. Distinguish accounting discrepancy from actual leaks. [#275](https://github.com/Nijida-Studio/Daruma-Project/issues/275), [#276 receipt](https://github.com/Nijida-Studio/Daruma-Project/issues/276#issuecomment-8104769677).
- **Retest:** Track accepted candidate and repeat affected original tests after source or allocator/platform updates. Supplemental test results remain separate until verified.

