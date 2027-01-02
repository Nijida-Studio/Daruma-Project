<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — puppeteer

[Work task #578](https://github.com/Nijida-Studio/Daruma-Project/issues/578)

## Source patches

Release 1: none. Original published npm payload preserved.

Release 2: [Daruma housepatch](daruma-no-google-chrome.patch) ([#586](https://github.com/Nijida-Studio/Daruma-Project/issues/586)) intentionally removes branded Google Chrome channel discovery, Google Chrome for Testing / ChromeDriver download-resolution and installation, and branded cache fallback. The generic Chromium protocol family (upstream API identifier chrome), explicit executablePath, and Firefox provider are retained. The source and distributed JavaScript are patched together (five pairs); audit of original locked byte identities precedes the patch. Product policy, not an upstream bug. A configurable upstream policy may be proposed later; nothing has been submitted.

Patch SHA-256: `360d8dbed05c86736c76c5700a7c8daa4df5cacd72c074690ff0670f9647d98f`.

Three Core unit expectations intentionally changed for the policy: branded cache default, stable channel path, and branded headless-shell default now require explicit executable selection. The remaining 161 assertions/tests were unchanged and pass. All 164 policy-adjusted Core tests pass; three original Puppeteer config tests pass unchanged. [Policy test](puppeteer-policy-test.cjs) SHA-256 `e8126f92bd3e71461eb096c3d77b07129f62c1d6bb0fa38fd501fbbaaa3b4c1e` verifies actual extracted runtime negative controls without browser downloads. No actual Chromium browser run claimed.

## Daruma packaging and test harness

- Exact private module tree assembled through offline frozen Rust lock; no unpinned package install, browser download, project/user global packages or browser launch. Only generated .bin links and .yarn-integrity state are removed; the chromium-bidi upstream .browser metadata is intentionally preserved. Native wrapper calls absolute Daruma Node.
- The [audit helper](puppeteer-audit.cjs) verifies original lock hash, all 26 runtime package identities and all 2245 upstream published file bytes, rejecting extra/missing package files. Explicit staged path list is generated only after verification, and the private tree is independently verified after RPM extraction. SHA-256: `c457e2420f498c91af7308401d2f3f28a2bd7d577032f5c662caeea3f6d66fe7`.
- Original Puppeteer and Core unit tests run against the exact distributed JavaScript libraries; upstream published distribution omits test files. The exact upstream tagged TypeScript tests were compiled with upstream package-lock TypeScript 6.0.3, expect 30.4.1, sinon 22.1.0 and 98 verified locked test-only package entries. Single-file transpilation failed on an externally defined const enum (PageEvent); the subsequent full TypeScript program emit preserved the same asserts and handled const enum inlining. Result: 3 main unit passes; 163 Core unit passes and 1 original Google Chrome-channel path failure. Release 1: no runtime patch and no assertion changes.
- Regular DBS runs the original three browser-independent configuration unit tests and records exact missing-executable negative control. Actual browser-based acceptance awaits the RPM-owned Chromium, not an installed Google Chrome, a mock success, or fallback.
