<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — ruby-bacon 1.2.0-1

[Work task #496](https://github.com/Nijida-Studio/Daruma-Project/issues/496)

## Verification summary

Native Ruby 4.1.0 and Rake 13.4.2 environment. Unchanged upstream CI command: 50 tests, 408 assertions, zero failures/errors. Staged and separately extracted CLI consumer each passed. Both unsigned binary RPMs and source RPM passed all five digest checks; no signature present. No duplicate package paths or cache ownership.

## Known errors

No observed native runtime failure in original suite or consumers.

## Acceptance and limitations

### Local migration

Both signed binary RPMs installed successfully on 2027-01-01. The trusted signature, normal transaction check, installed package verification and RPM database verification passed. The installed Bacon CLI passed 1 specification and 1 requirement with no errors or failures. No prior package required migration.

### Clean-guest acceptance

Pending final build in the dedicated VM.

### Other limitations

The obsolete upstream RDoc task alias was not exercised; the exact published CI test command was used. Optional Autotest integration was retained but not separately tested. No public release or independent upstream signer-key verification is claimed.
