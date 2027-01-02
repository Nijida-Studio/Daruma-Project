<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors / acceptance limits — depot_tools 2026.12.30-1

[Work task #629](https://github.com/Nijida-Studio/Daruma-Project/issues/629)

## Verification summary

Actual native gclient/fetch help and original local checkout tests passed. Original Git integration six stderr-deprecation failures corrected with source portability patch; full original 44 then passed without assertion changes. Normal DBS 894 original tests, 890 pass and 4 upstream skips, no failures. Actual extracted RPM independently checked with pinned loopback-only Git checkout and no bootstrap.

## Known errors

- Native Python 3.15 deprecated textual commonprefix and notifyAll. Product patch replaces these with path-component and current threading operations; no warning suppression. Original test failure retained in history for traceability.

## Acceptance and limitations

Local Git checkout and original fake-CIPD/GCS fixture success do not establish real cloud-service transfers. The native CIPD companion and actual gsutil provider are not included; Daruma explicitly rejects automatic gsutil bootstrap. No complete public Chromium checkout/build has been started. The embedded older Chromium source pin, SDK and runtime compatibility require separate acceptance. No automated cloud bootstrap or alternate browser downloads. Signed and installed on Sallah; RPM verification and installed gclient/fetch command help passed. Cloud transport and Chromium acceptance remain with the Chromium preflight work.
