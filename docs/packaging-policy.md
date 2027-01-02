# Daruma packaging policy

## Upstream versions and dependency compatibility

Daruma is a rolling-release distribution. Start with the latest stable upstream major version of each package and dependency; use the latest appropriate release within that major version. Do not select an older major version solely because a consumer's declared version constraint or existing test suite expects it.

When a newer dependency is rejected or causes a build, runtime, or test failure, investigate solutions in this order before proposing an older version:

1. Upstream: current releases, source, issue tracker, accepted fixes, and compatibility patches for both the consumer and the dependency.
2. Homebrew and MacPorts: current formula and Portfile sources, including relevant patch files and their history.
3. openSUSE: SPECs, patches, and packaging policy where they may provide a relevant solution to a dependency, platform, or Daruma policy problem.

Evaluate the evidence, prefer applicable upstream fixes or well-founded portability patches, and verify compatibility with the actual newer dependency and the original functional tests. Do not merely remove dependency guards or weaken tests to claim compatibility. Document the source and rationale for any adopted patch.

Only after these investigations may an older major version be considered. Present the concrete findings, alternatives, and consequences for discussion before adopting a downgrade or an older compatibility provider. If a fallback is agreed, select the closest suitable, maintained version to the latest release; avoid unnecessary major-version gaps. A parallel version is likewise an explicit decision, not an automatic fallback.

## File manifests and ownership

Use explicit paths in `%files` wherever practical. Own shared directories once in the appropriate base or provider package, and use `%dir` when only the directory itself belongs to that package. Do not claim a shared directory recursively merely to install a file beneath it.

A recursive directory entry or a wildcard is acceptable when the intended payload is defined, its complete contents have been reviewed, and accepting that complete set is deliberate (for example, an installed standard library or an application's private resource tree). Document the reason when the scope is not obvious. Inspect the final staged manifest, including dotfiles and hidden directories; exclude or remove unwanted build artifacts from the BUILDROOT before creating RPMs. Preserve legitimate hidden runtime files when their purpose and ownership are known.

Do not package transient caches, generated logs, temporary files, or other state that belongs to runtime rather than installation. A provider may own an intentionally empty cache directory if its applications need that location, but consumers do not own that directory or its generated contents. Retain authenticated upstream archives as source artifacts, not as redundant binary-package cache files. For RubyGems, the Ruby package owns the common `cache/`, `gems/`, and `specifications/` directories; an individual gem owns its installed code and gemspec, not its redundant cached installer archive.

Before accepting a new release, inspect the actual RPM file lists and ownership boundaries for each nonempty subpackage. Verify that shared-directory ownership, file overlap, installed runtime functionality, and upgrade behavior are intentional. Apply this policy progressively when a SPEC is migrated or rebuilt; do not rewrite historical release records.

## Default package languages

Daruma's standard languages are English, German and Japanese. Include the available upstream resources for these languages in the default package that owns the corresponding software or data. English may be the source-language fallback rather than a separate translation file. German and Japanese are included when upstream supplies them; do not generate empty or invented translations. Package other available translations in the optional `-lang` subpackage when they can be separated without breaking functionality, and do not emit an empty `-lang` package.

Partition generated language manifests into exact disjoint file lists, check that they cover the intended upstream language resources and retain shared-directory ownership with the appropriate provider. Verify default-language use with only the default package installed and optional languages with `-lang`. Apply this policy progressively when migrating packages or rebuilding an existing catalogued SPEC, not to an active build.

## Ruby gem naming

Use `ruby-<gem-name>` for source RPMs that package an upstream Ruby gem, consistent with Daruma's `python-<module-name>` convention. Preserve the upstream gem name, command names and `rubygem(<gem-name>)` capability. A command-line gem may additionally provide its conventional unprefixed program capability for dependencies and migration. Language and other meaningful RPM subpackages inherit the canonical Ruby package name. Keep one package Epic and catalog history when migrating a former name; do not create a duplicate independent package identity.

See the [package documentation standard](package-documentation.md) for catalog conventions.
