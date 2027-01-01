# Environment roles — popt

[Work task #410](https://github.com/Nijida-Studio/Daruma-Project/issues/410)

## Base System

**Not declared directly.** The working base system needs Popt only if an included application requires the library. Neither the currently tracked macOS host-capability SPEC `daruma-base-system` nor `daruma-skeleton` declares Popt directly. If RPM is part of the working base, its runtime dependency closure supplies Popt; the final working-base manifest determines inclusion.

## Build Base System

**Required transitively: `popt`, currently also `popt-devel`.** The provisional build-base manifest `daruma-build-environment-base-system` ([#179](https://github.com/Nijida-Studio/Daruma-Project/issues/179)) requires RPM 6. Installed `drm-rpm` 6.1.1-1 currently requires both `drm-popt` and `pkgconfig(popt)`. The new runtime preserves the former capability; devel supplies pkg-config. No direct Popt base requirement is necessary. The current devel requirement is dependency evidence, not an instruction to include unrelated development subpackages in the minimal build base. Do not include static-devel, debug, debugsrc, doc or lang by default.

## Other

- **Optional development:** `popt-devel` supplies the header, linker symlink, pkg-config metadata and man page. `popt-static-devel` additionally supplies the Popt archive and requires iconv/gettext devel providers. Static Popt linking works with dynamic iconv/intl; a completely static dependency closure is not available.
- **Optional debugging:** `popt-debug`, `popt-debugsrc` provide the matching native dSYM and mapped source.
- **Optional documentation and translation:** `popt-doc`, `popt-lang` provide upstream README, credits, PDF and 36 gettext catalogs.
- **Package-specific build requirements:** native GCC >=16.2.0, SDK, GNU iconv/gettext devel and gettext, pkgconf, patch, make, gzip, tar and the Daruma host/RPM configuration; see the [SPEC](popt.spec). The native shared and static library build enables NLS.
- **Package-specific test requirements:** original `testit.sh` (1/1 passed); ordinary dynamic/static Popt consumers, DE/JA/C diagnostics and 36 gettext catalogs verified. No additional external test-only provider RPM needed on Sallah.
- **Packaging:** the runtime requires `daruma-skeleton` and links native libintl/iconv and Apple system facilities. No independent tools subpackage: Popt is a library, not a CLI tool. The source RPM is distinct from debug source.

The current candidate is built, tested, and not yet signed or installed. Clean-guest migration and rebuild remain pending. The manifest's current SPEC name is recorded as implementation evidence, not a renaming of the base packages.
