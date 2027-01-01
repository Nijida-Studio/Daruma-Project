<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — ruby-mini_mime

[Work task #519](https://github.com/Nijida-Studio/Daruma-Project/issues/519)

## Source patches

None. All 19 published gem files match the pinned original source. Both runtime database files remain byte-for-byte unchanged.

## Daruma packaging and test harness

The original upstream Rake functional suite conditionally includes a full comparison against MIME::Types. A run without the reference only executes eight tests; it is not the package acceptance criterion. The published MiniMime database dates from August 2023. Build-only Source2 and Source3 preserve the exact release-date comparator and data, installed only into a private gem directory by the genuine offline RubyGems resolver. The native bundled logger is explicitly declared because Ruby 4 no longer treats it as an implicit default gem. Nine original tests and 23 assertions are required on both Minitest profiles; source, staged and extracted tests pass. No host dependency or runtime capability is added for the historical gems. The separate original lint command is not claimed to have passed.

Only the original runtime library, two MIME databases and exact published gem metadata are explicitly staged; the license and optional README/changelog have explicit paths. CI, development, benchmark and hidden files, test fixture gems and shared Ruby directories are excluded from binary RPMs. The current-data incompatibility is documented separately; no attempt is made to weaken the parity assertion or silently regenerate the runtime database.

**Retest condition:** compare new upstream published releases first, re-evaluate the exact reference database snapshot and full unchanged suite, test current multipart/dot-prefixed extension compatibility separately, and repeat clean-guest verification.
