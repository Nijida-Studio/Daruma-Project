<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — nodejs 26.15.1-2

[Work task #534](https://github.com/Nijida-Studio/Daruma-Project/issues/534)

## Verification summary

The clean 26.15.1-2 build passed all 16 tool tests, 308 C++ tests and 7,684 JS/addon tests. The staged binary passed the three default locale checks. No new runtime failure was observed. All six original artifacts passed header and payload digest checks. The five binary RPMs were subsequently signed and verified with the trusted local build key on 2027-01-02. The source RPM remains unsigned.

Two incremental pre-migration runs passed all 16 tool, 308 C++ and 7,684 JavaScript/addon tests including the 100 watcher cases. The earlier external-directory run passed 7,683 of 7,684 JavaScript/addon cases. The staged npm and npx commands both reported 11.21.3. See [release records](releases.md#release-records) for the separate clean build.

## Known errors

### NODEJS-001 — Delayed macOS file events

- **Classification:** PB observed on one host. Underlying cause unresolved.
- **Affected:** 26.15.1 watcher tests during bootstrap and migration checks.
- **Symptom / impact:** Direct Apple FSEvents observations reached 53.9 seconds. Some restart checks allow ten seconds.
- **Correction / workaround:** [Watcher synchronization](patches.md#patch3--macos-watcher-readiness) and recovery of host event delivery after restart.
- **Verification / status:** Mitigated on this host. No permanent system fix established.

### NODEJS-002 — Relative paths in test snapshots

- **Classification:** Local build environment.
- **Affected:** 26.15.1 with an external NODE_TEST_DIR.
- **Symptom / impact:** test-output-test-runner-watch-spec printed a different relative fixture path.
- **Correction / workaround:** Use the default directory inside the private build tree.
- **Verification / status:** Both subsequent full checks passed unchanged snapshots.

## Acceptance and limitations

### Local migration

All five signed binaries were installed and verified on Sallah on 2027-01-02. No prior Node.js RPM was installed, so a live legacy upgrade was neither needed nor tested. The npm command provider is nodejs-npm; native node/npm/npx, a compiled N-API addon and an offline npm project check passed.

### Clean-guest acceptance

Pending installation, upgrade, locale checks and native addon compilation in a clean guest.

### Other limitations

Tests cover the current Apple Silicon host. Earlier link steps warned about libraries targeting a newer macOS than the compiler deployment target. Compatibility with older releases is unverified.
