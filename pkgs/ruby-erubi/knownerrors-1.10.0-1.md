<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — ruby-erubi 1.10.0-1

[Work task #503](https://github.com/Nijida-Studio/Daruma-Project/issues/503)

## Verification summary

Full original functional CI `rake spec` passed unchanged under native Rake 13.4.2 and both Minitest profiles. Each source, staged and independently extracted gem run: 33 tests, 71 assertions, 0 failures/errors/skips. All five internal digests of the three locally built RPMs verified. Both binary RPMs subsequently passed trusted signature and installation verification.

## Known errors

Ruby 4.1 emits a non-fatal future frozen-string warning at `lib/erubi.rb:185`. No observed runtime failure in original suite or consumers; no source changes or suppression.

## Acceptance and limitations

### Local migration

Both signed binary RPMs were installed and verified on 2027-01-01. The trusted signature, normal transaction check, RPM package verification and database verification passed. The installed gem passed the unchanged original test suite with Minitest 5.26.2 and 6.1.0, 33 runs and 71 assertions each, zero failures/errors/skips. No previous package migration required.

### Clean-guest acceptance

Pending final build in the dedicated VM.

### Other limitations

Separate optional upstream `spec_w` and `spec_cov` targets need the Warning and SimpleCov gems respectively, not currently installed; neither is the original CI default. No other Ruby/OS profiles were tested. Public release and independent upstream signer-key verification are not claimed.
