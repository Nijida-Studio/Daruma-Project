---
package: drm-texinfo
updated: 2026-12-27
---

# Known errors — drm-texinfo

Release-spanning technical history. Record known build, test, packaging, platform and runtime defects including verified workarounds. On source, OS, SDK or toolchain updates, check whether workarounds remain necessary. Keep existing identifiers; record superseding corrections instead of deleting history. Detailed work, patches and acceptance remain in the linked issues. Original test semantics must be preserved; candidate fixes do not imply host installation or release. No raw build logs are duplicated here.

Categories distinguish confirmed upstream behavior issues (report to the original project; original Daruma components report to Daruma), Daruma build/packaging integration issues (report to Daruma), and original behavior mitigated by the Daruma build (Daruma handles the integration while upstream status is tracked separately). Unresolved attribution stays explicit rather than automatically routing the report upstream. Empty categories are omitted.

## Daruma build and packaging issues

### TEXINFO-001 — Generated release files trigger unnecessary regeneration
- **Affected:** Texinfo 7.3, patched Daruma build.
- **Responsibility:** Daruma for the build/packaging integration; link applicable upstream evidence without assuming upstream responsibility.
- **Disposition:** Corrected in Daruma 7.3-8.
- **Symptom / impact:** Inconsistent release file modification times triggered inappropriate Autotools regeneration during build.
- **Correction:** Preserve original release-generation ordering when applying synchronized configure patches. No upstream test change.
- **Verification:** [#180](https://github.com/Nijida-Studio/Daruma-Project/issues/180).
- **Retest:** Check regeneration behavior after upstream configure changes.

### TEXINFO-003 — Optional Darwin locale collation comparisons
- **Affected:** Texinfo 7.3-8, Darwin locale environment.
- **Responsibility:** Daruma for integration investigation; separate upstream or platform attribution not yet established.
- **Disposition:** Open; deferred under [#216](https://github.com/Nijida-Studio/Daruma-Project/issues/216).
- **Symptom / impact:** Native US sorting differs from GNU expectations; Swedish locale name rejected. Standard package acceptance was separate.
- **Correction:** None accepted. Original expected outcomes remain documented.
- **Retest:** Run both unchanged checks after the complete native dependency environment is available.

## Behavior issues addressed by the Daruma build

### TEXINFO-002 — Nondeterministic API documentation references
- **Affected:** Texinfo 7.3, native Perl/XS.
- **Responsibility:** Daruma for package integration and the documented correction/workaround; original upstream/platform defect remains distinct.
- **Disposition:** Corrected in Daruma 7.3-8.
- **Symptom / impact:** Existing anchors were reported missing during API documentation generation. Unicode encoding defects were identified in native and Perl implementations.
- **Correction / verification:** Correct production encoding behavior; original inputs and assertions retained. Regular and separate parser suites passed. [#184](https://github.com/Nijida-Studio/Daruma-Project/issues/184), [#187](https://github.com/Nijida-Studio/Daruma-Project/issues/187), [#190](https://github.com/Nijida-Studio/Daruma-Project/issues/190).
- **Retest:** Recheck Unicode references when source, Perl or compiler changes.

