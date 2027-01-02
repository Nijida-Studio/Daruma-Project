<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — browser-ui-test

[Work task #583](https://github.com/Nijida-Studio/Daruma-Project/issues/583)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 0.25.2 | 1 | Signed and installed locally; native browser acceptance pending | [#581](https://github.com/Nijida-Studio/Daruma-Project/issues/581) |

## Source provenance

- Official NPM publication 0.25.2 identifies Git commit [26eae4fc0a5611acb92406345eb2d3391d7c6546](https://github.com/GuillaumeGomez/browser-UI-test/commit/26eae4fc0a5611acb92406345eb2d3391d7c6546), 18 September 2026. GitHub has no release tags; official commit archive SHA-256 `849a9176e185dcc15a74d73f9ea0ad905cdd98db759f37b8d67c9f5779411b2b`.
- Published npm tarball SHA-256 `6bc5fc3f824816749b7ce29ac7621c9330e5239390e0c2a2a0e120dd16a9c8e0`; all 30 published src files byte-identical to commit. Rust 1.101.0 root Yarn lock SHA-256 `ce84e45522c78ae21d396530784442936e767ccbad7203fd5fb4b8da4c639ffd` verifies exact four tarball SHA-512 entries; unchanged lock.
- Runtime input archive SHA-256 `b04cb66c1c07547ee4bde8024bf03156c93e938f25eb4978ded47925bc82c587`.
- Native helper SHA-256 `44d3f0f40cc8740f71aa18f26291b956fd93f691e23c8284e9bf719f4e4a1312`.
- Original source's development package-lock SHA-256 `fabbd5e00aa45762b26bd4914909b7d6b370976ca986851d1b0cc1bd6e450eac`. Native npm ci fetched its 171 exact pinned packages privately with lifecycle scripts disabled; original source's 25.1.0 Puppeteer and three leaf modules were deliberately replaced by symlinks to the authenticated target Rust runtime: Puppeteer 25.7.0-2 and the three frozen Rust leaf dependencies. No browser downloads or source/test modifications.

## Release records

### 0.25.2-1

2027-01-02 — Native Daruma Node 26.15.1. Original parser (1687 cumulative), documentation (130 commands), API (2385), generated (2139) and documentation examples (211 checks in goml-script.md) all exit 0 with zero errors. Browser-required suites and actual Chromium launch not verified. The deliberately missing explicit browser path for the original basic.goml fixture exits 1 with expected missing-executable diagnostic, not GUI success.

| Runtime package | Version | License |
| --- | --- | --- |
| browser-ui-test | 0.25.2 | MIT |
| css-unit-converter | 1.1.2 | MIT |
| pngjs | 3.4.0 | MIT |
| readline-sync | 1.4.10 | MIT |
| Daruma Puppeteer RPM | 25.7.0-2 | See Puppeteer record |

The four runtime modules are separately archived and explicitly owned; the real Puppeteer module comes from its own RPM via a private symlink. No additional global npm ownership. The normal DBS build successfully ran three applicable original independent suites and the original basic.goml missing-executable negative control. The separate five original independent suites were repeated after extracting the binary RPM and selecting its actual four module filesets and real installed Daruma Puppeteer 25.7.0-2. All five again passed with identical test counts and no errors. Independent extraction checks 74 retained module files byte-identical to their source tarballs, 95 total RPM paths, and actual Puppeteer ownership by its separately installed RPM. The absolute symlink warning is expected and intentionally expresses package separation. No GUI acceptance.

- Canonical and copied SPEC SHA-256: `9db0248e234dd0a678805c13b89a6e0c33b25982250d1d8fe4790e7210fb99aa`
- Binary RPM pre-sign SHA-256: `9df9376a7ff3a3d5c455ce1942a11ea1add96a6f83348ff39aa1189b8a25096b`
- Source RPM pre-sign SHA-256: `c8d9d0d674d7719e6bf7634723d2bd52d9594fd1a6c60c987c33b9940493369b`

Five digests of each RPM verified at build completion. See the local installation receipt below.

#### Local installation — 2027-01-02

Binary RPM signed with trusted local Daruma build key, fingerprint `3F803D27AC0044D69DE9081DBE712D95F2DC3C52`. Normal OpenPGP and all five digest checks, transaction test, installation, package and database verification passed. Inventory added exactly one package. Actual installed browser-ui-test 0.25.2 CLI and module resolution to RPM-owned Puppeteer 25.7.0-2 passed; no browser cache created. Genuine Chromium GUI and clean-guest acceptance remain open.

- **`browser-ui-test-0.25.2-1.noarch.rpm`** (signed)

  SHA-256: `3fb907c049cd385acfc388a2cf30c421c599fd3d819d24586ca438cc54d8d65b`
