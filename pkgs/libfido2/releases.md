<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — libfido2

[Work task #564](https://github.com/Nijida-Studio/Daruma-Project/issues/564)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 1.17.0 | 1 | Signed and installed locally | [#562](https://github.com/Nijida-Studio/Daruma-Project/issues/562) |

## Source provenance

[Official release](https://developers.yubico.com/libfido2/Releases/), 2026-04-15. The detached signature passed GnuPG verification in a private keyring. Actual signing subkey `B37003FF15A068A413E50B1C3D6A49E4C4E0B673`, primary fingerprint `78D997D53E9C0A2A205392ED14A19784723C9988` matches the [official Yubico software signing key list](https://developers.yubico.com/Software_Projects/Software_Signing.html).

Source SHA-256: `c1012c8871d71b65872fd5ff1a9d6b0838a55683a03e85ba97479ce57129c736`

## Release records

### 1.17.0-1

2027-01-02 — Normal native DBS exit 0. All original 8 regression groups passed, with both staged native consumers passing. No test source changed or actual hardware configuration performed. Native libcbor 0.15.2, OpenSSL 3.5.10, zlib 1.4, IOKit and CoreFoundation linkage verified. Four matching dSYM bundles. Seven arm64 binary packages and the source RPM passed all five digest checks. 759 disjoint paths. At build completion signing was pending; see the verified local installation record below.

SPEC SHA-256: `83f3e61944faa435a3b854718ab18763d5f1462772c2bddd1c24b182aa0057f6`

#### Artifact checksums


- **`libfido2-1.17.0-1.aarch64.rpm`**

  SHA-256: `dc44bfbc95a976bad6968c8ca89685a146bae1436a12429367ff51a5df75e6cf`

- **`libfido2-debug-1.17.0-1.aarch64.rpm`**

  SHA-256: `8eec19091773199d82ce8927684346cf129c9e4411cc5ceac692b5a40c7e7976`

- **`libfido2-debugsrc-1.17.0-1.aarch64.rpm`**

  SHA-256: `54b4b2d6c30c5f1151ac782d0f69da4d90c51bf3b4647cc9c181dafdcb0dac9c`

- **`libfido2-devel-1.17.0-1.aarch64.rpm`**

  SHA-256: `fd8751d0937909315502dac7101d4f2109858dc2464f80d2f3ed9f5c5746dcf7`

- **`libfido2-doc-1.17.0-1.aarch64.rpm`**

  SHA-256: `da1dd8132e5fe11f05f007dc78fe2f120775006fb1a82a0597095529c1ec3135`

- **`libfido2-static-devel-1.17.0-1.aarch64.rpm`**

  SHA-256: `c5c7c29345bf7c4fd9efd64a25e39f915c5171750e9834dd86e408de3aa37b2d`

- **`libfido2-tools-1.17.0-1.aarch64.rpm`**

  SHA-256: `c50d18b746720c68ca394b5130d4eaca82c8401b110a8f6830a190f756f3770d`

- **`libfido2-1.17.0-1.src.rpm`**

  SHA-256: `160e31aed8fde40f7ee58ed2a9c54fa9fbbf606905c80d2c657d13f71db24641`

#### Local installation — 2027-01-02

All seven binary RPMs signed with the local Daruma build key, fingerprint `3F803D27AC0044D69DE9081DBE712D95F2DC3C52`. Normal trusted-key OpenPGP and all five digest checks passed, as did transaction test, installation, installed package verification and database verification. Inventory added exactly seven packages. Installed pkgconf version 1.17.0, runtime/development/tools ownership, linkage to the actual libcbor 0.15.2 and native Darwin IOKit/CoreFoundation, and dynamic/static allocation/free API consumers passed. No hardware key was accessed or configured.

Signed binary checksums:

- **`libfido2-1.17.0-1.aarch64.rpm`**

  SHA-256: `ae480f0a9f59d2fa76fbc3b921da30422bcf25cd9b8baeed36cd61b93cc5109e`

- **`libfido2-debug-1.17.0-1.aarch64.rpm`**

  SHA-256: `ab5b9b647f0dcd68f7ffbc7bf604637149dc8631401b1e318084327624a2e51a`

- **`libfido2-debugsrc-1.17.0-1.aarch64.rpm`**

  SHA-256: `c68aa76a9a443e81f7c82d3d923add99419e4bf4225f790a59d29d295043bc91`

- **`libfido2-devel-1.17.0-1.aarch64.rpm`**

  SHA-256: `cb3547dd68b502461c010485933aefe40a8162b00c0474475802234aa9927533`

- **`libfido2-doc-1.17.0-1.aarch64.rpm`**

  SHA-256: `66d30a6e82baffca5461b4fc8a19d1538da7cdce92c7b23a3c259e2490d95b6b`

- **`libfido2-static-devel-1.17.0-1.aarch64.rpm`**

  SHA-256: `fa8bf0d28836adb0e08d356bb63c555d1a89a696fd4151b3e36d79e30f7645e4`

- **`libfido2-tools-1.17.0-1.aarch64.rpm`**

  SHA-256: `552d216026f0b9beffc6e360ce09189cdfbcb0cf9bfd04326c308c92e33c4cd5`
