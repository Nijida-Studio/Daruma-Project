---
package: drm-automake
updated: 2026-12-27
---

# Known errors — drm-automake

Release-spanning technical history. Record known build, test, packaging, platform and runtime defects including verified workarounds. On source, OS, SDK or toolchain updates, check whether workarounds remain necessary. Keep existing identifiers; record superseding corrections instead of deleting history. Detailed work, patches and acceptance remain in the linked issues. Original test semantics must be preserved; candidate fixes do not imply host installation or release. No raw build logs are duplicated here.

Categories distinguish confirmed upstream behavior issues (report to the original project; original Daruma components report to Daruma), Daruma build/packaging integration issues (report to Daruma), and original behavior mitigated by the Daruma build (Daruma handles the integration while upstream status is tracked separately). Unresolved attribution stays explicit rather than automatically routing the report upstream. Empty categories are omitted.

## Daruma build and packaging issues

### AUTOMAKE-001 — Tool pathname differs in original diagnostic test
- **Affected:** Automake 1.19, earlier Daruma releases.
- **Responsibility:** Daruma for the build/packaging integration; link applicable upstream evidence without assuming upstream responsibility.
- **Disposition:** Corrected in Daruma 1.19-4; former syntax patch superseded.
- **Symptom / impact:** An absolute Autoconf path appeared in the warning instead of the expected tool name.
- **Correction:** Controlled Daruma PATH and canonical program names; removed the former patch. No change to the original warning assertion.
- **Verification:** Both original warning tests and the complete original suite passed; [#178](https://github.com/Nijida-Studio/Daruma-Project/issues/178).
- **Retest:** Recheck if launcher or tool-path resolution changes.

