---
package: daruma-pthread
updated: 2026-12-27
---

# Known errors — daruma-pthread

Release-spanning technical history. Record known build, test, packaging, platform and runtime defects including verified workarounds. On source, OS, SDK or toolchain updates, check whether workarounds remain necessary. Keep existing identifiers; record superseding corrections instead of deleting history. Detailed work, patches and acceptance remain in the linked issues. Original test semantics must be preserved; candidate fixes do not imply host installation or release. No raw build logs are duplicated here.

Categories distinguish confirmed upstream behavior issues (report to the original project; original Daruma components report to Daruma), Daruma build/packaging integration issues (report to Daruma), and original behavior mitigated by the Daruma build (Daruma handles the integration while upstream status is tracked separately). Unresolved attribution stays explicit rather than automatically routing the report upstream. Empty categories are omitted.

## Behavior issues addressed by the Daruma build

### PTHREAD-001 — Cooperative condition-variable workaround scope
- **Affected:** Darwin arm64, daruma-pthread 0.1.0; selected GCC/libstdc++ clients.
- **Responsibility:** Daruma for package integration and the documented correction/workaround; original upstream/platform defect remains distinct.
- **Disposition:** Workaround verified for participating clients; not a universal pthread correction.
- **Symptom / impact:** Original condition-variable lifetime defect described in [GCC-001](../drm-gcc/knownerrors.md).
- **Workaround / verification:** The separate process-private cooperative runtime is used by participating clients. See [#87](https://github.com/Nijida-Studio/Daruma-Project/issues/87) and [#95](https://github.com/Nijida-Studio/Daruma-Project/issues/95). Direct pthread consumers are not automatically covered.
- **Retest:** Reverify integration with new GCC, Apple SDK and macOS releases.

