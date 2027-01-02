<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — libfido2 1.17.0-1

[Work task #566](https://github.com/Nijida-Studio/Daruma-Project/issues/566)

## Verification summary

Normal native DBS completed with 8/8 original regression groups passing. Dynamic and static staged consumers both passed, and four matching Darwin dSYMs/source mappings were verified. Native libcbor, OpenSSL, zlib, IOKit and CoreFoundation linkage verified. All seven binary and one source RPMs passed five digest checks. All seven binary RPMs were subsequently signed and verified on 2027-01-02.

## Known errors

No runtime error established.

## Acceptance and limitations

### Local migration

All seven signed binary RPMs are installed and verified; installed dynamic and static allocation/free consumers passed.

### Clean-guest acceptance

Pending ordinary clean-guest build and acceptance.

### Other limitations

Physical YubiKey interaction and user SSH authentication are separate user-approved acceptance steps; no actual hardware configuration is performed. No public release.
