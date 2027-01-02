<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors / acceptance limits — puppeteer 25.7.0-2

[Work task #579](https://github.com/Nijida-Studio/Daruma-Project/issues/579) · [Housepatch #586](https://github.com/Nijida-Studio/Daruma-Project/issues/586)

## Verification summary

Original three Puppeteer configuration unit tests passed unchanged. The separate 164 Core unit tests passed with precisely three product-policy expectations updated. Original R1 results remain documented separately. Normal DBS and independent extracted RPM policy test passed. The ten changed published files match the intended source and JavaScript patch pairs.

## Known errors

No new confirmed runtime defect. The removal of branded-channel discovery, branded cache fallback and Chrome for Testing installation is intentional Daruma product policy, not an upstream defect.

## Acceptance and limitations

Actual native Chromium launch, CDP session, headless shell and browser-required original test suite remain unverified. A deliberately missing explicitly configured executable is rejected without fallback; that is not successful browser launch. Chromium and Firefox provider logic otherwise remains, but there is no browser installation or download during this RPM build or installation. Signed and locally installed as a test provider on 2027-01-02; installed CLI and policy checks passed. Actual Chromium and clean-guest acceptance remain pending.
