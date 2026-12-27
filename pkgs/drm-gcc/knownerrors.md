---
package: drm-gcc
updated: 2026-12-27
---

# Known errors — drm-gcc

Release-spanning technical history. Record known build, test, packaging, platform and runtime defects including verified workarounds. On source, OS, SDK or toolchain updates, check whether workarounds remain necessary. Keep existing identifiers; record superseding corrections instead of deleting history. Detailed work, patches and acceptance remain in the linked issues. Original test semantics must be preserved; candidate fixes do not imply host installation or release. No raw build logs are duplicated here.

Categories distinguish confirmed upstream behavior issues (report to the original project; original Daruma components report to Daruma), Daruma build/packaging integration issues (report to Daruma), and original behavior mitigated by the Daruma build (Daruma handles the integration while upstream status is tracked separately). Unresolved attribution stays explicit rather than automatically routing the report upstream. Empty categories are omitted.

## Behavior issues addressed by the Daruma build

### GCC-001 — Condition-variable lifetime regression on Darwin
- **Affected:** GCC 16.2.0 / libstdc++, Darwin arm64.
- **Responsibility:** Daruma for package integration and the documented correction/workaround; original upstream/platform defect remains distinct.
- **Disposition:** Workaround verified; original platform defect remains distinct from the tested mitigation.
- **Symptom / impact:** Affected C++ condition-variable operations can hang after notification.
- **Workaround:** Cooperative `daruma-pthread` integration for selected libstdc++ operations. This is not a general replacement for Apple pthread; direct clients must opt in consistently.
- **Verification:** Native GCC and integration regressions verified; see [#87](https://github.com/Nijida-Studio/Daruma-Project/issues/87), [#95](https://github.com/Nijida-Studio/Daruma-Project/issues/95), [#76](https://github.com/Nijida-Studio/Daruma-Project/issues/76). Related: [daruma-pthread](../daruma-pthread/knownerrors.md).
- **Retest:** On macOS, SDK, GCC or runtime update; remove workaround only after verified replacement.

