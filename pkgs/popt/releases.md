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
| 1.19 | 5 | Built and tested; unpublished candidate | [#403](https://github.com/Nijida-Studio/Daruma-Project/issues/403) |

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
