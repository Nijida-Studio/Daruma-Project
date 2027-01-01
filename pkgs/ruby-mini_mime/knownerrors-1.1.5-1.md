<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — ruby-mini_mime 1.1.5-1

[Work task #520](https://github.com/Nijida-Studio/Daruma-Project/issues/520)

## Verification summary

2027-01-01. Exact release-date full original functional tests pass on both native Minitest versions, source, staged and independently extracted: nine tests, 23 assertions, zero failures, errors or skips per execution. All five digests per candidate passed.

## Known errors

Current MIME::Types 3.7.1 with data 3.2026.1229 fails the unchanged full parity test, also after executing the upstream database generator. Multipart `osm.pbf` and dot-prefixed `.htaccess` entries are available via explicit extension lookup in regenerated data but are not found by the filename-based lookup. Published release-date reference (MIME::Types 3.5.0 and data 3.2023.0808) passes unchanged. The shipped 2023 data is not a current exhaustive MIME registry. No source modification or test suppression was made.

## Acceptance and limitations

### Local migration

Both exact binary RPMs were locally signed, verified by the trusted RPM keyring and installed through the normal transaction. RPM and database verification passed. Both full original tests against the installed gem passed (9 runs, 23 assertions per profile, 0 failures, errors or skips). No historical MIME::Types package or gem was installed system-wide.

### Clean-guest acceptance

Pending. All test inputs are fixed in the source RPM and only staged privately.

### Other limitations

The separate upstream RuboCop lint job and benchmark targets were not executed. No public release.
