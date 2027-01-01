<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — popt 1.19-5

[Work task #413](https://github.com/Nijida-Studio/Daruma-Project/issues/413)

## Verification summary

2027-01-01. Both the initial build and canonical rebuild had no unexpected original test failures: unchanged `make -j1 check` ran testit.sh, **1 PASS, 0 SKIP, 0 FAIL, 0 XFAIL/XPASS/ERROR** in ordinary DBS. The exact native pkg-config shared and static-archive consumers passed. Supplemental extracted native `poptStrerror(POPT_ERROR_BADOPT)` returned `Unbekannte Option` (de_DE UTF-8), `不明なオプション` (ja_JP UTF-8) and `unknown option` (C). All 36 gettext catalogs extracted from the candidate are readable. No test waiver. Patched former metadata defects are recorded in [patches.md](patches.md).

## Known errors

No unresolved functional runtime bug established. Two corrected upstream metadata defects are recorded in [patches.md](patches.md); upstream acceptance is not established.

## Acceptance and limitations

### Local migration

Verified on 2027-01-01. The seven rebuilt RPMs passed signature and digest verification against the normal trusted RPM database and an ordinary transaction test. The former `drm-popt` 1.19-4 was replaced by `popt` 1.19-5 and its six subpackages, with no unrelated package changes. RPM6, `drm-popt` compatibility and `pkgconfig(popt)` providers verified. All seven passed rpm verification; database integrity passed. Actual installed dynamic and archive-by-path static consumers passed, including German/Japanese/C diagnostics.

### Clean-guest acceptance

The clean VM build and upgrade have not yet been performed. Public release remains pending.

### Other limitations

- **Native platform/provider limitation (not an established upstream failure):** `popt-static-devel` exposes the actual native arm64 archive plus devel providers. Existing installed `drm-libiconv-devel` and `drm-gettext-devel` do not supply static archives. Ordinary Popt-static consumer links native libiconv/libintl dynamically and Apple system libraries (including CoreFoundation). A fully static dependency closure is not promised; future providers/metadata will be reviewed separately.
- **Debug/source: verified extracted and locally installed artifacts:** Exact extracted dSYM UUID `563E5725-300C-31BC-A59C-82C898B896EC` matches the ARM64 dylib; all five compilation units and mapped source paths proven. The original BUILD tree was removed by normal rpmbuild, and LLDB `image lookup -n poptGetContext` and `source list -n poptGetContext` displayed packaged source `popt.c:156` using only the isolated extracted `-debugsrc` and explicit staging source-map. No live debug target executed. The canonical rebuild UUID `1E26BAE4-D889-3798-B25D-4B83FD1820FE` matches the installed dylib and dSYM. LLDB listed `poptGetContext` at installed `popt.c:156` from the exact installed debugsrc path without temporary source-map or running a process. Clean VM acceptance remains pending.
- **Packaging split:** All seven output packages nonempty and all manifest paths unique. No empty tools package (Popt is a library, upstream test executables are not tools). Docs and language packages are data-only, currently inherit target aarch64 architecture; review noarch metadata convention for future builds.

Source and patch provenance, ordinary build test evidence, exact digests and audit details retained in AMTS. No public package release.
