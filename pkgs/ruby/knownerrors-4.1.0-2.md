<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — ruby 4.1.0-2

[Work task #437](https://github.com/Nijida-Studio/Daruma-Project/issues/437)

## Verification summary

Initial normal build exit 0 and private extraction audit exit 0 for intended inspection: all original upstream tests green, staged runtime and native debug data independently verified, 82 gems activated with empty cache. Raw external pkgconf shared embedding failed as described below, so this initial artifact set is rejected. Corrected build and private extraction audit passed, including raw shared/static metadata checks. See [release history](releases.md) for precise counts and artifact identity.

## Known errors

### RUBY-001 - Out-of-prefix embedding pkgconf metadata

- **Classification:** unresolved origin; observed historical packaging metadata defect.
- **Affected:** historical 4.1.0-1 and first 4.1.0-2 candidate.
- **Symptom / impact:** raw pkgconf output omits the native Ruby prefix library path. A clean out-of-prefix GCC-16 consumer failed to link with `ld: library 'ruby.4.1' not found`.
- **Correction / workaround:** [packaging correction](patches.md) adds `-L${libdir}` to shared metadata and provides separate archive-link metadata in static-devel. Explicit library path worked historically; corrected raw flags no longer need manual addition.
- **Verification / status:** private metadata copy and first-candidate staged prefix shared/static native consumers link and execute with correct linkage. Initial build rejected, corrected normal build and extracted raw shared/static checks passed. No upstream source patch or upstream acceptance claimed.

Historical harness accommodations for Directory Services HOME and UTF-8 filesystem locale remain, with original expectations unchanged; see [patches](patches.md).

## Acceptance and limitations

### Local migration

Corrected six binary RPMs and SRPM passed digest and private extraction verification. Historical 4.1.0-1 remains installed; no signing or package transaction performed by this work.

### Clean-guest acceptance

Pending; independent VM acceptance and complete self-hosted rebuild are separate from this native build.

### Other limitations

Package-only LLDB core and native bundled BigDecimal source listing worked for corrected candidate using explicit source-map. Ruby JIT DWARF compilation units map to the packaged Ruby source hierarchy; Rust toolchain standard-library and its cargo dependency source locations are external-provider responsibilities. Full clean-guest installed-path debugging is not yet demonstrated.
