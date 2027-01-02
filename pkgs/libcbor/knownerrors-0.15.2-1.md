<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — libcbor 0.15.2-1

[Work task #560](https://github.com/Nijida-Studio/Daruma-Project/issues/560)

## Verification summary

Normal native DBS completed with 33/33 original tests in each of shared and static configurations, using installed native CMocka 2.0.5. Dynamic and static staged consumers both passed, and matching Darwin dSYM/source mapping was verified. All six binary and one source RPMs passed five digest checks. All six binary RPMs were subsequently signed and verified on 2027-01-02.

## Known errors

No runtime error established.

## Acceptance and limitations

### Local migration

All six signed binary RPMs are installed and verified; both installed dynamic and static CBOR consumers passed.

### Clean-guest acceptance

Pending ordinary clean-guest build and acceptance.

### Other limitations

Generated Doxygen website is not packaged; no public release.
