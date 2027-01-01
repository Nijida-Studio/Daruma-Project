# Environment roles — scdoc

[Work task #405](https://github.com/Nijida-Studio/Daruma-Project/issues/405)

| Environment / phase | Role | Reason and evidence |
| --- | --- | --- |
| Virgin Daruma common build base | Included; installed `scdoc` provides compatibility name `drm-scdoc` | The provisional `daruma-build-environment-base-system` SPEC ([#179](https://github.com/Nijida-Studio/Daruma-Project/issues/179)) explicitly requires `drm-scdoc`; RPM 6 (`drm-rpm`) declares it as a **BuildRequires** because it generates its man pages. Installed `scdoc` provides the old capability while preserving the upstream name. |
| Package-specific build of scdoc | C99 compiler, make, tar; Daruma host capability and build configuration | SPEC declares `daruma-base-system`, `daruma-rpm-config`, `drm-gcc >= 16.2.0`, `%{__make}`, `%{__tar}`. Ordinary native shell, core utilities, GNU grep/sed and Apple SDK/debug tools are used by the build and packaging recipe. The common base already provides the native compiler and make/archive tools. |
| Test phase | Original shell-script/CLI checks | Nine executable upstream scripts with 56 checks; use the built `scdoc`, POSIX shell and common utility commands. No separate framework or additional test-only RPM was needed on Sallah. Clean-guest dependency closure remains to be verified. |
| End-user environment | Optional | Users need `scdoc` only to generate man pages from scdoc markup. It is not a mandatory application/user runtime merely because it is in Virgin. Runtime declares `daruma-skeleton`; its pkg-config metadata creates the ordinary `/usr/local/bin/pkg-config` dependency. Native executable links Apple libSystem only. |
| Developer/debugging | Optional `scdoc-debug`, `scdoc-debugsrc` | Both require exact matching `scdoc = 1.11.5-2`; symbols and source are separate and do not belong in the common build or end-user base. The debugger itself is supplied by the appropriate Apple developer environment. |

No additional devel, static-devel, tools, doc or lang RPM is emitted for this pilot. The command-line tool is the package itself, there is no public linkable library, the two manuals and short upstream README are integral documentation, and no separate translation catalogs were present. The source RPM is distinct from optional debug source files.

This describes the provisional Virgin manifest and actual SPEC/dependency metadata, not proof that the planned clean VM already exists. The signed local package rename and upgrade passed RPM transaction, integrity and native CLI checks. A clean-guest migration and rebuild remain pending.
