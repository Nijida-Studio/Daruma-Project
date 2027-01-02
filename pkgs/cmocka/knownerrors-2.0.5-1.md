<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — cmocka 2.0.5-1

[Work task #573](https://github.com/Nijida-Studio/Daruma-Project/issues/573)

## Verification summary

Normal native DBS completed with 92/92 original tests in each of shared and static configurations. Dynamic and static staged consumers both passed, and the matching Darwin dSYM/source mapping was verified. All six binary and one source RPMs passed five digest checks. All six binary RPMs were subsequently signed and verified on 2027-01-02.

## Known errors

No runtime error established.

## Acceptance and limitations

### Local migration

All six signed binary RPMs are installed and verified; both installed dynamic and static consumers passed.

### Clean-guest acceptance

Pending ordinary clean-guest build and acceptance.

### Other limitations

Generated Doxygen website is not packaged. No public release.
