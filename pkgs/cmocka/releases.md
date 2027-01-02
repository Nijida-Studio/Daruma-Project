<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — cmocka

[Work task #571](https://github.com/Nijida-Studio/Daruma-Project/issues/571)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 2.0.5 | 1 | Signed and installed locally | [#569](https://github.com/Nijida-Studio/Daruma-Project/issues/569) |

## Source provenance

[Official release](https://cmocka.org/files/2.0/cmocka-2.0.5.tar.xz), dated 2026-12-08, compared with official [tag cmocka-2.0.5](https://gitlab.com/cmocka/cmocka/-/tags/cmocka-2.0.5), commit `6ae09fbcf21a78a760f26ce2e215bf84ddd76f5b`. All 154 common files match byte-for-byte; the detached upstream signature was obtained but not independently authenticated.

Source SHA-256: `84303d93cff31654a52deb500b2593dac188abd4420bafa9cf7ed346670368c1`

## Release records

### 2.0.5-1

2027-01-02 — Normal native DBS exit 0. Shared and static builds each passed the unchanged 92-test CTest suite, 184 total, with both staged native CMocka consumers passing. No test source changed. Darwin compiler flag detection and staged SDK setup documented in patches.md. Six arm64 binary packages and the source RPM passed all five digest checks. 43 disjoint package paths. At build completion the candidates were unsigned; see the local installation receipt below.

SPEC SHA-256: `6e287a721e46260e21485476b3597f23f87805e12d7fac5c53f75a232f30f0de`

#### Artifact checksums


- **`cmocka-2.0.5-1.aarch64.rpm`**

  SHA-256: `491a16a5503a6c408d2a0afe7854b92e66918e8498d45af5a8a2a768053edced`

- **`cmocka-debug-2.0.5-1.aarch64.rpm`**

  SHA-256: `440505c684d73020f110f7cb48032c3b38bd4ef39e025a7652e37c8d2d2cecef`

- **`cmocka-debugsrc-2.0.5-1.aarch64.rpm`**

  SHA-256: `906db29538db89fc63778edba4c8f8d9e6d8183d5cc8c3a14e4791a6f625e3cd`

- **`cmocka-devel-2.0.5-1.aarch64.rpm`**

  SHA-256: `2a605031d761fc1598b529f082b7d405321eb2e8e733572d5ad765c420bc97ee`

- **`cmocka-doc-2.0.5-1.aarch64.rpm`**

  SHA-256: `1a517b15d58bc75eec50b24a078671ab1be2ea960fa174c39899ce74d185a728`

- **`cmocka-static-devel-2.0.5-1.aarch64.rpm`**

  SHA-256: `716c16f3d56b42ad11ae3b58f21eb2b25dd66e2152421e363ece33a464e32e5c`

- **`cmocka-2.0.5-1.src.rpm`**

  SHA-256: `daee1b0657019d43461fb018d2f1159e1d0efd0a7299da681fa9b7863db0c6cc`

#### Local installation — 2027-01-02

All six binary RPMs signed with the local Daruma build key, fingerprint `3F803D27AC0044D69DE9081DBE712D95F2DC3C52`. Normal trusted-key OpenPGP and all five digest checks passed, as did the RPM transaction test and installation. Installed RPM verification and database verification passed. Inventory added exactly the six expected packages; no earlier RPM was replaced.

Installed pkgconf version 2.0.5 and the native shared and static CMocka consumers both passed. The installed cmocka-devel header is the native libcbor test provider.

Signed binary checksums:

- **`cmocka-2.0.5-1.aarch64.rpm`**

  SHA-256: `f63fc729841b51d2adb07748f945d01357fdd5bbd8c98d1bc60d20e9d0271fbf`

- **`cmocka-debug-2.0.5-1.aarch64.rpm`**

  SHA-256: `60a335cd1d1b7bbb3e4bc84bec11265b7cc68e3fc8a9404a9a871ebaa887aecc`

- **`cmocka-debugsrc-2.0.5-1.aarch64.rpm`**

  SHA-256: `0b17bc30d322e3eaa3b4befce7b54efc49ff26e1ed84a9116200f873673d15fb`

- **`cmocka-devel-2.0.5-1.aarch64.rpm`**

  SHA-256: `a0ee515412cfea9803a8ec81c3f4d47a1f7db51dd174f2fb1991b9b99aa1822e`

- **`cmocka-doc-2.0.5-1.aarch64.rpm`**

  SHA-256: `6c54ddc869fe8a133e56858c3c4933a7575f0a72b7f8cbe506c76b52083368cb`

- **`cmocka-static-devel-2.0.5-1.aarch64.rpm`**

  SHA-256: `9b9f172c18669c03508246677fedfb57bd75c9b27a40ff6f7335533900ed83c0`
