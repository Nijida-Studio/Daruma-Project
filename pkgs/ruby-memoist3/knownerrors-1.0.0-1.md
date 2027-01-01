<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — ruby-memoist3 1.0.0-1

[Work task #527](https://github.com/Nijida-Studio/Daruma-Project/issues/527)

## Verification summary

2027-01-01. Exact release source and published gem match. Normal DBS and unmodified source, staged and separately extracted original tests passed with Minitest 5.26.2: 32 runs and 152 assertions, zero failures, errors or skips.

## Known errors

No runtime error was established.

## Acceptance and limitations

### Local migration

Both binary RPMs passed the normal trusted signature and digest checks, transaction test, installation, RPM verification and database verification. The original installed-gem suite passed all 32 runs and 152 assertions without failures, errors or skips. The source RPM remains unsigned. No public release key was used.

### Clean-guest acceptance

Pending ordinary clean-guest build and acceptance.

### Other limitations

Independent performance benchmarks and unsupported historical Ruby engines were not executed. No public release.
