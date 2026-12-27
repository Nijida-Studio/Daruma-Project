---
package: drm-llvm
updated: 2026-12-27
---

# Known errors — drm-llvm

Release-spanning technical history. Record known build, test, packaging, platform and runtime defects including verified workarounds. On source, OS, SDK or toolchain updates, check whether workarounds remain necessary. Keep existing identifiers; record superseding corrections instead of deleting history. Detailed work, patches and acceptance remain in the linked issues. Original test semantics must be preserved; candidate fixes do not imply host installation or release. No raw build logs are duplicated here.

Categories distinguish confirmed upstream behavior issues (report to the original project; original Daruma components report to Daruma), Daruma build/packaging integration issues (report to Daruma), and original behavior mitigated by the Daruma build (Daruma handles the integration while upstream status is tracked separately). Unresolved attribution stays explicit rather than automatically routing the report upstream. Empty categories are omitted.

## Daruma build and packaging issues

### LLVM-001 — Parallel runtime helper generation
- **Affected:** LLVM 23.1.8, parallel Darwin Make; also observed in LLVM 21.1.8.
- **Responsibility:** Daruma for the build/packaging integration; link applicable upstream evidence without assuming upstream responsibility.
- **Disposition:** Candidate correction; final package verification pending.
- **Symptom / impact:** Concurrent rules can generate the same compiler-runtime helper files.
- **Correction / verification:** Configure-time generation preserves contents and target coverage; initial complete toolchain compilation passed. [#235](https://github.com/Nijida-Studio/Daruma-Project/issues/235), related [LLVM21-002](../drm-llvm21/knownerrors.md).
- **Retest:** Recheck parallel runtime builds when upstream build rules change.

### LLVM-002 — Clang shutdown deadlock
- **Affected:** LLVM 23.1.8, Darwin 27. Also observed in LLVM 21.1.8.
- **Responsibility:** Daruma for integration investigation; separate upstream or platform attribution not yet established.
- **Disposition:** Open.
- **Symptom / impact:** Original Clang regression stalls during process shutdown.
- **Correction:** None accepted; failure recorded without changing the test. This is not the same verified cooperative condition-variable workaround documented for GCC.
- **Verification:** [#235 original suite receipt](https://github.com/Nijida-Studio/Daruma-Project/issues/235#issuecomment-8112087963), related [LLVM21-004](../drm-llvm21/knownerrors.md).
- **Retest:** Original regression and full unchanged suite after an actual correction.

### LLVM-003 — Residual compiler-rt test failure
- **Affected:** LLVM 23.1.8 on Darwin 27.
- **Responsibility:** Daruma for integration investigation; separate upstream or platform attribution not yet established.
- **Disposition:** Open; one failure in initial original compiler-rt suite. Initial LLVM and LLD suites passed.
- **Correction:** None accepted; do not waive failure. [#235 original suite receipt](https://github.com/Nijida-Studio/Daruma-Project/issues/235#issuecomment-8112087963).
- **Retest:** Full original compiler-rt suite after diagnosis; self-host and independent build acceptance remain separate.

