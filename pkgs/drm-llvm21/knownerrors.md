---
package: drm-llvm21
updated: 2026-12-27
---

# Known errors — drm-llvm21

Release-spanning technical history. Record known build, test, packaging, platform and runtime defects including verified workarounds. On source, OS, SDK or toolchain updates, check whether workarounds remain necessary. Keep existing identifiers; record superseding corrections instead of deleting history. Detailed work, patches and acceptance remain in the linked issues. Original test semantics must be preserved; candidate fixes do not imply host installation or release. No raw build logs are duplicated here.

Categories distinguish confirmed upstream behavior issues (report to the original project; original Daruma components report to Daruma), Daruma build/packaging integration issues (report to Daruma), and original behavior mitigated by the Daruma build (Daruma handles the integration while upstream status is tracked separately). Unresolved attribution stays explicit rather than automatically routing the report upstream. Empty categories are omitted.

## Daruma build and packaging issues

### LLVM21-001 — Stateful comparator compatibility with Apple SDK libc++
- **Affected:** LLVM 21.1.8 on Darwin arm64.
- **Responsibility:** Daruma for the build/packaging integration; link applicable upstream evidence without assuming upstream responsibility.
- **Disposition:** Candidate correction; fresh final package build pending.
- **Symptom / impact:** LLVM CodeGen compilation fails with the current SDK comparator implementation.
- **Correction / verification:** Narrow backport of [upstream #160804](https://github.com/llvm/llvm-project/pull/160804); compilation passed. [#324](https://github.com/Nijida-Studio/Daruma-Project/issues/324).
- **Retest:** Verify fresh package and all original tests; remove backport when included upstream.

### LLVM21-002 — Parallel runtime helper generation
- **Affected:** LLVM 21.1.8, parallel Darwin Make.
- **Responsibility:** Daruma for the build/packaging integration; link applicable upstream evidence without assuming upstream responsibility.
- **Disposition:** Candidate correction; fresh final package build pending.
- **Symptom / impact:** Concurrent rules attempt to generate identical compiler-runtime helper files.
- **Correction / verification:** Single configure-time generation preserves input contents and required target coverage; runtime compilation passed. See [LLVM-001](../drm-llvm/knownerrors.md) and [#324](https://github.com/Nijida-Studio/Daruma-Project/issues/324).
- **Retest:** Recheck parallel runtime builds when CMake rules change.

### LLVM21-004 — Clang shutdown deadlock
- **Affected:** LLVM 21.1.8, Darwin 27. Also observed in LLVM 23.1.8.
- **Responsibility:** Daruma for integration investigation; separate upstream or platform attribution not yet established.
- **Disposition:** Open.
- **Symptom / impact:** Original Clang regression stalls during process shutdown.
- **Correction:** None accepted; original failure remains recorded. See [LLVM-002](../drm-llvm/knownerrors.md), [#324](https://github.com/Nijida-Studio/Daruma-Project/issues/324).
- **Retest:** Original regression and full unchanged suite after an actual correction.

### LLVM21-005 — Residual compiler-rt test failures
- **Affected:** LLVM 21.1.8 on Darwin 27.
- **Responsibility:** Daruma for integration investigation; separate upstream or platform attribution not yet established.
- **Disposition:** Open; ten residual failures in the latest retained diagnostic suite.
- **Correction:** No final package acceptance; distinguish confirmed causes as separate entries after diagnosis. [#324](https://github.com/Nijida-Studio/Daruma-Project/issues/324).
- **Retest:** Fresh complete original compiler-rt suite; never waive failures.

## Behavior issues addressed by the Daruma build

### LLVM21-003 — Incorrect Darwin/macOS host version mapping
- **Affected:** LLVM 21.1.8, Darwin 27.
- **Responsibility:** Daruma for package integration and the documented correction/workaround; original upstream/platform defect remains distinct.
- **Disposition:** Candidate correction; final suite pending.
- **Symptom / impact:** Native host version reported incorrectly.
- **Correction / verification:** Backport current upstream mapping; original host and triple tests passed in retained diagnosis. [#324](https://github.com/Nijida-Studio/Daruma-Project/issues/324).
- **Retest:** Repeat the original suite after source or OS updates.

