<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — nodejs

[Work task #532](https://github.com/Nijida-Studio/Daruma-Project/issues/532)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 26.15.1 | 2 | Built locally, unsigned | [Stage 6 #529](https://github.com/Nijida-Studio/Daruma-Project/issues/529) · [Work task #530](https://github.com/Nijida-Studio/Daruma-Project/issues/530) |
| 26.15.1 | 1 | Bootstrap evidence only | [Stage 5 #261](https://github.com/Nijida-Studio/Daruma-Project/issues/261) |

## Source provenance

[Node.js v26.15.1](https://nodejs.org/dist/v26.15.1/node-v26.15.1.tar.xz) · [tag](https://github.com/nodejs/node/tree/v26.15.1). The bootstrap SPEC records OpenPGP authentication of upstream SHASUMS256.txt. The Stage 6 build rechecked the local archive against that pinned digest.

SHA-256: `d8c56403ffefb6540335541eb03261a3bb107ada6f4f5798b39890f35556e1f7`

The [SPEC](nodejs.spec), helper and four patches were staged before the local commit. Their hashes match [ac170ec2c2ebdc407065d8ac1c75e8a3d58438a7](https://github.com/Nijida-Studio/Daruma-Project/commit/ac170ec2c2ebdc407065d8ac1c75e8a3d58438a7) and the source RPM. Subsequent documentation changes do not affect these inputs.

SPEC SHA-256: `03a9dad64caca7d4bd71856aed79bebb4a5175188d93cfde1d75a70f3a1f92c5`

## Release records

### 26.15.1-1

2027-01-01 — The drm-nodejs bootstrap encountered test failures. After the host restart, two incremental full-suite checks with v6 passed (16 tool, 308 C++ and 7,684 JS/addon cases each). The subsequent legacy rebuild was deliberately stopped during compilation for the Stage 6 migration. It produced no accepted RPM set.

### 26.15.1-2

2027-01-01 — DBS started a clean native build with four unchanged patches, the unprefixed package name and separate npm and source packages. The legacy names drm-nodejs, drm-nodejs-devel and drm-nodejs-debug are provided and obsoleted below 26.15.1-2 by their respective replacements. Select nodejs-npm explicitly when migrating consumers that use npm or npx.

2027-01-01 — Native arm64 DBS build completed in 5,235 seconds with exit 0. The unfiltered make test target passed 16 tool tests, 308 C++ tests and 7,684 JavaScript/addon tests with zero failures. The staged executable passed the architecture, linkage, version, Temporal and English/German/Japanese Intl checks. Both npm and npx reported 11.21.3. The tested Node binary matches the file digest in the runtime package. Its dSYM UUID matched the staged executable.

The five binary RPMs own 6,394 distinct paths as root:wheel with no duplicate claims. The inventory includes 1,923 npm files, 122 development files and 3,592 mapped source files. RPM warned about the three intentional absolute command links under /usr/local/bin. The legacy Provides and Obsoletes and the versioned subpackage dependencies were checked in the resulting headers.

All five header and payload digests per artifact passed. The six local RPMs have no OpenPGP signature and rpmkeys --checksig returned 1 for each. No installation, migration transaction, clean-guest acceptance or publication was performed.

#### Artifact checksums

- **`nodejs-26.15.1-2.aarch64.rpm`**

  SHA-256: `cb7a4fa23fe3567eba556f28739fc4f743964bf4b40121f7dd9984c0ba802c10`

- **`nodejs-debug-26.15.1-2.aarch64.rpm`**

  SHA-256: `7ad73b6b190fb4b476a57b3f2101f3dd98994716b7a5697981eb534265f98882`

- **`nodejs-debugsrc-26.15.1-2.aarch64.rpm`**

  SHA-256: `2af42d3127d0eae98bccdae82bbc1071b5bfcb253d8745222facdccfe4f8d6e7`

- **`nodejs-devel-26.15.1-2.aarch64.rpm`**

  SHA-256: `9c538dfd51c3abbe0217b71ab4a8e1f545e8db36963266eebb2d184f0d25d6f4`

- **`nodejs-npm-26.15.1-2.aarch64.rpm`**

  SHA-256: `bbdb7041767858424d4bb10c20cfcd3b3311a7a34224978650c3f6e627fc9b40`

- **`nodejs-26.15.1-2.src.rpm`**

  SHA-256: `208f6375b7b07c23574b5301727e82c5547ac7ecc4cb6d08de83748c43ca8a79`
