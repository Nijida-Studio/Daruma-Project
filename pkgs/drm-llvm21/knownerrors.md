---
package: drm-llvm21
updated: 2026-12-29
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
- **Disposition:** Candidate correction under [#329](https://github.com/Nijida-Studio/Daruma-Project/issues/329). Full DBS confirmation pending.
- **Symptom / impact:** The unchanged Clang Index module recovery regression stalled on the recursive mutex in the offload timer group destructor. A ten-second control run using the original library timed out.
- **Correction:** [llvm21-managed-offload-timers.patch](llvm21-managed-offload-timers.patch) uses LLVM's managed timer registry on demand. The original timing calls and upstream assertions are retained. The underlying mutex ownership issue remains unattributed.
- **Verification:** With the privately relinked library, the Index suite reported 362 passes including the regression, nine unsupported and one expected failure. Verbose Zlib and Zstd round trips preserved the input bytes and timing output through LLVM shutdown.
- **Retest:** Repeat the full original suites and native bundler checks on package and toolchain updates.

### LLVM21-005 — Residual compiler-rt test failures
- **Affected:** LLVM 21.1.8 on Darwin 27.
- **Responsibility:** Daruma for integration investigation; separate upstream or platform attribution not yet established.
- **Disposition:** The full build at d8b38da reported six unexpected SanitizerCommon LSan failures and one ASan failure after LLVM21-009. The focused LLVM21-010 run resolved five LSan failures. LLVM21-011 addresses the sixth LSan failure in the supplemental configuration. The Apple ld issue in ASan Darwin/dead-strip.c remains open.
- **Correction:** No final package acceptance; distinguish confirmed causes as separate entries after diagnosis. [#324](https://github.com/Nijida-Studio/Daruma-Project/issues/324).
- **Linker comparison:** [ODTS #343](https://github.com/Nijida-Studio/Daruma-Project/issues/343) verified identical Darwin/dead-strip.c sources on LLVM 21.1.8 and 23.1.8 with SDK 27.3. Apple ld 27200.0 passed the symbol checks but the linked image lacked __asan_globals and __asan_liveness. The diagnostic check received empty input. Both packaged Mach-O LLD versions retained these sections and passed the original test with -fuse-ld=lld. An isolated LLVM 21 DBS probe confirmed the result. The default Apple linker path remains unresolved.
- **Temporary Daruma workaround:** [Patch9](llvm21-temporary-dead-strip-lld.patch) selects the packaged LLD with -fuse-ld=lld only for Darwin/dead-strip.c. Both symbol and runtime checks remain mandatory. The default compiler and linker settings are unchanged. A passing test with LLD provides no assurance about Apple ld.
- **Open investigation:** Keep [#343](https://github.com/Nijida-Studio/Daruma-Project/issues/343) open to determine why Apple ld 27200.0 drops the metadata. Compare Mach-O section retention across Apple linker and SDK versions and check for an upstream correction. On each toolchain update, rerun the unpatched test with the default linker. Remove Patch9 when both checks pass with Apple ld and confirm in the full suite.
- **Retest:** Fresh complete original compiler-rt suite; never waive failures.

### LLVM21-006 — Debug source staging and UUID validation
- **Affected:** LLVM 21.1.8 on Darwin arm64.
- **Responsibility:** Daruma packaging.
- **Disposition:** Candidate correction under [#329](https://github.com/Nijida-Studio/Daruma-Project/issues/329).
- **Symptom / impact:** A missing image UUID could bypass the comparison. The source copy retained a large temporary tar archive in the build tree.
- **Correction / verification:** Require a nonempty UUID, propagate pipeline failures and stream source files without AppleDouble metadata. A small isolated DBS probe verified a native C/C++ executable, its dSYM and byte-identical sources.
- **Retest:** Compare every image and debug source in a full package build.

### LLVM21-008 — Group inheritance in short Darwin test paths
- **Affected:** LLVM 21.1.8 when a private directory under /tmp inherits a group outside the build user's groups.
- **Responsibility:** Daruma test environment, tracked in [#339](https://github.com/Nijida-Studio/Daruma-Project/issues/339).
- **Disposition:** Candidate correction. The initial full run of 1f9a2ae retained the failing FileSystemTest.permissions result.
- **Symptom / impact:** Darwin inherits the directory group. The wheel group on the test files prevented the setgid checks from observing their requested modes.
- **Correction / verification:** Set only the new mode-0700 test directory to the builder's effective group. The same unmodified LLVM 21 test failed with wheel and passed with the effective group. LLVM 23 already changes its test file group. A DBS probe passed all 42 file-system and socket tests, including all four socket cases.
- **Retest:** Keep the short path and all upstream assertions. Recheck the full suite when changing the host or LLVM release.

## Behavior issues addressed by the Daruma build

### LLVM21-007 — SDK 27 text stubs rejected during native arm64 linking
- **Affected:** LLVM 21.1.8 ld64.lld with SDK 27.2 and its arm64e.x1 entries.
- **Responsibility:** Daruma compatibility backport from LLVM 23.1.8 under [#338](https://github.com/Nijida-Studio/Daruma-Project/issues/338).
- **Disposition:** Candidate correction. The ongoing full build of 1f9a2ae predates this patch.
- **Symptom / impact:** TextAPI rejects the unrecognized slice in libc++.tbd and libSystem.tbd before selecting the requested ordinary arm64 slice.
- **Correction:** [Patch6](llvm21-textapi-arm64e-x1.patch) adds a distinct architecture name and Mach-O subtype 12, preserving all previous enum values and unknown-name rejection. No SDK files or original test expectations change.
- **Verification:** A separate DBS probe applied all five file changes to the release sources. All 124 TextAPI tests including the new mixed-slice regression passed. Native C and C++ consumers linked and ran against unmodified SDKs 26.5, 27.2 and 27.3 at deployment target 13.0. The private library passed 470 LLD tests and three separately invoked LLD unit tests with the original fixtures.
- **Retest:** Confirm in the next full DBS build and independent source rebuild before acceptance.

### LLVM21-009 — Darwin arm64 runtime classifications differ between LLVM releases
- **Affected:** LLVM 21.1.8 on Darwin arm64. The baseline under LLVM21-005 remains open.
- **Responsibility:** Daruma backport of the [LLVM 23.1.8 test policy](https://github.com/llvm/llvm-project/tree/llvmorg-23.1.8/compiler-rt/test), tracked in [#340](https://github.com/Nijida-Studio/Daruma-Project/issues/340).
- **Disposition:** Classification only. [Patch7](llvm21-darwin-compiler-rt-expectations.patch) adds two ARM ASan and one Darwin arm64 UBSan expected-failure directives, with no changes to test commands or assertions. Unexpected passes remain failures. Darwin/dead-strip.c is unaffected.
- **Coverage:** Upstream omits the Darwin arm64 SanitizerCommon LSan configuration from the default suite because of [LLVM #131678](https://github.com/llvm/llvm-project/issues/131678). Daruma runs it separately and requires success. See LLVM21-010 for the follow-up on the six failures. A missing configuration or failed run blocks the package.
- **Verification:** A dedicated DBS probe matched all three patched test files byte-for-byte against the authenticated 23.1.8 archive. It checked the CMake selection, lit conditions and all 245 original LSan test names. The previous full run stopped under the disk reserve rule. Its 63 additional temporary-file failures after termination are not a valid completion.
- **Retest:** Confirm both groups in a clean full build and independent rebuild. Revisit the classifications on SDK or compiler changes and remove superseded backports.

### LLVM21-010 — Darwin arm64 thread storage omitted from leak checks
- **Affected:** LLVM 21.1.8 on Apple Silicon. [ODTS #341](https://github.com/Nijida-Studio/Daruma-Project/issues/341).
- **Cause:** The runtime reported an empty thread-local storage range. LSan could report live allocations referenced through pthread keys as leaks.
- **Correction:** [Patch8](llvm21-darwin-arm64-tls.patch) backports [LLVM #242018](https://github.com/llvm/llvm-project/commit/4a3ac30a53ba0417941cab04f51c6ce8a8a67feb), including the upstream assertions for the main and worker threads. No suppressions or changed expectations.
- **Verification:** Both strengthened thread tests failed before the change and passed afterwards. The private runtime restored getpw_getgr.cpp, options-help.cpp, printf-ldbl.c, sanitizer_coverage_stack_depth.cpp and scanf-ldbl.c. Of 245 tests, 88 passed, 148 were unsupported, eight failed as expected and one failed unexpectedly. The remaining deduplication test reports FOO() instead of bar as the second frame.
- **Retest:** Require the original primary and supplemental suites in a full DBS build and independent rebuild. Remove the patch once the source includes the upstream correction.

### LLVM21-011 — Missing caller in Darwin arm64 LSan stack traces
- **Affected:** LLVM 21.1.8 supplemental Darwin arm64 LSan tests. [ODTS #342](https://github.com/Nijida-Studio/Daruma-Project/issues/342).
- **Cause:** LLVM 21 disables slow unwinding on Apple targets in sanitizer_stacktrace.h. The compiled leaf function in Posix/dedup_token_length_test.cpp had no frame record. Fast unwinding skipped bar and reported FOO() as the second frame.
- **Daruma adjustment:** Pass -mno-omit-leaf-frame-pointer via the upstream lit append_target_cflags parameter only for the supplemental LSan test programs. The test binary now sets up a frame in the leaf. The installed compiler defaults, upstream test sources, RUN lines and assertions are unchanged. This does not fix unwinding of arbitrary programs built without leaf frames.
- **Verification:** With Patch8 alone, 88 tests passed and one failed unexpectedly. With leaf frames retained, 89 passed, 148 were unsupported and eight failed as expected. All 245 cases were retained.
- **Retest:** Repeat with default flags after Darwin unwinder or Clang updates. Remove the setting when the complete stack is available by default.

### LLVM21-012 — Mach-O metadata for CPython JIT stencil generation
- **Affected** — LLVM 21.1.8 on Darwin arm64 with assertions enabled, building [CPython 3.15.3 for #171](https://github.com/Nijida-Studio/Daruma-Project/issues/171).
- **Cause** — The generic file summary wrote named JSON fields inside the driver's array before opening a file object. The tool exited before the Python reader received any output. Ordinary external symbol markers also used raw text. LLVM documents this output style for ELF. Mach-O support remains unconfirmed.
- **Daruma adjustment** — [Patch10](llvm21-readobj-macho-json-171-ce7f401cdff4.patch) scopes the JSON summary and sections to one file and emits two independent symbol flags as booleans. Text output, shared printers, LLVM assertions and the CPython reader are unchanged. This is a downstream patch.
- **Verification** — Isolated 21.1.8-2 DBS and independent source RPM builds each recorded 77,375 passes, 118 expected failures, 44,298 unsupported and 228 skipped across five suites. No unexpected results. CPython generated arm64 JIT stencils and reported the JIT enabled by default. This covers the consumer's request only.
- **Retest** — Keep LLVM 21 through MS8. Recheck the supported interface and the full Python build before carrying this change to a later toolchain. Remove it when an equivalent upstream change is verified.

### LLVM21-003 — Incorrect Darwin/macOS host version mapping
- **Affected:** LLVM 21.1.8, Darwin 27.
- **Responsibility:** Daruma for package integration and the documented correction/workaround; original upstream/platform defect remains distinct.
- **Disposition:** Candidate correction; final suite pending.
- **Symptom / impact:** Native host version reported incorrectly.
- **Correction / verification:** Backport current upstream mapping; original host and triple tests passed in retained diagnosis. [#324](https://github.com/Nijida-Studio/Daruma-Project/issues/324).
- **Retest:** Repeat the original suite after source or OS updates.
