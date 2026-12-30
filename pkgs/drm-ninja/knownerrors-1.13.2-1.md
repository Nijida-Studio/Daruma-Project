# Known errors — Ninja 1.13.2-1 (Darwin arm64)

## Build and test issues

- **NINJA-001 (PB, technical platform characteristic; controlled test environment):** Darwin's `script(1)` PTY helper inserts an echoed EOF control marker when the test runner inherits closed stdin. The original output suite reported 12 mismatches consisting of that marker, not Ninja output differences. The SPEC runs all original Python tests with an idle, open stdin pipe, matching a normal idle terminal. Neither the upstream test source nor expected output is changed for this issue. Reassess the runner when upgrading macOS or the upstream test harness.
- **NINJA-002 (UB, upstream test defect; fixed upstream):** `test_issue_2621` assumed an ordering for two independent commands that may complete in either order. The independent replay observed the other order and the expected final duplicate-output error. Use upstream [PR #2771](https://github.com/ninja-build/ninja/pull/2771), merged 2026-05-11; exact commit `28d54089829808f5b8760eafaa312781c11acd60`. Its test requires failure, three output lines, both exact expected commands irrespective of order, and the same exact final diagnostic. Runtime source is unchanged. Remove the backport once the selected release includes the commit.

## Runtime behavior

No runtime failure established by the completed ordinary native package acceptance. Both corrected regular DBS and independent source-only replay passed all 409 C++ tests and 48 applicable Python tests (one original Windows-only test skipped). Interactive browse UI not launched during qualification.

## Deferred optional tooling (not runtime defects)

The shipped scanner sources and original AsciiDoc manual are included. Native re2c scanner regeneration and AsciiDoc HTML rendering are to be evaluated as optional tools for complete Virgin Daruma capability; neither was silently substituted by Homebrew nor fetched at build time.
