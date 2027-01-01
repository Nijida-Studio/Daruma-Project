# Popt release history

Stable package identity: **popt / SPEC** ([#401](https://github.com/Nijida-Studio/Daruma-Project/issues/401)); Stage 6 [#402](https://github.com/Nijida-Studio/Daruma-Project/issues/402), pilot [#403](https://github.com/Nijida-Studio/Daruma-Project/issues/403). Historic `../drm-popt/drm-popt.spec` and its patch remain unchanged until migration acceptance. Source: official RPM project distribution `https://ftp.osuosl.org/pub/rpm/popt/releases/popt-1.x/popt-1.19.tar.gz`, SHA256 `c25a4838fc8e4c1c8aacb8bd620edb3084a3d63bf8987fdad3ca2758c63240f9`; verified against existing pinned bootstrap source, not a new signed-release claim.

| Upstream | Daruma release | History/status |
| --- | --- | --- |
| 1.19 | 1 | Bootstrap `drm-popt` SPEC, tracked commit `934a7d1` (2026-12-18); native shared-only layout, disabled NLS; old host build-tool paths. |
| 1.19 | 2 | Stage 2 SPEC consolidation `eb5a920` (2026-12-18); Daruma RPM configuration and build-tool macros. |
| 1.19 | 3 | Native toolchain configuration `797f3c6` (2026-12-23), including shared Daruma compiler macros, GCC >=16.2.0; bootstrap shared-only/NLS-disabled layout. |
| 1.19 | 4 | Compiler-facing pkg-config metadata correction by `popt-1.19-pkgconfig-libiconv.patch`; original testit.sh 1/1 PASS, native consumer passed; previous regular candidate accepted and installed 2026-12-31. Tracked commit `bba2f20c58f26e0b9230a8f3bab9f2239e93774d`. Old SPEC SHA256 `3eb807b3198c3a7aeca2cf55b85a3d196e76f103e1e9bd14879249a54aab5bf6`. |
| 1.19 | 5 | **Unpublished candidate**, 2027-01-01. Rename package to `popt` preserving old capability/upgrade edge; split runtime, devel, static-devel, debug, debugsrc, doc, lang. Enable actual native NLS and static archive, with separate libintl metadata correction and full original test unchanged. One ordinary DBS build exit 0, 1/1 original harness groups pass, no failed/skipped; additional native dynamic, static, German/Japanese/C locale and dSYM/source lookup checks pass. No installation, signing, Git commit/push or clean guest acceptance. New SPEC SHA256 `e79b815fffa0574eb0255eb4996e1c7150ddb2b85ffe1881a53a292c8901b374`. |

Historical source comments retain #98, #104, #15. The existing history is not rewritten or conflated with the new Package Collection Epic (#401). Future releases should append verified commit provenance and distinguish local build, installed/accepted, clean guest, and published artifacts. Details: [patches](patches.md), [knownerrors](knownerrors-1.19-5.md).
