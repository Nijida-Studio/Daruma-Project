---
package: drm-findutils
updated: 2026-12-27
---

# Known errors — drm-findutils

Release-spanning technical history. Record known build, test, packaging, platform and runtime defects including verified workarounds. On source, OS, SDK or toolchain updates, check whether workarounds remain necessary. Keep existing identifiers; record superseding corrections instead of deleting history. Detailed work, patches and acceptance remain in the linked issues. Original test semantics must be preserved; candidate fixes do not imply host installation or release. No raw build logs are duplicated here.

Categories distinguish confirmed upstream behavior issues (report to the original project; original Daruma components report to Daruma), Daruma build/packaging integration issues (report to Daruma), and original behavior mitigated by the Daruma build (Daruma handles the integration while upstream status is tracked separately). Unresolved attribution stays explicit rather than automatically routing the report upstream. Empty categories are omitted.

## Daruma build and packaging issues

### FINDUTILS-001 — Original timestamp and mount tests remain unresolved
- **Affected:** Findutils 4.11.0-1, APFS/Darwin.
- **Responsibility:** Daruma for integration investigation; separate upstream or platform attribution not yet established.
- **Disposition:** Open; deferred under [#149](https://github.com/Nijida-Studio/Daruma-Project/issues/149).
- **Symptom / impact:** Original time-boundary and mount traversal tests fail or hang. Results from older altered tests do not establish original semantic coverage.
- **Correction:** None accepted for these original failures; distinguish native filesystem/mount behavior from program defects.
- **Retest:** Repeat unchanged semantic checks once the native tool environment is complete.

