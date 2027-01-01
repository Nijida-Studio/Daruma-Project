<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — ruby-erubi 1.10.0-1

[Work task #503](https://github.com/Nijida-Studio/Daruma-Project/issues/503)

## Verification summary

Full original functional CI `rake spec` passed unchanged under native Rake 13.4.2 and both Minitest profiles. Each source, staged and independently extracted gem run: 33 tests, 71 assertions, 0 failures/errors/skips. All five internal digests of the three locally built RPMs verified. Artifacts remain unsigned and not installed.

## Known errors

Ruby 4.1 emits a non-fatal future frozen-string warning at `lib/erubi.rb:185`. No observed runtime failure in original suite or consumers; no source changes or suppression.

## Acceptance and limitations

### Local migration

No previous package installed; local signing and trusted installation verification pending.

### Clean-guest acceptance

Pending final build in the dedicated VM.

### Other limitations

Separate optional upstream `spec_w` and `spec_cov` targets need the Warning and SimpleCov gems respectively, not currently installed; neither is the original CI default. No other Ruby/OS profiles were tested. Public release and independent upstream signer-key verification are not claimed.
