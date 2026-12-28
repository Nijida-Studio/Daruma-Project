# drm-tk 8.6.19-1 — known errors

[Daruma #347](https://github.com/Nijida-Studio/Daruma-Project/issues/347) · Native Darwin arm64 · Candidate, not yet installed · 2026-12-28

## TK-001 — Build/test acceptance: Aqua GUI suite incomplete

Native compilation and staging completed successfully. The individual original `bind.test` run reported 543 passes, three upstream `nonPortable` skips and no failures. The full classic suite stalled at two points during interactive testing on macOS 27.2.1. The first stall cleared after a focus change; the second did not. The incomplete log contains 208 distinct failed test names, primarily layout and window-management assertions. The classic run was deliberately terminated; the themed suite was not reached. No final aggregate or runtime acceptance can be inferred.

The native GUI test environment remains under investigation. The diagnostic invocation had a different Tcl script search path from the SPEC's intended override; upstream CI uses macOS 15. Neither difference has been established as the cause. The process did not terminate with a crash during the observed run, but failures or user-visible runtime defects cannot yet be ruled out. No security permissions were changed, and neither source code nor test assertions were modified.

- **Category:** unclassified pending evidence (FP/PB/UB not assigned).
- **Responsibility:** Daruma owns completion of package acceptance and documenting the test environment. Any confirmed upstream defect belongs to the corresponding upstream project.
- **Disposition:** deferred by project decision, 2026-12-28. The issue remains open; a separate, undisturbed Aqua session and the intended native Tcl path are needed for a comparable rerun of both original suites. Reassess during the MS8 entry gate at the latest. This record is not a passed test result or authorization to install a package.
- **Runtime behavior:** not assessed by the incomplete GUI suite; no confirmed runtime defect or workaround claimed.
