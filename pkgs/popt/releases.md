<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — popt

[Work task #411](https://github.com/Nijida-Studio/Daruma-Project/issues/411)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 1.19 | 1 | Bootstrap history | Historical bootstrap work (see below) |
| 1.19 | 2 | Bootstrap history | Historical bootstrap work (see below) |
| 1.19 | 3 | Bootstrap history | Historical bootstrap work (see below) |
| 1.19 | 4 | Built, tested and installed locally | Historical bootstrap work (see below) |
| 1.19 | 5 | Built, tested, locally signed and installed 2027-01-01; unpublished | [#403](https://github.com/Nijida-Studio/Daruma-Project/issues/403) |
| 1.19 | 6 | Built, tested, locally signed and installed 2027-01-01; unpublished | [#432](https://github.com/Nijida-Studio/Daruma-Project/issues/432) |

## Source provenance

Stable package identity: **popt / SPEC** ([#401](https://github.com/Nijida-Studio/Daruma-Project/issues/401)); Stage 6 [#402](https://github.com/Nijida-Studio/Daruma-Project/issues/402), pilot [#403](https://github.com/Nijida-Studio/Daruma-Project/issues/403). Historic `../drm-popt/drm-popt.spec` and its patch remain unchanged until migration acceptance. Source: official RPM project distribution `https://ftp.osuosl.org/pub/rpm/popt/releases/popt-1.x/popt-1.19.tar.gz`; verified against existing pinned bootstrap source, not a new signed-release claim.

SHA-256: `c25a4838fc8e4c1c8aacb8bd620edb3084a3d63bf8987fdad3ca2758c63240f9`

### SPEC checksums

- **SPEC 1.19-4 (built version)**

  SHA-256: `3eb807b3198c3a7aeca2cf55b85a3d196e76f103e1e9bd14879249a54aab5bf6`

- **SPEC 1.19-5 (built version)**

  SHA-256: `e79b815fffa0574eb0255eb4996e1c7150ddb2b85ffe1881a53a292c8901b374`

Historical source comments retain [#98](https://github.com/Nijida-Studio/Daruma-Project/issues/98), [#104](https://github.com/Nijida-Studio/Daruma-Project/issues/104), [#15](https://github.com/Nijida-Studio/Daruma-Project/issues/15). The existing history is not rewritten or conflated with the new Package Collection Epic ([#401](https://github.com/Nijida-Studio/Daruma-Project/issues/401)). Future releases should append verified commit provenance and distinguish local build, installed/accepted, clean guest, and published artifacts. Details: [patches](patches.md), [knownerrors](knownerrors-1.19-5.md).

## Release records

### 1.19-1

Bootstrap `drm-popt` SPEC, tracked commit `934a7d1` (2026-12-18); native shared-only layout, disabled NLS; old host build-tool paths.

### 1.19-2

Stage 2 SPEC consolidation `eb5a920` (2026-12-18); Daruma RPM configuration and build-tool macros.

### 1.19-3

Native toolchain configuration `797f3c6` (2026-12-23), including shared Daruma compiler macros, GCC >=16.2.0; bootstrap shared-only/NLS-disabled layout.

### 1.19-4

Compiler-facing pkg-config metadata correction by `popt-1.19-pkgconfig-libiconv.patch`; original testit.sh 1/1 PASS, native consumer passed; previous regular candidate accepted and installed 2026-12-31. Tracked commit `bba2f20c58f26e0b9230a8f3bab9f2239e93774d`.

### 1.19-5

**Unpublished candidate**, 2027-01-01. Rename package to `popt` preserving old capability/upgrade edge; split runtime, devel, static-devel, debug, debugsrc, doc, lang. Enable actual native NLS and static archive, with separate libintl metadata correction and full original test unchanged. One ordinary DBS build exit 0, 1/1 original harness groups pass, no failed/skipped; additional native dynamic, static, German/Japanese/C locale and dSYM/source lookup checks pass. No installation, signing, publication or clean guest acceptance.

#### Initial candidate build provenance (2027-01-01)

The original functional SPEC is recorded in [commit cd5bf5b](https://github.com/Nijida-Studio/Daruma-Project/commit/cd5bf5b11a04858625b4e5bcb3d1fdc9c795a3ee), SHA-256 `e79b815fffa0574eb0255eb4996e1c7150ddb2b85ffe1881a53a292c8901b374`. Subsequent issue-link comments do not alter inputs, patches, runtime or test behavior; the following is the original unsigned artifact set, not a public release or proof of a later rebuild.

#### Artifact checksums (initial candidate)

- **`popt-1.19-5.aarch64.rpm`**

  SHA-256: `a4b87fcf4278e53abcb4f5f00c7d73531b2d59ed5f20f9f422b7b2473ff77d90`

- **`popt-devel-1.19-5.aarch64.rpm`**

  SHA-256: `a9060aec8f952a63905839ead910f7638a7ac5387674827c96901f629033da80`

- **`popt-static-devel-1.19-5.aarch64.rpm`**

  SHA-256: `7cf9e437edf94e8cfef89ed7bc1cf43f45eb297e050fca79cd98453f9f958776`

- **`popt-debug-1.19-5.aarch64.rpm`**

  SHA-256: `ad45c736950bf73995d6f55ad0f7e5cef7679965f02cd7b4f18536309f569c89`

- **`popt-debugsrc-1.19-5.aarch64.rpm`**

  SHA-256: `e5a2a3944dce545c4a136fff36877f8ee7857590e222ef802f99daf96622ff33`

- **`popt-doc-1.19-5.aarch64.rpm`**

  SHA-256: `e4398c26621cd23b79d51963abc56e78b27b76494e9ef01a6866969d9de41ebe`

- **`popt-lang-1.19-5.aarch64.rpm`**

  SHA-256: `b5056e3b8d8cc35dba1b52c00d3f7161335506d0835a8d18ce365d10ef1e2f43`

- **`popt-1.19-5.src.rpm`**

  SHA-256: `99dbd6a1798978079c3e520b563b1123e70bfa30456c1a3af465c366c5026790`

All eight RPMs passed the five RPM6 header/payload digest checks. The matching dSYM UUID is `563E5725-300C-31BC-A59C-82C898B896EC`; do not mix debug payloads with another build.

#### Verified canonical rebuild on committed SPEC (2027-01-01)

Rebuilt from the exact canonical SPEC in [commit a5960d3](https://github.com/Nijida-Studio/Daruma-Project/commit/a5960d327b71ff846e472c721803808188676432), with comment-only changes since the initial candidate. Upstream archive, two patches, debug helper and original assertions unchanged.

SHA-256 (SPEC): `23fdda7c8c68e913dc2bd9d3c7a32b46bbe438a6e16dc81b0224f23512886498`

Normal native DBS/RPM6 build exited 0; original testit.sh 1/1 PASS, no skip/fail/error. Shared and actual static-archive consumers passed; all 36 gettext catalogs decoded; DE/JA/C diagnostics verified. Seven nonempty binary RPMs and SRPM, no overlapping paths, all five RPM digest checks valid. Matching native ARM64 dylib/dSYM UUID `1E26BAE4-D889-3798-B25D-4B83FD1820FE`; LLDB source listing passed using extracted debugsrc after the original BUILD directory was removed. Use this exact build's packages together, not the initial candidates.

#### Artifact checksums (canonical rebuild, unsigned)

- **`popt-1.19-5.aarch64.rpm`**

  SHA-256: `9b3bb44c76d9bf7b8c7faaad0138d5cd50ed0619baa552d703c43ae30d1cd296`

- **`popt-debug-1.19-5.aarch64.rpm`**

  SHA-256: `08afe261a3363d5066c821d68cfb48c2e1bff2a8ffa61b4d2d5b3e80c4c7e46d`

- **`popt-debugsrc-1.19-5.aarch64.rpm`**

  SHA-256: `834eac62e8b1ec4ff598e3b69a94cd3cc1ddb39ddbdfd8112803785dcf93edb7`

- **`popt-devel-1.19-5.aarch64.rpm`**

  SHA-256: `92e9925a7f8235be54ec1231c36e219ca07168177777457cea32868146e3c9c2`

- **`popt-doc-1.19-5.aarch64.rpm`**

  SHA-256: `33dd40a3110936bbc1b6bc3817ad74be8e23ce4555d17830824697e54f799870`

- **`popt-lang-1.19-5.aarch64.rpm`**

  SHA-256: `90f7a93b7c354b335a5f47e57f7ee0548a7cc6e29e2dee2a47fed2525c15ecb9`

- **`popt-static-devel-1.19-5.aarch64.rpm`**

  SHA-256: `23d59a45a44dfad9e6222fd5628e88ccd7699ba7a27050dca2b23a354c6681be`

- **`popt-1.19-5.src.rpm`**

  SHA-256: `228ebb8d239d365c79036bfb2ac03770f07b7cdb780a2f9090d7b21860d324dc`

#### Local installation (2027-01-01)

After the Node RPM build exited, all seven matching rebuilt binary RPMs were signed with the existing local Daruma build key, checked against the trusted RPM keyring, and installed after a successful ordinary transaction test. All package verification and RPM database integrity checks succeeded. Inventory diff: old `drm-popt-1.19-4` removed; the seven new popt RPMs added; no other package changed. Installed RPM 6.1.1 and both compatibility capabilities verified. Installed shared and archive-by-path static consumers passed, with DE/JA/C locale output verified. Installed dylib/dSYM UUID matched; LLDB listed `popt.c:156` from the installed debugsrc without source-map and without launching a live process. No public release; clean-guest integration remains pending.

#### Artifact checksums (locally signed binary RPMs)

- **`popt-1.19-5.aarch64.rpm`**

  SHA-256: `5783eef2e9fc203004168a1501477b869ae8ae4d3b3ad7d2b7b12c956d664c0e`

- **`popt-debug-1.19-5.aarch64.rpm`**

  SHA-256: `1fd887cfe558113504483115707f014b8ddc4eb144c1e880c76ab198f3480c2d`

- **`popt-debugsrc-1.19-5.aarch64.rpm`**

  SHA-256: `82c5c5f100ad75b70309da67d289fb15cb20c391776c9f1160392ab496e6dfd7`

- **`popt-devel-1.19-5.aarch64.rpm`**

  SHA-256: `7fefcde181b11e61ae5cd297738da1d036aa427fc8564e534478c1766274987c`

- **`popt-doc-1.19-5.aarch64.rpm`**

  SHA-256: `b8f586dbd50a4b6ef4a8eee080566cc11989e545de1146380e3881ea33b4ad7c`

- **`popt-lang-1.19-5.aarch64.rpm`**

  SHA-256: `26cb83547ac94b41e63a2a668a4365a20ad845611ef4292c667f7ffdaf3acb50`

- **`popt-static-devel-1.19-5.aarch64.rpm`**

  SHA-256: `a24b55b16ca7ecff8d3648532fd0d6e3d2336eecde6332e745dbe44e9cb75bea`


### 1.19-6

**2027-01-01 — Default Daruma languages** ([Item #431](https://github.com/Nijida-Studio/Daruma-Project/issues/431), [Work #432](https://github.com/Nijida-Studio/Daruma-Project/issues/432)). Keep English (source-language fallback), German and Japanese in the main RPM; upstream Popt 1.19 has no separate English catalog. Partition the original `%find_lang` manifest into exactly two default and 34 optional catalogs, retaining the original locale metadata and without owning shared locale directories. All 36 installed release-5 catalog paths are represented and byte-identical to the rebuilt payload. The initial local packaging attempt exposed a Darwin awk regular-expression syntax error; the corrected recipe uses slash-separated path components and the same exact membership checks. Upstream source, both patches, debug helper, original `testit.sh`, and native consumers remain unchanged.

Final exact canonical recipe [commit 3c779ce](https://github.com/Nijida-Studio/Daruma-Project/commit/3c779ceab5e75c23938c0dbb13f97b95bf8f3f26).

SHA-256 (SPEC): `c7509251809a69c52fa4320520a429674b8aa2202972446b9f9fc1cd34793f37`

Ordinary single-job DBS build exit 0. Original tests: 1 PASS, 0 SKIP/FAIL/XFAIL/XPASS/ERROR. Main-only extracted payload supplied DE and JA and native Popt diagnostic fallback in C and en_US; all 36 catalogs decoded successfully. Shared and actual archive-by-path static consumers passed with raw pkg-config private dependency flags. Seven nonempty binary RPMs and SRPM passed five digest checks each. Native ARM64 shared-library/dSYM UUID `16AF56FC-903F-3513-96D6-2D0D7984DA40` matched; LLDB listed exact extracted debugsrc file and line using a staging source map. Release 5 remains installed at build/audit time; the unsigned artifacts are recorded below, followed by the subsequent local installation. Clean-guest acceptance and public release remain pending.

#### Artifact checksums (unsigned canonical build)

- **`popt-1.19-6.aarch64.rpm`**

  SHA-256: `6bd1b2ccf9d9234f2aa407c5ea602a927469b04430201bb892eb7c413a3d538a`

- **`popt-debug-1.19-6.aarch64.rpm`**

  SHA-256: `74ad98fafa27a6956c3dd4fca5698871f30af0644f546a1b11f58b7db9e5d9fd`

- **`popt-debugsrc-1.19-6.aarch64.rpm`**

  SHA-256: `21e7bfad83371e1b10862b1cf059aa6e47d51ca2cabaf69f1c8751fba350b61a`

- **`popt-devel-1.19-6.aarch64.rpm`**

  SHA-256: `fae873a7346467a867d4fc8afbe4c55e4e9693df77a9325fb2b1d31256813c1a`

- **`popt-doc-1.19-6.aarch64.rpm`**

  SHA-256: `6ca1ff37f32c583be27abd9bffeefdbc16280de0f44af02a699a55d1d01bed6e`

- **`popt-lang-1.19-6.aarch64.rpm`**

  SHA-256: `5a9644d4404c4be4d0aaf8eb8a74607f3a024c5cae7a7cbe35f73f7b4a62d4ad`

- **`popt-static-devel-1.19-6.aarch64.rpm`**

  SHA-256: `537853e51d597a6be3c0e95718f88e5b4b5d70bbe7d5709f0c43cd8697ba310e`

- **`popt-1.19-6.src.rpm`**

  SHA-256: `945a75ba858e0e75384544e18d1cacc15124a2a33364f096476a50d71779fe78`

#### Local installation (2027-01-01)

After the corrected Python RPM build ended successfully, all seven matching release-6 binary RPMs were signed with the existing local Daruma build key, verified against the trusted RPM keyring and installed after a successful ordinary transaction test. The inventory diff contains exactly the seven release-5 to release-6 upgrades. All `rpm -V` and RPM database verification checks passed. The main RPM owns DE and JA catalogs; `popt-lang` owns the 34 additional catalogs. Actual installed dynamic and archive-by-path static C consumers passed C, German and Japanese diagnostics. RPM 6.1.1 and legacy/runtime development capabilities remain available. Installed dylib/dSYM UUID `16AF56FC-903F-3513-96D6-2D0D7984DA40` matched, and LLDB listed the installed `popt.c:156` without a source map or process launch. Clean-guest acceptance and public release remain pending.

#### Artifact checksums (locally signed binary RPMs)

- **`popt-1.19-6.aarch64.rpm`**

  SHA-256: `f26df51fe530b610b7235ad9a8c4bc9603d26e431b664f9f53175844e2b4c318`

- **`popt-debug-1.19-6.aarch64.rpm`**

  SHA-256: `4da991385937018365ad12c1e617b20b7106a4fff0ebade201d18e48a38bb43b`

- **`popt-debugsrc-1.19-6.aarch64.rpm`**

  SHA-256: `ad10dda5341fa7af321a8164c72b1cf9ffc1bcb7c996daa9925f51b35b02cba0`

- **`popt-devel-1.19-6.aarch64.rpm`**

  SHA-256: `4f490da172f1d1bbde6f0077ec237d5235eaed3123b856ea045d20585aacdb13`

- **`popt-doc-1.19-6.aarch64.rpm`**

  SHA-256: `2a9eae2f7e77b9d7068355b36e55a5955993bb70fdbeba518926a4df20bcbd21`

- **`popt-lang-1.19-6.aarch64.rpm`**

  SHA-256: `65e51f497e116ccace3808a558099f4182b6a06832c72c7253d8fac3566b017a`

- **`popt-static-devel-1.19-6.aarch64.rpm`**

  SHA-256: `700f55ef9670a41ab4e92b4dd92cece2d0d7e76f8238df747f093df4f8ece223`
