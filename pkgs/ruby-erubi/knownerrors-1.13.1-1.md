<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — ruby-erubi 1.13.1-1

[Work task #513](https://github.com/Nijida-Studio/Daruma-Project/issues/513)

## Verification summary

2027-01-01. Exact source and published gem match. Normal DBS build and unmodified source, staged and extracted original tests passed with Minitest 5.26.2 and 6.1.0: 100 runs and 173 assertions per execution; zero failures, errors or skips.

## Known errors

No runtime error established. The historical CI Rake patch is included upstream and is no longer necessary.

## Acceptance and limitations

### Local migration

Both binary RPM candidates and source RPM passed all five digest checks but remain unsigned. Signed upgrade and installed consumer acceptance are pending; 1.10.0-1 remains installed.

### Clean-guest acceptance

Pending ordinary clean-guest build and acceptance.

### Other limitations

Optional coverage target was not executed. No public release.
