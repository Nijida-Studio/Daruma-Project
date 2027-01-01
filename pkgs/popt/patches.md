<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — popt

[Work task #412](https://github.com/Nijida-Studio/Daruma-Project/issues/412)

## Source patches

Upstream 1.19, source SHA256 `c25a4838fc8e4c1c8aacb8bd620edb3084a3d63bf8987fdad3ca2758c63240f9`. Both patches applied with zero fuzz against pinned release. Both are candidate portable fixes; upstream adoption/submission has not been verified or approved. Daruma maintains them while necessary.

### Patch0 — compiler-facing libiconv flags

[popt-1.19-pkgconfig-libiconv.patch](popt-1.19-pkgconfig-libiconv.patch) changes one substitution in upstream `popt.pc.in`.

- **Symptom:** pkg-config static-link metadata could emit the libtool-only `-R/usr/local/lib` option, which is not an ordinary Darwin compiler-driver option. This metadata also propagated through RPM/libsolv consumers.
- **Root cause:** the template used `@LTLIBICONV@`, not the configure variable intended for ordinary consumers.
- **Correction:** replace it with `@LIBICONV@` in `Libs.private`. Shared-library build flags and the algorithm for option parsing are unchanged.
- **Affected:** upstream 1.19; Daruma corrected it in 1.19-4 and retained it unchanged in 1.19-5. **UB**.
- **Ownership and upstream status:** portable upstream candidate maintained as a house patch; no upstream submission or adoption claimed.
- **Verification:** prior native RPM/pkg-config consumer passed; current complete original test harness and native dynamic/static consumers pass without invalid `-R` flags.
- **Retest/removal condition:** check the tagged template and static/dynamic consumers on upstream upgrades.

SHA-256: `bab2e77d43eb69218120dbbb2d0cfdc4e407506c4680de7be554b856b730378d`

### Patch1 — include libintl for static Popt consumers

[popt-1.19-pkgconfig-libintl.patch](popt-1.19-pkgconfig-libintl.patch) follows Patch0, also changing only `popt.pc.in`.

- **Symptom:** the native consumer linked against the actual Popt static archive and the old iconv-only flags failed with unresolved `_libintl_bind_textdomain_codeset`, `_libintl_dgettext` and `_libintl_textdomain`.
- **Root cause:** upstream's `src/Makefile.am` includes `LTLIBINTL` in the library build, but the public pkg-config template omitted its compiler-facing private dependency.
- **Correction:** `Libs.private: @LIBINTL@ @LIBICONV@`; no substitute library, test weakening, or consumer-specific flag rewrite. The resulting native flags include `-lintl -Wl,-framework -Wl,CoreFoundation -liconv`.
- **Affected:** upstream 1.19 when building the static archive with NLS; Daruma introduced the correction in 1.19-5. **UB**.
- **Ownership and upstream status:** portable upstream candidate maintained as a house patch; no upstream submission or adoption claimed.
- **Verification:** the same ordinary option-parser consumer links and runs with the corrected raw pkg-config flags; dynamic library test, original `testit.sh` (1/1), and German/Japanese/C diagnostics pass. Static Popt uses dynamic libintl/iconv; a wholly static provider closure is not available.
- **Retest/removal condition:** recheck NLS-enabled static archive linking on upstream upgrades.

SHA-256: `6a3b554034032b14b3603927b0d81e8becc6f8473bc6a299c4f74d11ed5c4683`

## Daruma packaging and test harness

The Darwin debug split helper `daruma-popt-debug.sh` is Daruma-owned packaging infrastructure, **not an upstream bug patch**. Darwin's absent ELF linker version-script mechanism is an established platform peculiarity (PB); upstream configure already defaults away from this on Darwin, so the existing configure option explicitly disables the GNU ELF-only script without changing test assertions.

### Darwin packaging adaptation (PB)

[daruma-popt-debug.sh](daruma-popt-debug.sh) packages matching dSYM and build-mapped source separately. It validates one native shared-library/dSYM UUID and all five compiled source units, not an upstream source defect. Darwin's absent ELF linker version script is handled by the existing upstream-compatible configure option. No third-party test assertions are changed.

SHA-256: `d1c367fe2ac378e8c516628078e9c6336d8cd4b9c59bd8df26e76124cbebee28`

The two patches are integrated in the [SPEC](popt.spec) under [#403](https://github.com/Nijida-Studio/Daruma-Project/issues/403). Re-evaluate applicability against later upstream versions and retain the history when a patch is superseded.

### Default-language packaging (release 6)

The [SPEC](popt.spec) partitions the upstream `%find_lang` output by locale path while preserving language annotations. The first recipe attempt exposed a Darwin awk syntax incompatibility, corrected by splitting path components rather than matching escaped slashes in a regular-expression character class. The exact manifest equality, count, duplicate-path and DE/JA checks remain strict. No upstream source patch or catalog change; all 36 message files are byte-identical to release 5. English uses the upstream source-string fallback. The build, original tests and extracted main-only DE/JA/C/en_US diagnostic consumers pass. See [release 6](releases.md#119-6) and [#432](https://github.com/Nijida-Studio/Daruma-Project/issues/432).
