<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — yarn

[Work task #553](https://github.com/Nijida-Studio/Daruma-Project/issues/553)

## Source patches

None. The official released JavaScript bundle is byte-identical to the signed archive.

## Daruma packaging and test harness

- Use the signed upstream preassembled distribution, preserving actual package data and license; supply two explicit shell launchers invoking Daruma's Node.js absolute path. Windows-only launchers and the npm package-install preinstall script are not relevant to the native RPM. No application caches or project dependencies are installed.
- Original release-level package tests in `packages/pkg-tests/yarn.test.js` require an older Jest dependency graph; its locked graceful-fs 4.1.11 failed before assertions under modern Node with `cb.apply is not a function`. The official [graceful-fs 4.2.11](https://github.com/isaacs/node-graceful-fs) release is admitted by the original ^4.1.x ranges and fixes the old filesystem wrapper issue (see [upstream #192](https://github.com/isaacs/node-graceful-fs/issues/192)). The private test-only installed module was replaced with the exact npm tarball (npm SHA-512 integrity verified, gitHead `514861c372899df14beb7aaecca4cdbb498d7d11`); no Yarn runtime modifications.
- The one remaining original distribution test referenced browserify/resolve.git HEAD. The assertion was introduced in [Yarn commit 1cf0490](https://github.com/yarnpkg/yarn/commit/1cf049030499c27471cd891643a2288576f361ac) on 2018-12-14. Current moving HEAD adds dependencies absent from the upstream mock registry. The historic official first [resolve v1.9.0](https://github.com/browserify/resolve/releases/tag/v1.9.0) release with the tested normalize-options hook (2018-12-17, commit `254bb4029df2f8d20a33043dfabd8e5cabfa37df`) depends only on path-parse ^1.0.6, already pinned by the original fixture. Only the Git dependency locator was pinned to that commit, preserving the original fixture and comparison assertion. All 149 applicable package-level tests passed, with one upstream skip. Not a claim that today's arbitrary HEAD works, or that the original source-unit/lint matrix was run.
- In the regular DBS build, the staged bundle installs the actual Rust 1.101.0 version 1 lock into local node_modules using an offline mirror of 140 hash-verified input tarballs and an empty cache. It verifies the unchanged manifest and lock, package module context and expected exact versions. This fixture is test-only Source4. Browser download and dependency scripts remain disabled for this dependency-resolution check. Full GUI launch is separate.
