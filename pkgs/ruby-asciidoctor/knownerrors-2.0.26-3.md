<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — ruby-asciidoctor 2.0.26-3

[Work task #443](https://github.com/Nijida-Studio/Daruma-Project/issues/443)

## Verification summary

2027-01-01. The renamed SPEC declares the new main and optional Ruby package names, the exact new main dependency, and versioned former-name compatibility capabilities. The fresh private stage matches both release 2 file manifests byte-for-byte, all 102 files accounted without overlaps or hidden/cache payload, and native gem activation, manual-page rendering and all 38 supplemental locale assertions passed. The ordinary `rpmbuild -ba` still exits 11 on 14 missing upstream test-provider packages before build or test assertions. The original regression target is unchanged; **no complete original regression-suite pass count is established.** Unsigned source-only RPM generated, five digests verified. No binary RPM claimed.

## Known errors

No upstream functional error established. Package names do not affect upstream label selection; the upstream `attributes.adoc` include is still required to explicitly load translated labels. Previous [release 1](knownerrors-2.0.26-1.md) and [release 2](knownerrors-2.0.26-2.md) findings remain historical. Missing test providers are an acceptance blocker, not a verified runtime fault.

## Acceptance and limitations

### Local migration

No accepted previous binary package or installation, and no signed current binary build/install yet. Compatibility `Provides` and `Obsoletes` were verified in parsed RPM metadata; the real signed upgrade transaction remains unverified. The unchanged native CLI is `asciidoctor`, and the gem identity remains `asciidoctor`; only RPM names change. The original upstream source gem remains in the SRPM, no installer archive in the intended binary payload.

### Clean-guest acceptance

Pending [#397](https://github.com/Nijida-Studio/Daruma-Project/issues/397). The same 14 unresolved test dependencies and exact version constraints remain required. No test provider, original assertion or acceptance check was bypassed. Verify actual binary package dependencies, ownership, signed installation, and default/optional locale rendering in the clean guest before accepting the normal regression suite and local installation.

### Other limitations

Asciidoctor is a package-specific build requirement for libzypp, not a general Build Base System component. No optional converter or syntax highlighter bundled. The gem itself is platform-independent; execution relies on native Daruma Ruby. No public release claimed.
