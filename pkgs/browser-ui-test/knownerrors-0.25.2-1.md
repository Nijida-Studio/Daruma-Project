<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors / acceptance limits — browser-ui-test 0.25.2-1

[Work task #585](https://github.com/Nijida-Studio/Daruma-Project/issues/585)

## Verification summary

Five original independent suites pass without alterations; the original GUI fixture with deliberately missing executable path rejects the requested path with nonzero exit. This is a negative control and not actual browser acceptance.

## Known errors

No confirmed runtime defect. Browser-dependent `ui-test`, `exported-test`, full `test` and aggregate `all-test` have not been accepted: compatible RPM-owned Chromium is required. No substitute browser or download is used.

## Acceptance and limitations

Regular DBS succeeded using exact installed Daruma Puppeteer 25.7.0-2. Five independent original suites again passed against extracted candidate files and the actual installed Puppeteer. The signed RPM was installed and verified on 2027-01-02; installed CLI and actual Puppeteer module resolution passed. Real browser launch and clean guest acceptance remain pending.
