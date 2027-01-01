# Environment roles — scdoc

[Work task #405](https://github.com/Nijida-Studio/Daruma-Project/issues/405)

## Base System

**Not required directly.** The working base system does not need a manual-page generator for ordinary use. Users who generate manual pages can install `scdoc` separately. The currently tracked `daruma-base-system` SPEC describes macOS host capabilities and does not declare scdoc.

## Build Base System

**Required: `scdoc` (main package).** The provisional build-base manifest `daruma-build-environment-base-system` ([#179](https://github.com/Nijida-Studio/Daruma-Project/issues/179)) explicitly requires `drm-scdoc`. RPM 6 declares it as a BuildRequires for generating its manual pages. Installed `scdoc` provides the old capability while preserving the upstream name. No additional scdoc debugging or source RPM is necessary for the minimal build base.

## Other

- **Optional debugging:** `scdoc-debug` and `scdoc-debugsrc` provide matching symbols and sources. Both require the matching release `scdoc = 1.11.5-2` and are not part of either minimal base.
- **Package-specific build requirements:** the SPEC declares `daruma-base-system`, `daruma-rpm-config`, `drm-gcc >= 16.2.0`, make and tar. Ordinary native shell, core utilities, GNU grep/sed and Apple SDK/debug tools are used by the build and packaging recipe.
- **Package-specific test requirements:** nine original shell scripts with 56 checks use the built scdoc, POSIX shell and common utility commands. No separate framework or additional test-only RPM was needed on Sallah.
- **Packaging:** the executable links Apple libSystem only. Runtime requires `daruma-skeleton`; its pkg-config metadata creates the ordinary pkg-config dependency. No additional devel, static-devel, tools, doc or lang RPM is emitted; the command, two manuals and short upstream README are integral. The source RPM is distinct from optional debug source.

The signed local package rename and upgrade passed RPM transaction, integrity and native CLI checks. Clean-guest migration and rebuild remain pending. The manifest's current SPEC name is recorded as implementation evidence, not a renaming of the base packages.
