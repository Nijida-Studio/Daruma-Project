<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — ruby

[Work task #439](https://github.com/Nijida-Studio/Daruma-Project/issues/439)

## Source patches

None. Upstream Ruby source and all original tests are unchanged.

## Daruma packaging and test harness

- Native Apple Silicon GCC and Rust, shared and static interpreter with both YJIT and ZJIT. Preserve /opt prefix and original ten public links.
- The complete original upstream tests use private HOME, except the unchanged username expansion case which compares Directory Services with HOME and is run separately using the account's real home and private gem/config/temp paths. RubySpec and syntax-suggest use a supported UTF-8 filesystem locale. The pinned complete RSpec closure materializes offline rather than downloading during test preparation. These are historical verified harness adaptations, not weakened assertions.
- RubyGems installation writes redundant bundled source archives to the staging cache. Remove exactly the 39 staged .gem files, leaving the empty cache and all installed gems, gemspecs and extension build-complete markers. All 39 removed filenames are present among the 40 gem archives in the official Ruby source tar; win32ole is the sole source-only gem archive on Darwin. The installed gem extension build-complete markers are functional metadata, not build logs. Never touch host caches or user gems.
- Explicit file manifests cover private prefix, native library, tools, exact pkg-config and static archive files, doc and common gem directories. Deliberately reviewed recursive payloads are the installed standard library, bundled gem code and native extensions, default gem specifications, public headers, ri reference and matching debug trees. Site/vendor directories own only directory entries.
- [daruma-ruby-dsym.sh](daruma-ruby-dsym.sh) preserves upstream-created dSYMs, builds missing bundles, verifies every Mach-O UUID and DWARF compilation unit and copies mapped C/Rust sources. No source modifications; helper unchanged from release 1.

  SHA-256: `7e515692170a76e2d983d78c0d4a05eb07d45fbf5a28f4ddf62fdd700da2134e`

- **RUBY-001 (embedding pkgconf metadata):** historical ruby-4.1.pc omitted `-L${libdir}`, so a raw out-of-prefix native consumer fails to find libruby. The corrected staging recipe adds the existing prefix library directory, without modifying upstream source. The optional static-devel RPM supplies a second `ruby-static-4.1.pc` derived from the upstream static link variable. Static embedding includes native GMP and Darwin Objective-C/CoreFoundation/system libraries; calling pkgconf --static on the ordinary shared package does not select the static archive. Private live-metadata copy and staged-prefix probes verified raw shared and static flags, correct Mach-O dependencies and execution. Both probes are now additive checks after the unchanged original suite; final corrected normal build and extracted raw shared/static verification passed.
