# Daruma packaging policy

## File manifests and ownership

Use explicit paths in `%files` wherever practical. Own shared directories once in the appropriate base or provider package, and use `%dir` when only the directory itself belongs to that package. Do not claim a shared directory recursively merely to install a file beneath it.

A recursive directory entry or a wildcard is acceptable when the intended payload is defined, its complete contents have been reviewed, and accepting that complete set is deliberate (for example, an installed standard library or an application's private resource tree). Document the reason when the scope is not obvious. Inspect the final staged manifest, including dotfiles and hidden directories; exclude or remove unwanted build artifacts from the BUILDROOT before creating RPMs. Preserve legitimate hidden runtime files when their purpose and ownership are known.

Do not package transient caches, generated logs, temporary files, or other state that belongs to runtime rather than installation. A provider may own an intentionally empty cache directory if its applications need that location, but consumers do not own that directory or its generated contents. Retain authenticated upstream archives as source artifacts, not as redundant binary-package cache files. For RubyGems, the Ruby package owns the common `cache/`, `gems/`, and `specifications/` directories; an individual gem owns its installed code and gemspec, not its redundant cached installer archive.

Before accepting a new release, inspect the actual RPM file lists and ownership boundaries for each nonempty subpackage. Verify that shared-directory ownership, file overlap, installed runtime functionality, and upgrade behavior are intentional. Apply this policy progressively when a SPEC is migrated or rebuilt; do not rewrite historical release records.

See the [package documentation standard](package-documentation.md) for catalog conventions.
