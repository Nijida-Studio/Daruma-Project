# Popt patch inventory

[Work task #412](https://github.com/Nijida-Studio/Daruma-Project/issues/412)

Upstream 1.19, source SHA256 `c25a4838fc8e4c1c8aacb8bd620edb3084a3d63bf8987fdad3ca2758c63240f9`. Both patches applied with zero fuzz against pinned release. Both are candidate portable fixes; upstream adoption/submission has not been verified or approved. Daruma maintains them while necessary.

| Patch | SHA256 | Purpose / observed classification and status |
| --- | --- | --- |
| `popt-1.19-pkgconfig-libiconv.patch` | `bab2e77d43eb69218120dbbb2d0cfdc4e407506c4680de7be554b856b730378d` | **UB (upstream template defect, observed on Darwin).** The unpatched upstream `popt.pc.in` exports libtool-only `LTLIBICONV` in a compiler-facing `Libs.private`, propagating an invalid `-R/usr/local/lib` via RPM/libsolv metadata; use normal compiler `LIBICONV` instead. Previously verified/installed in Daruma 1.19-4, exactly preserved in 1.19-5. No flag rewriting by consumer. Original tests unchanged. Upstream acknowledgement not established. |
| `popt-1.19-pkgconfig-libintl.patch` | `6a3b554034032b14b3603927b0d81e8becc6f8473bc6a299c4f74d11ed5c4683` | **UB (upstream source metadata omission verified with NLS enabled).** The shared library's upstream `src/Makefile.am` includes `LTLIBINTL`, but pkg-config's original private flags omit `LIBINTL`. With native NLS/static archive enabled, an actual ordinary option-parser consumer using the exact extracted `libpopt.a` and previous compiler-facing iconv-only dependencies fails on the unresolved `_libintl_*` symbols. Adding the corresponding compiler-facing `LIBINTL` makes the unmodified consumer pass, with native libintl/iconv and Apple CoreFoundation linkage. `Libs.private: -lintl -Wl,-framework -Wl,CoreFoundation -liconv`; no `-R`. Candidate in 1.19-5, original tests pass; no upstream action claimed. |

The Darwin debug split helper `daruma-popt-debug.sh` (SHA256 `d1c367fe2ac378e8c516628078e9c6336d8cd4b9c59bd8df26e76124cbebee28`) is Daruma-owned packaging infrastructure, **not an upstream bug patch**. Darwin's absent ELF linker version-script mechanism is an established platform peculiarity (PB); upstream configure already defaults away from this on Darwin, so the existing configure option explicitly disables the GNU ELF-only script without changing test assertions.

## Patch0 — compiler-facing libiconv flags

[popt-1.19-pkgconfig-libiconv.patch](popt-1.19-pkgconfig-libiconv.patch) changes one substitution in upstream `popt.pc.in`.

- **Symptom:** pkg-config static-link metadata could emit the libtool-only `-R/usr/local/lib` option, which is not an ordinary Darwin compiler-driver option.
- **Root cause:** the template used `@LTLIBICONV@`, not the configure variable intended for ordinary consumers.
- **Correction:** replace it with `@LIBICONV@` in `Libs.private`. Shared-library build flags and the algorithm for option parsing are unchanged.
- **Affected:** upstream 1.19; Daruma corrected it in 1.19-4 and retained it unchanged in 1.19-5. **UB**, portable upstream candidate maintained as a house patch; no upstream submission or adoption claimed.
- **Verification:** prior native RPM/pkg-config consumer passed; current complete original test harness and native dynamic/static consumers pass without invalid `-R` flags.

## Patch1 — include libintl for static Popt consumers

[popt-1.19-pkgconfig-libintl.patch](popt-1.19-pkgconfig-libintl.patch) follows Patch0, also changing only `popt.pc.in`.

- **Symptom:** the native consumer linked against the actual Popt static archive and the old iconv-only flags failed with unresolved `_libintl_bind_textdomain_codeset`, `_libintl_dgettext` and `_libintl_textdomain`.
- **Root cause:** upstream's library build includes internationalization linkage, but the public pkg-config template omitted its compiler-facing private dependency.
- **Correction:** `Libs.private: @LIBINTL@ @LIBICONV@`; no substitute library, test weakening, or consumer-specific flag rewrite. The resulting native flags include `-lintl -Wl,-framework -Wl,CoreFoundation -liconv`.
- **Affected:** upstream 1.19 when building the static archive with NLS; Daruma introduced the correction in 1.19-5. **UB**, portable upstream candidate maintained as a house patch; no upstream submission or adoption claimed.
- **Verification:** the same ordinary option-parser consumer links and runs with the corrected raw pkg-config flags; dynamic library test, original `testit.sh` (1/1), and German/Japanese/C diagnostics pass. Static Popt uses dynamic libintl/iconv; a wholly static provider closure is not available.

## Darwin packaging adaptation (PB)

[daruma-popt-debug.sh](daruma-popt-debug.sh) packages matching dSYM and build-mapped source separately. It validates one native shared-library/dSYM UUID and all five compiled source units, not an upstream source defect. Darwin's absent ELF linker version script is handled by the existing upstream-compatible configure option. No third-party test assertions are changed.

The two patches are integrated in the [SPEC](popt.spec) under [#403](https://github.com/Nijida-Studio/Daruma-Project/issues/403). Re-evaluate applicability against later upstream versions and retain the history when a patch is superseded.
