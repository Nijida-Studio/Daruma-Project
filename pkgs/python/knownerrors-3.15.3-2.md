<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — python 3.15.3-2

[Work task #419](https://github.com/Nijida-Studio/Daruma-Project/issues/419)

## Verification summary

The installed predecessor 3.15.3-1 passed the ordinary standard original regression target with 52,165 reported tests, 2,576 individual skips, 473 successful test files, 83 expected file skips and five resource exclusions, no failures or reruns. Its current runtime/development/debug packages are installed with the experimental LLVM 21 JIT. Separate native imports, C-extension/embedding consumer and optional headless Tcl/IDLE checks passed. The first release-2 local build also passed the full original suite with identical reported counts; extraction identified missing pip payload (PYTHON-004), so that candidate was rejected. The corrected normal build and full extracted audit succeeded independently: 52,165 reported tests, 2,576 individual skips, 473 test files OK, 83 expected file skips and five resource exclusions, 0 unexpected failures. All 116 native modules built/imported; JIT execution 3/3 tests, core imports and SQLite, normal pip scripts and RECORD, dynamic C-extension/embedding, static embedding with shared native intl, 81 matching ARM64 binary/dSYM pairs and package-only LLDB source listing passed. All eight binary manifests and the source RPM were verified at build time; six non-GUI binary RPMs were subsequently signed and installed, as documented below.

## Known errors

### PYTHON-001 — Native test launcher and UNIX socket paths

- **Classification:** PB (Darwin loader and UNIX socket path behavior); host-side test-environment limitation.
- **Affected:** 3.15.3 bootstrap and release 2 test environment.
- **Symptom / impact:** In the first JIT-enabled qualification, child processes could not load libpython from the final uninstalled prefix when their shell/empty environment did not preserve `DYLD_LIBRARY_PATH`; long build paths exceeded the native UNIX socket limit.
- **Correction / workaround:** Private test-only launcher copy with matching short absolute libpython path, normal ad-hoc Apple code signing of this copy, short private `TMPDIR`, original staged binary/library unchanged. See [patch and harness notes](patches.md).
- **Verification / status:** All nine previously failing file groups passed in the corrected release-1 run. Same harness retained; corrected release-2 original regression run passed with identical reported counts, not a source change.

### PYTHON-002 — Test group and terminfo provider mismatch

- **Classification:** Build-host integration issue, exact upstream classification unresolved.
- **Affected:** 3.15.3 bootstrap and release-2 test environment.
- **Symptom / impact:** Initial qualification compared Daruma `id`'s 16 groups with Darwin/Python's matching 25, and PyREPL found a system terminfo database before Daruma ncurses data.
- **Correction / workaround:** Test-only native Darwin `id` path and explicit Daruma `TERMINFO` database. Original test inputs and outcomes preserved.
- **Verification / status:** Corrected release-1 full regression suite passed without changes to assertions. Retained in corrected release 2; original regression suite passed, no evidence here of a Python runtime defect.

### PYTHON-003 — Custom-prefix embedding link flags

- **Classification:** Unresolved configuration/metadata behavior; no source defect asserted.
- **Affected:** 3.15.3-1 and corrected 3.15.3-2 at the independent Darwin prefix.
- **Symptom / impact:** The installed `python3-config --embed --ldflags` names `-lpython3.15 -lintl` but omits the independent Python library directory. A consumer that invokes the compiler outside the prefix may need explicit `-L` paths.
- **Correction / workaround:** Use `PKG_CONFIG_PATH=/opt/daruma.opt/python/lib/pkgconfig` and `pkgconf --cflags --libs python-3.15-embed`, or explicit Python and Daruma linker directories when using `python3-config`; set the Apple SDK explicitly. Release 2 declares gettext-devel for the reported `-lintl` dependency. No global PATH modification.
- **Verification / status:** Both prior SDK C consumers linked with the correct explicit directories. The corrected extracted `python3-config --embed --ldflags` retains that behavior; pkgconf with the candidate prefix resolved `-L` correctly, and the native C extension and embedded interpreter passed with the selected macOS 27.3 SDK. No unverified metadata patch.

### PYTHON-004 — Bundled pip omitted when rebuilding over installed Python

- **Classification:** Confirmed package-staging defect; upstream category unresolved.
- **Affected:** Initial 3.15.3-2 migration candidate on an installed 3.15.3-1 predecessor.
- **Symptom / impact:** The normal native build and standard original suite passed, but the main RPM lacked pip's installed module and `pip3`, `pip3.15`. Upstream `make install` invoked `ensurepip --root=...`, which reported installed predecessor pip 26.3 already satisfied. An upgrade using this candidate would have lost previously installed pip payload.
- **Correction / workaround:** The corrected package recipe runs upstream offline bundled-wheel ensurepip with the explicit root-only pip `--ignore-installed` option, without uninstalling or changing the live Python. Verify its actual staged module and script paths, shebangs, version and extracted RECORD. See [patch and harness notes](patches.md).
- **Verification / status:** A private empty-root preflight using the installed predecessor's identical bundled wheel reproduced the intended staged payload; pre-existing pip files remained hash-identical. Corrected full normal build and extracted core-only pip/RECORD checks passed. Both actual generated CLI script hashes match pip RECORD; installed predecessor hashes are unchanged. Corrected and verified in the signed local upgrade: installed pip module and both final-prefix scripts are owned by python 3.15.3-2 and run pip 26.3. Clean-guest migration pending. The earlier candidate is not accepted or installable.

## Acceptance and limitations

### Local migration

Release 2 is a normal update to `python`, not parallel versions. Legacy main/devel/debug and optional Tkinter/IDLE package capabilities have versioned compatibility Provides/Obsoletes. Corrected local candidate build and payload audit passed. Eight manifests reviewed: no hidden paths, no stray build/temp/log paths, no duplicate regular file ownership. Sole shared directory is the versioned debug parent, deliberately held by both symbol/source RPMs. Legitimate bytecode retained. Six non-GUI RPMs signed and installed after normal transaction test; the three predecessor RPMs were replaced and no other packages changed. All installed package verification, database checks, native interpreter/pip, C extension, dynamic and static embedding and LLDB installed-source lookup passed. Tkinter and IDLE remain uninstalled.

### Clean-guest acceptance

A complete native build in the planned clean Darwin build guest provides final dependency and environment evidence; do not infer it from the Sallah bootstrap. Verify independent installed source lookup with matching dSYM/debugsrc and no original BUILD tree; signed upgrade and ownership checks are pending. No separate SRPM replay is required.

### Other limitations

- The historical package creates `/opt/daruma.opt/python` implicitly, and the package-specific license directory likewise lacks an explicit directory ownership entry; the candidate preserves this while enumerating its discrete children. After isolated upgrade review, refine those two package-specific parents with explicit `%dir` declarations at a subsequent revision. Common `/usr/local/src/debug` ownership is a separate shared skeleton-level follow-up. This is directory ownership policy refinement, not evidence of duplicate regular files or runtime failure.
- The upstream standard test target excludes interactive GUI resources. `python-tkinter`/`python-idle` are deliberately optional and not installed at present. The headless Tcl import check is not interactive Aqua verification. Follow [TK-001](../drm-tk/knownerrors-8.6.19-1.md#tk-001--buildtest-acceptance-aqua-gui-suite-incomplete).
- Native JIT is experimental; LLVM 21.1.8-2 is the accepted build provider, not an interpreter runtime dependency. LLVM 23 comparison is deferred to [#325](https://github.com/Nijida-Studio/Daruma-Project/issues/325). No production use assumption or source-level LLVM 23 compatibility claim.
