<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — browser-ui-test

[Work task #584](https://github.com/Nijida-Studio/Daruma-Project/issues/584)

## Source patches

None. All 30 published browser-ui-test source files are byte-identical to the authenticated Git commit.

## Daruma packaging and test harness

- Four exact runtime tarballs verified against the authenticated Rust Yarn lock. A private symlink to the separately owned Daruma Puppeteer 25.7.0-2 module avoids duplicate ownership.
- Exclude pngjs's upstream development-only lint configuration and yarn lock, not runtime files. Preserve the upstream LICENSE files, explicit file manifests, and the platform-dependent readline-sync runtime helpers.
- Original five independent suites were executed unmodified. Upstream development package-lock used privately via npm ci without lifecycle scripts; target runtime module symlinks select the exact authenticated Rust runtime versions. No browser was downloaded or launched. Browser-dependent suites await Chromium. No fake browser result or test suppression.
