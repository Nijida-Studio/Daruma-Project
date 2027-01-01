<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — nodejs

[Work task #533](https://github.com/Nijida-Studio/Daruma-Project/issues/533)

## Source patches

### Patch0 — CLDR 49 formatting

[node-26.15.1-cldr49-strict.patch](node-26.15.1-cldr49-strict.patch)

- **Symptom:** Date and time expectations failed with system ICU.
- **Root cause:** CLDR 49 changed the English year marker and Dublin time zone names.
- **Correction:** Compare exact version-specific dates and check both Dublin seasons.
- **Affected:** Node.js 26.15.1, Daruma bootstrap work and release 2.
- **Ownership and upstream status:** Daruma adaptation of [nodejs/node#66992](https://github.com/nodejs/node/commit/0f90fad89a80d116b55441798f6356ade94c8c8f).
- **Verification:** Two full pre-migration suites passed with this patch set. See [Stage 6 results](releases.md#release-records).
- **Retest/removal condition:** Check the next upstream tag for equivalent behavior and run the complete original suite before retiring this patch.

SHA-256: `4e34bb587dfdebe5bb24b92f431f574c06cc8c71113eafc4f0962d99d7418189`

### Patch1 — HTTP/2 upstream backport

[node-26.15.1-http2-68644.patch](node-26.15.1-http2-68644.patch)

- **Symptom:** The original HTTP/2 suite reported failures.
- **Root cause:** The upstream change corrects session handling.
- **Correction:** Apply the upstream change and its regression test.
- **Affected:** Node.js 26.15.1, Daruma bootstrap work and release 2.
- **Ownership and upstream status:** [nodejs/node#68644](https://github.com/nodejs/node/commit/614184a53d226b0eed38394b73927a0658d1f135).
- **Verification:** Two full pre-migration suites passed with this patch set. See [Stage 6 results](releases.md#release-records).
- **Retest/removal condition:** Check the next upstream tag for equivalent behavior and run the complete original suite before retiring this patch.

SHA-256: `5c22699497c5fdfacf5b636963a19c463982663d5663c12379f1493125d1394a`

### Patch2 — Shared nghttp2 expectations

[node-26.15.1-http2-68626-shared.patch](node-26.15.1-http2-68626-shared.patch)

- **Symptom:** HTTP/2 tests failed with the system library.
- **Root cause:** The test suite assumed a different library version.
- **Correction:** Keep exact expectations for the linked version.
- **Affected:** Node.js 26.15.1, Daruma bootstrap work and release 2.
- **Ownership and upstream status:** Daruma test adaptation of [nodejs/node#68626](https://github.com/nodejs/node/commit/9539c3e8fcae9436fae1ff6c65e014b5c71cf96b).
- **Verification:** Two full pre-migration suites passed with this patch set. See [Stage 6 results](releases.md#release-records).
- **Retest/removal condition:** Check the next upstream tag for equivalent behavior and run the complete original suite before retiring this patch.

SHA-256: `97153215e2d32e5c23d73658aa02a18f52a8e4a7ef97178385c41b2a3d16ca40`

### Patch3 — macOS watcher readiness

[node-26.15.1-macos-watcher-v6.patch](node-26.15.1-macos-watcher-v6.patch)

- **Symptom:** Watch tests sometimes missed changes.
- **Root cause:** Fixed delays did not prove delivery readiness. The host also exhibited independent FSEvents delays.
- **Correction:** Synchronize fixture changes with event delivery and child acknowledgements, isolate sync-write directories and batch VM probes.
- **Affected:** Node.js 26.15.1, Daruma bootstrap work and release 2.
- **Ownership and upstream status:** Daruma house patch, no upstream acceptance claimed.
- **Verification:** Two full pre-migration suites passed with this patch set. See [Stage 6 results](releases.md#release-records).
- **Retest/removal condition:** Check the next upstream tag for equivalent behavior and run the complete original suite before retiring this patch.

SHA-256: `5e214f08fa0f1181ce3418052ec7e80df2b6fe84d7577b8455d27153b925ca3f`

## Daruma packaging and test harness

The SPEC retains the configured shared libraries and runs the default upstream make test target. It clears inherited color controls, a dumb terminal setting and an external NODE_TEST_DIR. It preserves the original assertions. A separate local timing probe preceded the incremental checks only.

[nodejs-manifests.py](nodejs-manifests.py) builds exact lists for private npm resources, headers and DWARF-referenced local sources. It rejects unexpected hidden files after removing three upstream CI/release files and an empty npm configuration. System ICU supplies the locale data. No separate translation payload was found.

SHA-256: `c86cbc5cc738323d95fe7f8d2c5123f34f6442ae2c8faf5e2e732f4cf5c244a3`
