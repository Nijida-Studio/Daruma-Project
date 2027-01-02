<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — yarn

[Work task #552](https://github.com/Nijida-Studio/Daruma-Project/issues/552)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 1.22.22 | 1 | Signed and installed locally | [#550](https://github.com/Nijida-Studio/Daruma-Project/issues/550) |

## Source provenance

- [Official Yarn release v1.22.22](https://github.com/yarnpkg/yarn/releases/tag/v1.22.22), corresponding [tagged source](https://github.com/yarnpkg/yarn/tree/v1.22.22), official npm distribution metadata records gitHead `740c38c3a962c30ddb344a919bbfb7065620714b`.
- `yarn-v1.22.22.tar.gz`, official detached signature validated using Yarn's published public key, full fingerprint `72ECF46A56B4AD39C907BBB71646B01B86E50310`. Independent npm registry SHA-512 verification, identical LICENSE, yarn.js, cli.js and v8-compile-cache.js in the npm distribution and the signed release.
- SHA-256: `88268464199d1611fcf73ce9c0a6c4d44c7d5363682720d8506f6508addf36a0`
- Tagged source archive SHA-256: `47d10b957569dee7a200628b680657d8d3cc28465c9e413948642131558d3eb8`
- Signature file SHA-256: `ce5a2cc19283cee2a4f931cc50769dcf695afb0dd40657d374f50f573bcb6cac`
- Official public key archive SHA-256: `f8f78154312934e7894e29da119c9fb06b489d36e0b36ec1538a5b8486a2f59e`
- npm tarball SHA-256: `c17d3797fb9a9115bf375e31bfd30058cac6bc9c3b8807a3d8cb2094794b51ca`; metadata integrity `sha512-prL3kGtyG7o9Z9Sv8IPfBNrWTDmXB4Qbes8A9rEzt6wkJV8mUvoirjU0Mp3GGAU06Y0XQyA3/2/RQFVuK7MTfg==`.
- Test-only Rust offline mirror fixture SHA-256: `cb017639011b0db3334cf936cd4e384ef8b8a4f336d45ed29ee8eccd01779b7c`; contains the actual authenticated Rust 1.101.0 root package.json and version 1 yarn.lock (respectively `343fb652d1388218c30ff16eec46c967d70abc78adb2d2d139adb7e709741f60` and `ce84e45522c78ae21d396530784442936e767ccbad7203fd5fb4b8da4c639ffd`), offline mirror setting and 140 tarballs each independently verified against original lock SHA-512 entries.
- Exact built SPEC SHA-256: `b6f4159b25fbeff5b1ec0ca64a707d7f8c2992b7bf1aaf07c45110574bcac706`. Canonical and workspace copies identical.

## Release records

### 1.22.22-1

2027-01-02 — Signed official upstream bundle packaged without changing JavaScript contents; no global npm or browser installation. This specific Classic release is necessary for the current unmodified version 1 Rust lockfile and local node_modules workflow. Upstream Yarn 1.x is frozen, and Yarn 4 would require lockfile migration. The classic compatibility provider is not claimed to be a maintained modern branch. The separate tagged upstream source is preserved in the source RPM.

Official package-distribution suite against native Node.js 26.15.1: original historical runner failed before assertions (149 failures, one skip), then the genuine updated same-major test-only graceful-fs 4.2.11 provider allowed 148 passes, one skip and one failure because a moving Git HEAD had acquired dependencies absent from upstream's mock registry. With that fixture pinned to official historical resolve v1.9.0, unchanged assertions gave 149 passes, one original skip, no failures. See patches.md for exact scope and provenance. This is a separate original distribution-level test run, not acceptance of Yarn's full source-unit/lint matrix.

Regular DBS completed successfully with the exact staged bundle, offline installation of the complete original Rust lock from an empty cache and a 140-tarball mirror, independent integrity verification, unchanged lockfile and manifest hashes, and actual local browser-ui-test 0.25.2 module loading, Puppeteer 25.7.0 resolved from its context and TypeScript 5.9.3. Install scripts and browser downloads were intentionally disabled in this dependency-resolution check; actual browser launch acceptance is separate. Independent RPM extraction proved exact bundle bytes and wrapper contents; 13 explicit paths owned root:wheel. All five header and payload digests passed; At build completion RPMs were unsigned; see the local installation receipt below.

#### Artifact checksums

- **`yarn-1.22.22-1.noarch.rpm`**

  SHA-256: `6f5d9e88e3942ba5bbe1e5b6300b58de5b9533f0bd0aca79303ec6094711248b`

- **`yarn-1.22.22-1.src.rpm`**

  SHA-256: `fd1c01bc08946a326bb5d080a11b52ec67cc2cae7f58373bde0914fdca54de48`

#### Local installation — 2027-01-02

Signed binary RPMs with the local Daruma build key, fingerprint `3F803D27AC0044D69DE9081DBE712D95F2DC3C52`. Normal trusted-key OpenPGP and all five digest checks passed, as did transaction test, installation, installed package verification and database verification. No earlier RPM was replaced.

Inventory added exactly one package. The installed yarn and yarnpkg 1.22.22 were verified as RPM-owned commands. Actual installed Yarn resolved the complete Rust lock offline in 0.72 seconds from an empty cache and a verified local mirror; both manifest and lockfile hashes were unchanged. browser-ui-test 0.25.2, Puppeteer 25.7.0 and TypeScript 5.9.3 resolved in the actual local dependency graph. Browser execution remains pending.

Signed binary checksums:

- **`yarn-1.22.22-1.noarch.rpm`**

  SHA-256: `0a0abc3f10910be7af500a153f4e3a0f08ad3b5e87bf90f1c8a45f8a4d44cc58`
