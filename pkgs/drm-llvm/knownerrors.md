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
- **Disposition:** Candidate correction under [#329](https://github.com/Nijida-Studio/Daruma-Project/issues/329). Full DBS confirmation pending.
- **Symptom / impact:** The unchanged Clang Index module recovery regression stalled on the recursive mutex in the offload timer group destructor. A ten-second control run using the original library timed out.
- **Correction:** [llvm23-managed-offload-timers.patch](llvm23-managed-offload-timers.patch) uses LLVM's managed timer registry on demand. The original timing calls and upstream assertions are retained. The underlying mutex ownership issue remains unattributed.
- **Verification:** With the privately relinked library, the Index suite reported 369 passes including the regression, nine unsupported and one expected failure. Verbose Zlib and Zstd round trips preserved the input bytes and timing output through LLVM shutdown.
- **Retest:** Repeat the full original suites and native bundler checks on package and toolchain updates.

### LLVM-003 — Residual compiler-rt test failure
- **Affected:** LLVM 23.1.8 on Darwin 27.
- **Responsibility:** Daruma for integration investigation; separate upstream or platform attribution not yet established.
- **Disposition:** Open; one failure in the initial compiler-rt suite. Darwin/dead-strip.c passed the symbol check and failed the execution check. Initial LLVM and LLD suites passed.
- **Correction:** The underlying issue remains open. [#235 original suite receipt](https://github.com/Nijida-Studio/Daruma-Project/issues/235#issuecomment-8112087963).
- **Linker comparison:** [ODTS #343](https://github.com/Nijida-Studio/Daruma-Project/issues/343) verified identical Darwin/dead-strip.c sources on LLVM 21.1.8 and 23.1.8 with SDK 27.3. Apple ld 27200.0 passed the symbol checks but the linked image lacked __asan_globals and __asan_liveness. The diagnostic check received empty input. Both packaged Mach-O LLD versions retained these sections and passed the original test with -fuse-ld=lld. An isolated LLVM 21 DBS probe confirmed the result. The default Apple linker path remains unresolved.
- **Temporary Daruma workaround:** [Patch2](llvm23-temporary-dead-strip-lld.patch) selects the packaged LLD with -fuse-ld=lld only for Darwin/dead-strip.c. Both symbol and runtime checks remain mandatory. The default compiler and linker settings are unchanged. A passing test with LLD provides no assurance about Apple ld.
- **Open investigation:** Keep [#343](https://github.com/Nijida-Studio/Daruma-Project/issues/343) open to determine why Apple ld 27200.0 drops the metadata. Compare Mach-O section retention across Apple linker and SDK versions and check for an upstream correction. On each toolchain update, rerun the unpatched test with the default linker. Remove Patch2 when both checks pass with Apple ld and confirm in the full suite.
- **Retest:** Full original compiler-rt suite after diagnosis; self-host and independent build acceptance remain separate.

### LLVM-004 — Debug source staging and UUID validation
- **Affected:** LLVM 23.1.8 on Darwin arm64.
- **Responsibility:** Daruma packaging.
- **Disposition:** Candidate correction under [#329](https://github.com/Nijida-Studio/Daruma-Project/issues/329).
- **Symptom / impact:** A missing image UUID could bypass the comparison. The source copy retained a large temporary tar archive in the build tree.
- **Correction / verification:** Require a nonempty UUID, propagate pipeline failures and stream source files without AppleDouble metadata. A small isolated DBS probe verified a native C/C++ executable, its dSYM and byte-identical sources.
- **Retest:** Compare every image and debug source in a full package build.
