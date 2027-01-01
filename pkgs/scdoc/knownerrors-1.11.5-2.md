<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — scdoc 1.11.5-2

[Work task #408](https://github.com/Nijida-Studio/Daruma-Project/issues/408)

## Verification summary

No runtime error established during the ordinary 1.11.5-2 build and package audit. All 56 original checks passed, no skips/failures. ARM64 executable links Apple libSystem only; manual generation fixture and original manual-byte comparisons passed.

## Known errors

### SCDOC-001 — Upstream test-harness status reporting

- **Classification:** UB; upstream test-harness limitation, not an established runtime malfunction.
- **Affected:** upstream 1.11.5.
- **Symptom / impact:** In upstream `test/lib.sh`, `end()` emits `FAIL` if the observed exit code is unexpected but the final `printf` can still succeed, while `Makefile` invokes the scripts with `find ... -exec`.
- **Correction / workaround:** The Daruma SPEC enforces the original 9 scripts and 56 `OK` checks and rejects any reported `FAIL`. See [patch and packaging notes](patches.md). No upstream test assertion/expected status changes.
- **Verification / status:** Externally guarded; 56/56 pass. Reassess on upgrades if upstream changes the runner.

## Acceptance and limitations

### Local migration

Local signed upgrade from `drm-scdoc`/`drm-scdoc-debug` succeeded with complete signature and digest verification, no unrelated package changes, and working compatibility capabilities. Installed executable and dSYM UUID match. LLDB loaded the installed dSYM and listed `main.c` from the installed debugsrc path without a temporary source-map.

### Clean-guest acceptance

The clean VM build and upgrade have not yet been performed. Public release remains pending.

### Other limitations

None established.
