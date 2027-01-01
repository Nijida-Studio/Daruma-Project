<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — asciidoctor 2.0.26-2

[Work task #434](https://github.com/Nijida-Studio/Daruma-Project/issues/434)

## Verification summary

2027-01-01. Exact staged file manifests partitioned all 102 regular files, no overlap or hidden/cache payload, and native Ruby gem activation and manual-page rendering passed. With only the main manifest present, built-in English fallback and explicit EN/DE/JA selector labels were verified; optional French rendered after the additional manifest was added. The expanded SPEC's supplemental locale probe also passed 38 assertions (three default-only plus all 35 upstream locales with optional files restored). Ordinary `rpmbuild -ba` exited before build due to 14 unresolved Ruby test gem providers. The original upstream regression target and its assertions remain intact; **no complete original regression-suite pass count is established.** Unsigned source-only RPM generated, five digests verified. No binary RPM claimed.

## Known errors

No upstream functional error established by these checks. Label translation requires the upstream document-level `attributes.adoc` include; the `lang` attribute alone does not automatically load translated labels. That is existing upstream behavior, not a bug introduced by the package split. Prior test-provider errors remain acceptance blockers, not a verified runtime fault; prior deprecation warnings remain recorded in [2.0.26-1](knownerrors-2.0.26-1.md).

## Acceptance and limitations

### Local migration

No accepted binary build, signature verification or RPM installation yet. The manifest partition was verified by isolated staging and exact manifest reconstruction, not from final generated binary RPMs. Native Ruby's bundled logger is available via the native Gem path. Restore RPM-owned gem files using the RPM package manager, not `gem pristine` (which may require re-downloading the omitted cache archive).

### Clean-guest acceptance

Pending [#397](https://github.com/Nijida-Studio/Daruma-Project/issues/397). The normal upstream regression target remains required. The same 14 unresolved Gemfile test dependencies are listed and version-constrained in the SPEC, as recorded for release 1. No test provider, original assertion or acceptance check was bypassed. Verify exact subpackage dependencies and file ownership, signed RPM installation, and default/optional locale rendering in the clean guest.

### Other limitations

Asciidoctor remains a package-specific build requirement for libzypp, not a general Build Base System component. No optional converter or syntax highlighter is bundled here. The core gem is platform-independent; execution relies on native Daruma Ruby. Locale resource presence does not imply all upstream text has been translated or that every document is automatically localized. No public release claimed.
