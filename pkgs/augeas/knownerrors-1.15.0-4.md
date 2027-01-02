<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — augeas 1.15.0-4

[Work task #548](https://github.com/Nijida-Studio/Daruma-Project/issues/548)

## Verification summary

Local DBS build on Sallah. Augeas passed 260 of 264 tests with three upstream Linux mount skips and one Linux chattr skip. Gnulib passed 149 of 163 tests with 14 Windows-only skips. No failures or errors. Shared and static API consumers and augtool passed on private fixtures.

## Known errors

No unresolved runtime defect established for this release. The earlier Darwin locale failure is recorded in [Patch0](patches.md#patch0--synchronize-darwin-locale-queries).

## Acceptance and limitations

### Local migration

Legacy main, development and debug names have separate versioned compatibility declarations. No earlier Augeas installation was found on the build host. No live upgrade was exercised.

### Clean-guest acceptance

Pending installation and Zypper integration in a clean guest. The static API check links the Augeas archives with shared Daruma dependencies.

### Other limitations

All six signed binary RPMs were installed and verified locally on 2027-01-02. Clean-guest integration and publication remain pending.
