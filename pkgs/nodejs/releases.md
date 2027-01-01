<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — nodejs

[Work task #532](https://github.com/Nijida-Studio/Daruma-Project/issues/532)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 26.15.1 | 2 | Building | [Stage 6 #529](https://github.com/Nijida-Studio/Daruma-Project/issues/529) · [Work task #530](https://github.com/Nijida-Studio/Daruma-Project/issues/530) |
| 26.15.1 | 1 | Bootstrap evidence only | [Stage 5 #261](https://github.com/Nijida-Studio/Daruma-Project/issues/261) |

## Source provenance

[Node.js v26.15.1](https://nodejs.org/dist/v26.15.1/node-v26.15.1.tar.xz) · [tag](https://github.com/nodejs/node/tree/v26.15.1). The bootstrap SPEC records OpenPGP authentication of upstream SHASUMS256.txt. The Stage 6 build rechecked the local archive against that pinned digest.

SHA-256: `d8c56403ffefb6540335541eb03261a3bb107ada6f4f5798b39890f35556e1f7`

At build start, the [SPEC](nodejs.spec) was an uncommitted local change. The exact input is identified by the digest below; this snapshot is recorded in repository history. Documentation is outside the build inputs.

SPEC SHA-256: `03a9dad64caca7d4bd71856aed79bebb4a5175188d93cfde1d75a70f3a1f92c5`

## Release records

### 26.15.1-1

2027-01-01 — The drm-nodejs bootstrap encountered test failures. After the host restart, two incremental full-suite checks with v6 passed (16 tool, 308 C++ and 7,684 JS/addon cases each). The subsequent legacy rebuild was deliberately stopped during compilation for the Stage 6 migration. It produced no accepted RPM set.

### 26.15.1-2

2027-01-01 — DBS started a clean native build with four unchanged patches, the unprefixed package name and separate npm and source packages. The legacy names drm-nodejs, drm-nodejs-devel and drm-nodejs-debug are provided and obsoleted below 26.15.1-2 by their respective replacements. Select nodejs-npm explicitly when migrating consumers that use npm or npx.

#### Artifact checksums

Pending build completion.
