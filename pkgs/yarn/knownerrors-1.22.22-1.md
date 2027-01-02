<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — yarn 1.22.22-1

[Work task #554](https://github.com/Nijida-Studio/Daruma-Project/issues/554)

## Verification summary

Official distribution detached signature and npm registry integrity corroborated. Native Node.js 26.15.1 package-distribution suite: 149 passed, one upstream skip, zero failures with two documented test-only dependency updates. Unmodified historical runner failed before assertions; a current moving Git dependency also failed against the mock registry. Regular DBS passed exact Rust 1.101.0 frozen lock offline installation from empty cache, all 140 integrity checks and actual local module loading. Independent extraction verified exact signed bundle contents.

## Known errors

No defect in the actual native CLI was established by the above checks. The upstream 1.x line is frozen and unsupported for ordinary modern use; retain for unchanged Rust lockfile compatibility only, and reevaluate when Rust migrates its lockfile. Native Node emits a deprecation warning for the legacy URL parser; no assertion failed due to this warning. Test-harness limitations and historical dependency pinning are documented in patches.md.

## Acceptance and limitations

### Local migration

The locally signed binary RPM was installed and verified on 2027-01-02. Actual installed Yarn repeated the complete frozen offline Rust lock resolution, leaving the manifest and lockfile unchanged.

### Clean-guest acceptance

Pending. Recheck native CLI, exact Rust lockfile install and package ownership in the fresh build guest.

### Other limitations

This is official binary-distribution repackaging, not a local Yarn source build or full lint/source-unit acceptance. The separate upstream distribution-level test run required documented same-major test-only provider update and historical immutable Git fixture. Rust browser download and scripts were disabled in the network-free dependency-resolution exercise; browser launch and original GUI test acceptance await native Chromium. No npm global installs or browser binaries included.
