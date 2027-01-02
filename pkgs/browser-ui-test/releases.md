<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — browser-ui-test

[Work task #583](https://github.com/Nijida-Studio/Daruma-Project/issues/583)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 0.25.2 | 1 | Candidate preparation; normal build pending | [#581](https://github.com/Nijida-Studio/Daruma-Project/issues/581) |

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

The four runtime modules are separately archived and explicitly owned; the real Puppeteer module comes from its own RPM via a private symlink. No additional global npm ownership. No RPM yet produced.
