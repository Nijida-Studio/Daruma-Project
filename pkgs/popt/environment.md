# Environment roles — Popt

[Work task #410](https://github.com/Nijida-Studio/Daruma-Project/issues/410)

| Environment / phase | Role | Reason and evidence |
| --- | --- | --- |
| Virgin Daruma common build base | Transitive runtime and development requirements | The provisional base manifest ([#179](https://github.com/Nijida-Studio/Daruma-Project/issues/179)) requires RPM6. Installed `drm-rpm` 6.1.1-1 requires both `drm-popt` and `pkgconfig(popt)`. The new runtime preserves the former capability; the devel RPM supplies pkg-config. No separate direct Popt base requirement is necessary. |
| Host/Base System and Skeleton | Not directly required | Neither declares Popt directly. The runtime package itself requires `daruma-skeleton`. |
| Package-specific build of Popt | Native GCC >=16.2.0, SDK, GNU iconv/gettext devel and gettext, pkgconf, patch, make, gzip, tar | The [SPEC](popt.spec) declares these BuildRequires and the Daruma host/RPM configuration. Ordinary shared and static library build with NLS enabled. |
| Test phase | Original upstream shell test and native consumers | Original `testit.sh` passed (1/1); ordinary dynamic/static Popt consumers, DE/JA/C diagnostics and 36 gettext catalogs verified. No additional external test-only provider RPM needed on Sallah. |
| End-user / application runtime | Install only if used by native applications | Versioned shared library links native libintl and libiconv and the Apple system frameworks/libraries. Optional docs and localized messages are separate. |
| Development | `popt-devel`; optional `popt-static-devel` | Header, linker symlink, pkg-config and man page; static archive additionally requires the existing iconv/gettext development providers. Popt static linking works with dynamic intl/iconv; a fully static closure is not promised. |
| Diagnostics | Optional matching `popt-debug`, `popt-debugsrc` | Native dSYM and its exact mapped source, not direct Virgin/runtime prerequisites. |

No independent tools package is necessary: Popt is a library, not a CLI tool. Doc and lang are optional subpackages. The source RPM is distinct from debug source. The build-base dependency evidence describes provisional Virgin and current native RPM metadata, not clean-VM acceptance. The candidate must still be signed, installed and verified under the appropriate approval, then rebuilt and accepted in the planned clean guest. See [release history](releases.md), [known errors](knownerrors-1.19-5.md) and [package database Epic #401](https://github.com/Nijida-Studio/Daruma-Project/issues/401).
