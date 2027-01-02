<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — puppeteer 25.7.0-1

[Work task #579](https://github.com/Nijida-Studio/Daruma-Project/issues/579)

## Verification summary

Normal DBS and independent extracted RPM verification passed the locked 26-package private graph and 2245 published file identities. Original three configuration tests passed. Separate original unit execution: 3 Puppeteer passes; 163 Core passes and one missing-browser failure. Actual browser launch acceptance is pending. No browser was installed or downloaded.

## Known errors

### PUPPETEER-001 — Original Chrome stable-channel path test

- **Classification:** Platform/test-environment prerequisite; not an established runtime defect.
- **Affected:** 25.7.0-1 unit test `PuppeteerNode.test.ts`, "returns the default path for a given Chrome channel".
- **Symptom / impact:** Upstream test expects Google Chrome stable at the macOS default path, which is not present.
- **Correction / workaround:** No assertion is suppressed and no Google Chrome or substitute is installed. Explicit RPM-owned Chromium executable integration is separately pending.
- **Verification / status:** One failed upstream assertion; browser-dependent suite and clean-guest integration outstanding.

## Acceptance and limitations

### Local migration

Candidate unsigned and not installed at time of build.

### Clean-guest acceptance

Pending. Native compatible Chromium is not yet available. The deliberately nonexistent executable path fails precisely at the requested executable check, demonstrating no browser fallback; this is not browser launch acceptance.

### Other limitations

No Chrome or Firefox browser binaries included. Upstream browsers package's installation/download and browser-dependent suites are not executed, intentionally avoiding alternative browser downloads. Rust's original local yarn install and browser-ui-test integration must retain the actual local node_modules workflow; this is a private RPM package, not a global dependency override. No source-unit type-check or full upstream browser matrix acceptance claimed.
