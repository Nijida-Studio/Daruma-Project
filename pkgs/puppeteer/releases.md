<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — puppeteer

[Work task #577](https://github.com/Nijida-Studio/Daruma-Project/issues/577)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 25.7.0 | 2 | Signed and locally installed; browser acceptance pending | [#586](https://github.com/Nijida-Studio/Daruma-Project/issues/586) |
| 25.7.0 | 1 | Superseded candidate, not installed | [#575](https://github.com/Nijida-Studio/Daruma-Project/issues/575) |

## Source provenance

- [Official Puppeteer release](https://github.com/puppeteer/puppeteer/tree/puppeteer-v25.7.0), exact tag commit `58e5798615cd9aaeaab6766dd716aa7b24c75595`, source archive SHA-256 `20099e1009aa9b3ae69db157bfe7b89c8246532c4c255f07095f063e4ef580e5`.
- Published packages match Rust 1.101.0's authenticated root yarn.lock SHA-256 `ce84e45522c78ae21d396530784442936e767ccbad7203fd5fb4b8da4c639ffd`. The original Puppeteer range `^25.1.0` is resolved by the unchanged frozen lock to 25.7.0. All 26 runtime package instances were independently verified against original registry tarball SHA-512 entries; 206 source files in the three Puppeteer distribution archives match the tag byte-for-byte, with one additional generated injected.ts in Puppeteer Core.
- Exact offline runtime source archive SHA-256: `d2a13d0072ace406c8ee59527428f1163dcd70b541a81494bf6bf57e234a4242`.
- Audit helper SHA-256: `c457e2420f498c91af7308401d2f3f28a2bd7d577032f5c662caeea3f6d66fe7`.
- Exact built SPEC SHA-256: `003fbd58d8339d5512d5a76d39fa7fcd3c66309141b71cc9c9c4a4a984eba8f2`. Canonical and actual copied workspace SPEC match.

## Release records

### 25.7.0-1

2027-01-02 — Native Daruma Node.js 26.15.1 and installed Yarn Classic used to assemble the official runtime, offline and frozen, without any browser downloads or install scripts. Original upstream package-level test sources compiled with upstream locked TypeScript 6.0.3; test-only official expect 30.4.1 and sinon 22.1.0 and their complete pinned closure were separately authenticated against the exact upstream package-lock. All 29 original Puppeteer/Core unit test files run: Puppeteer 3 pass; Core 163 pass and 1 failure, an original default Google Chrome stable executable-path assertion that requires a real Google Chrome installation. No Google Chrome was installed, no assertion silenced. Full browser-dependent suites remain pending.

Regular DBS succeeded; built and staged runtime audit reports 26 package instances and 2245 published byte-identical files; 2415 explicit final paths. Original 3 getConfiguration tests ran successfully from the build tree. Native staged API rejects the configured deliberately absent browser path (no substitute browser), reports upstream Chrome compatibility version 152.0.7977.42 and its CLI help works. Actual GUI launch not tested. Independent extracted RPM repeats exact package, bytes and license evidence verification.

Runtime graph (each dependency's original package license retained in the private tree, except Puppeteer packages' common upstream LICENSE separately shipped):

| Package | Version | License |
| --- | --- | --- |
| @puppeteer/browsers | 3.2.0 | Apache-2.0 |
| ansi-regex | 6.3.0 | MIT |
| ansi-styles | 6.2.3 | MIT |
| chromium-bidi | 17.0.2 | Apache-2.0 |
| cliui | 9.0.1 | ISC |
| devtools-protocol | 0.0.1666840 | BSD-3-Clause |
| emoji-regex | 10.6.0 | MIT |
| escalade | 3.2.0 | MIT |
| get-caller-file | 2.0.5 | ISC |
| get-east-asian-width | 1.6.0 | MIT |
| lilconfig | 3.1.3 | MIT |
| mitt | 3.0.1 | MIT |
| modern-tar | 0.8.4 | MIT |
| puppeteer | 25.7.0 | Apache-2.0 |
| puppeteer-core | 25.7.0 | Apache-2.0 |
| string-width | 7.2.0 | MIT |
| strip-ansi | 7.2.0 | MIT |
| typed-query-selector | 2.12.2 | MIT |
| webdriver-bidi-protocol | 0.4.2 | Apache-2.0 |
| wrap-ansi | 9.0.2 | MIT |
| ws | 8.21.3 | MIT |
| y18n | 5.0.8 | ISC |
| yargs | 18.1.0 | MIT |
| yargs-parser | 22.0.0 | ISC |
| yargs/node_modules/string-width | 8.2.2 | MIT |
| zod | 3.25.76 | MIT |

Vendored Puppeteer Core libraries and license versions are from the upstream package-lock: mitt 3.0.1 (MIT), parsel-js 1.2.3 (MIT), rxjs 7.8.2 (Apache-2.0), its tslib 2.8.1 (0BSD), and urlpattern-polyfill 10.1.0 (MIT). Exact authenticated upstream archives and license notices preserved; the installed RPM also contains runtime-graph.json and vendored-inventory.json.

#### Artifact checksums

- **`puppeteer-25.7.0-1.noarch.rpm`**

  SHA-256: `c9fcc985b3aadc2f943de7e9ff25a711398871c259e5c86eb3fd43bf43dcf997`

- **`puppeteer-25.7.0-1.src.rpm`**

  SHA-256: `bd77317669f1e89f3a258d7a25676074902ce3975749500f7deb3a38e7d92918`

### 25.7.0-2

2027-01-02 — Daruma Google Chrome product-policy patch [#586](https://github.com/Nijida-Studio/Daruma-Project/issues/586), no upstream submission. Normal DBS and independent extracted policy test pass. All 164 Core tests pass with three explicitly changed policy expectations; 3 original Puppeteer tests pass unchanged. Exactly ten intended published files differ from original verified R1; all other module bytes match, no new or missing paths. Actual Chromium integration not yet accepted.

- SPEC (canonical and copied) SHA-256: `3e2a93ae66634513984a190b8f4472bcfe1092613d74dc3a30d3323537a604cf`
- Binary RPM pre-sign SHA-256: `d1dde3ef7992ceb8b8049be0f82c738fff6977059732257e41c9772d5c594a81`
- Source RPM pre-sign SHA-256: `7e957282fb54e9dd5965b64e98600afd0db52475515373ec2b6414d2bd55f0db`

#### Local installation — 2027-01-02

The binary RPM was signed with the trusted local build key, fingerprint `3F803D27AC0044D69DE9081DBE712D95F2DC3C52`. Normal OpenPGP and all five digest checks, transaction test, installation, RPM verification and database verification passed. Inventory added exactly one package. The actual installed CLI and policy check passed on Daruma Node 26.15.1, with no browser cache created. This installation is for dependency preparation and does not constitute native Chromium or browser-required test acceptance.

- **`puppeteer-25.7.0-2.noarch.rpm`** (signed)

  SHA-256: `ca74f038b167f6afb70b8a23c1e58df617819d290ad6bb0e5c80cfdc509bfd2b`
