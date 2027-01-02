<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — augeas

[Work task #547](https://github.com/Nijida-Studio/Daruma-Project/issues/547)

## Source patches

### Patch0 — Synchronize Darwin locale queries

[augeas-1.15.0-gnulib-darwin-nl-langinfo.patch](augeas-1.15.0-gnulib-darwin-nl-langinfo.patch)

- **Symptom:** Release 1 twice failed the bundled gnulib test-nl_langinfo-mt on Sallah, exit 133.
- **Root cause:** The bundled configure treated Darwin nl_langinfo as thread-safe. Gnulib documents this assumption as incorrect. The earlier trap was not independently diagnosed.
- **Correction:** Select the existing locked implementation on Darwin and size its item table for the platform. Apply the upstream m4 decision directly to the release configure script. No test files change.
- **Affected:** Augeas 1.15.0 with the bundled gnulib snapshot on Darwin.
- **Ownership and upstream status:** Daruma backport of [gnulib 8ebd5a9](https://github.com/coreutils/gnulib/commit/8ebd5a9aa7e24dce4ac2fd4f5074b43b00759d54).
- **Verification:** Check both configure definitions, then run the full gnulib and Augeas suites with the original assertions. The multithreaded test passed.
- **Retest/removal condition:** Drop once the release includes both fixes and passes both suites unmodified.

SHA-256: `4b40d1dee02e7ae6c64e60eb8f55c2298bc6a040eb9148ddd5a330001ecda640`

## Daruma packaging and test harness

Upstream [distcheck](https://github.com/hercules-team/augeas/blob/release-1.15.0/Makefile.am) excludes the independent gnulib libc checks. Daruma explicitly enables them and runs make check. Staged dynamic and static API consumers and augtool modify isolated hosts fixtures. Test lenses remain in the source archive. The binary package ships the complete runtime lens set. Source99 [daruma-dsym.sh](../../tools/daruma-dsym.sh) checks Mach-O UUIDs and stages symbols and sources separately.

SHA-256: `fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e`
