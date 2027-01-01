<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — python

[Work task #423](https://github.com/Nijida-Studio/Daruma-Project/issues/423)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 3.15.3 | 1 | Bootstrap built and installed 2026-12-29 (main, development, debug only); historical, not public. | [#171](https://github.com/Nijida-Studio/Daruma-Project/issues/171) |
| 3.15.3 | 2 | Corrected build and original tests passed; six non-GUI RPMs locally signed and installed 2027-01-01, not public. | [#417](https://github.com/Nijida-Studio/Daruma-Project/issues/417) · [#418](https://github.com/Nijida-Studio/Daruma-Project/issues/418) · [#421](https://github.com/Nijida-Studio/Daruma-Project/issues/421) |

## Source provenance

- Official [CPython 3.15.3 release](https://www.python.org/downloads/release/python-3153/), [source archive](https://www.python.org/ftp/python/3.15.3/Python-3.15.3.tar.xz). The original archive matches the official release SHA-256, with upstream Sigstore bundle verification against `hugo@python.org` and issuer `https://github.com/login/oauth` during the bootstrap, using official [verification guidance](https://www.python.org/downloads/metadata/sigstore/). The original source and bundle digests were rechecked before release-2 build.

  SHA-256: `56662f9aa410e0477977b21dcda5f81884e5e0083c915e7259d2f4ccde4fb1a8`

- Sigstore bundle `Python-3.15.3.tar.xz.sigstore`.

  SHA-256: `a508ff9899e81d78cdda4f7c82751bb126b7cbcf7a2bcbf3e2149f79106d1fb5`

- Shared Daruma `daruma-dsym.sh` unchanged, pinned source helper SHA-256.

  SHA-256: `fecf0552e5963769371211fdc986c3c95b827c2b1670f444406c67f282aa034e`

- Release-1 SPEC last verified local commit `cfdf76691b24732cfc5018833a7b7c7f5783ddf0`, canonical SPEC SHA-256.

  SHA-256: `bc588bf2795cc1b7f5fce563f0f5fe0567548ff3bffaee2e7b78137b18d8c085`

- Release-2 **initial build** SPEC local [commit 181a83d](https://github.com/Nijida-Studio/Daruma-Project/commit/181a83de7415769c4a4cb30bdeef10f562b8086d), actual canonical SHA-256 before build. The commit is local; this link is the prospective repository destination, not evidence of publication.

  SHA-256: `cfea389eabbc1ca1a63dd88b562427eb0b176fae52174c59dfa3cdbce72b5d70`

- Corrected release-2 current build SPEC local [commit 641396b](https://github.com/Nijida-Studio/Daruma-Project/commit/641396b0c380c1909f2a78fc23d67dafad7c0de5), including pip staging correction [commit 9ea6f76](https://github.com/Nijida-Studio/Daruma-Project/commit/9ea6f76e489ceca0b5dcf1699a585eae547dedca). Both are locally verified commit identifiers; no publication claim.

  SHA-256: `08277e136035c603d5cf63da94b02536c33f7b8d73d81a14efcf8a09eb529de0`

## Release records

### 3.15.3-1

Native CPython shared interpreter with the experimental LLVM 21 JIT, isolated `/opt/daruma.opt/python` prefix and native system library providers. The ordinary original full standard regression run and then-required SRPM replay passed with 52,165 reported tests, 473 successful files, 83 expected file skips and five resource exclusions; regular 2,576 individual skips, replay 2,577; no failures or reruns. Verified 81 matching native ARM64 image/dSYM pairs and 1,234 debug sources, C-extension/embedding consumer, actual JIT execution, standard imports and SQLite, headless Tcl 8.6.19, IDLE help. Installed main/devel/debug only; optional Tkinter/IDLE are not installed. No public release claimed.

#### Artifact checksums

- **`drm-python-3.15.3-1.aarch64.rpm`**

  SHA-256: `84b5237cf4c9f4a32067711166125d3c0290292583516e1b1f90af9f78229c94`

- **`drm-python-devel-3.15.3-1.aarch64.rpm`**

  SHA-256: `8ef2449cb88abda02bbac34810e67076592e7bd9ef54d89c0388941f4938df9b`

- **`drm-python-debug-3.15.3-1.aarch64.rpm`**

  SHA-256: `bef13d8fd4e5393617fd35b8e7bdade0809520a5713793053d5c4faf2575e9d4`

- **`drm-python-tkinter-3.15.3-1.aarch64.rpm`**

  SHA-256: `28fa0908f2fa87ad760078f04b9e9d4359fe60bc2e2230d43f67d94a514484e5`

- **`drm-python-idle-3.15.3-1.aarch64.rpm`**

  SHA-256: `3734e05bd645d8db5cf27440cf8eac07e5a2bfcdc1af17c0b515c7e20a997ab2`

- **`drm-python-3.15.3-1.src.rpm`**

  SHA-256: `5e44776302695800b6f9c7f0306e6950b46aed0dc78ce4ee3d51ec3ac6941705`

### 3.15.3-2

Candidate adopts upstream `python` name and increments Daruma release. Versioned Provides/Obsoletes keep all five legacy package capabilities, ordinary update not multiversion; current /opt prefix, upstream source, native LLVM21 JIT and original tests unchanged. Eight genuine package payloads: main, devel, static-devel, doc, tkinter, idle, debug and debugsrc. The `python` main remains the common Build Base System interpreter; GUI, debug, source, static and documentation packages are optional selections. Package-specific builds use development headers as needed. `python-devel`/`python-static-devel` declare the explicitly named gettext linker dependency, not an unrelated set of development packages. No separate `python-tools`/`python-lang` generated. The same test-only environment is retained. #### Initial candidate build — 2027-01-01 (rejected)

The first ordinary DBS/RPM6 build from commit `181a83d` exited 0 after 52,165 reported tests, 2,576 individual skips, 473 successful files, 83 expected file skips and five resource exclusions, no failures or reruns. However, the extracted main lacked bundled pip's installed module and both CLI launchers: the existing bootstrap pip unexpectedly satisfied the root-staging dependency probe. This is an actual packaging failure, not a regression-suite PASS for the complete package. See [PYTHON-004](knownerrors-3.15.3-2.md#python-004--bundled-pip-omitted-when-rebuilding-over-installed-python). The initial RPMs are retained for evidence only and must not be used for installation or mixed with the corrected build. All five stored digests verified, no signature.

#### Artifact checksums (rejected initial set)

- **`python-3.15.3-2.aarch64.rpm`**

  SHA-256: `d0470459c1534b7a9132692f5bbfc8b5ee72a8cdb3df8d4ea00725db31292445`

- **`python-debug-3.15.3-2.aarch64.rpm`**

  SHA-256: `d58dc6c0618e83066cf3886fc7d7b2dd0bfd50eb685effa149ee8175f98c6274`

- **`python-debugsrc-3.15.3-2.aarch64.rpm`**

  SHA-256: `40addc1e17f370cefe9edfbee31d20619aea8f9bdf9da5ee5008875f33d904b9`

- **`python-devel-3.15.3-2.aarch64.rpm`**

  SHA-256: `9fffcdc0bb98834a2279c9542fb04d09956a02b301f57df95640e1dbf1efccdd`

- **`python-doc-3.15.3-2.aarch64.rpm`**

  SHA-256: `1d5b9dada2a7aeef57f217ea7624199dd9b309a3c09a920a0e9709b97e713637`

- **`python-idle-3.15.3-2.aarch64.rpm`**

  SHA-256: `3a911413db4d8f55c863e31aeefc4e8b3b6f0ed7a222558f3ddd2d3e2ec679d5`

- **`python-static-devel-3.15.3-2.aarch64.rpm`**

  SHA-256: `867a6635b81301b830fc16dfc81bdb54b87c682634041c728cfa4a2188144b98`

- **`python-tkinter-3.15.3-2.aarch64.rpm`**

  SHA-256: `75e59d7721d10f47148587f2508c335bfaeb3091ffd402be1ca1f8d2802e5d8d`

- **`python-3.15.3-2.src.rpm`**

  SHA-256: `fc14d9908b8781c8fe5e8734515034ce87b039aacafd8dca06f04ad339682d27`

#### Corrected candidate rebuild — 2027-01-01

The SPEC now runs the same upstream bundled-wheel offline ensurepip flow with a root-scoped `--ignore-installed` staging step and explicit pip payload checks, preserving original tests and live predecessor. Discrete runtime/development/static/manual/GUI files enumerated explicitly; only intentionally reviewed recursive standard-library, header and dSYM/source trees remain. Private preflight proved correct pip staging without touching installed pip. The second ordinary full native DBS build from commit `641396b` exited 0 with two jobs, 52,165 reported tests, 2,576 individual skips, 473 test files OK, 83 expected file skips, five resource exclusions, zero unexpected failures, SUCCESS (8 min 4 sec). This matches the standard upstream regression results of the prior regular build. All 116 modules built and imported. Actual private RPM root owns pip 26.3, both final-prefix launchers and metadata; extracted core-only pip/RECORD and imports/JIT, native SQLite, all three JIT execution checks, separate headless Tcl and IDLE help passed. No interactive Aqua GUI acceptance claimed. Private C-extension and dynamic embedding with the selected macOS 27.3 SDK, static embedding with native shared intl, 81/81 ARM64 binary/dSYM pairs, all declared native linkage owners and package-only LLDB source lookup passed. Debugsrc has 1,207 C/header/source files including 1,176 byte-identical upstream sources and final generated headers, no private bootstrap-only tree. All five stored RPM6 header/payload digests OK on each artifact; no signature installed or trust altered. No independent SRPM replay, no live installation or public release. Keep this corrected artifact set together; previous candidate is rejected.

Complete manifest review: main 9,795 entries (6,180 legitimate bytecode/cache paths), devel 322, static-devel 1 actual archive, doc 5, debug 731, debugsrc 1,307, idle 540 (375 legitimate bytecode/cache paths), tkinter 55 (39 legitimate bytecode/cache paths). No hidden paths or stray temp/build/log paths and no duplicate regular ownership; sole shared directory `/usr/local/src/debug/python-3.15.3-2` intentional. The two historically implicit package-specific parent dirs are documented for future refinement rather than rebuilding again only for metadata while dependency/transaction acceptance is pending.

#### Artifact checksums (corrected build, unsigned)

- **`python-3.15.3-2.aarch64.rpm`**

  SHA-256: `ea5b08b0a718dd4dd03a4d07e0d0a4c84544f9ef35e7e13d972914610a454c7c`

- **`python-devel-3.15.3-2.aarch64.rpm`**

  SHA-256: `0089616658f7161fc3b0ed0258edfa040f3d7ab874ae06743feda4b2d9a135ec`

- **`python-static-devel-3.15.3-2.aarch64.rpm`**

  SHA-256: `588aece646b8304f2ac518ca66d1221b0661aae8e89f81bbb4a51a9bc82f65fe`

- **`python-doc-3.15.3-2.aarch64.rpm`**

  SHA-256: `01203d55b1f2867c298111e33333cac6a267e10e22f6001bcf706b8cfbe58310`

- **`python-debug-3.15.3-2.aarch64.rpm`**

  SHA-256: `97d69029580b0420fada109392bc7f57ec917a468cd87b209642819a3f2e6f6f`

- **`python-debugsrc-3.15.3-2.aarch64.rpm`**

  SHA-256: `c37fc9776e844bfa4e3d1353bba787b1a831e7af9f4abd1a04730f5af3844650`

- **`python-tkinter-3.15.3-2.aarch64.rpm`**

  SHA-256: `961663f593f97b411aa75f0935ff24e5e811814924b60a7880ec0a98cf669ab9`

- **`python-idle-3.15.3-2.aarch64.rpm`**

  SHA-256: `8014dcd97f41f50e68ed4c37bbd78b1454fce5d4ac07c7769cfdc4706fd74e2a`

- **`python-3.15.3-2.src.rpm`**

  SHA-256: `82ef42398e6c0d91dac622ae11515ddd2971da9e678c950daf51ab33d0cccce8`

#### Local installation (2027-01-01)

The six corrected non-GUI binary RPMs were signed with the existing local Daruma build key, verified against the trusted RPM keyring, and installed after a successful ordinary upgrade transaction test. The inventory diff contains only three obsolete bootstrap `drm-python` packages removed and the six new RPMs added. All `rpm -V` and RPM database checks passed; `drm-python`, `drm-python-devel`, `drm-python-debug` and `python3` compatibility capabilities resolve to the new packages. Tkinter and IDLE remain unsigned/uninstalled optional candidates. The existing independent prefix and Python 3.15.3 JIT are preserved. Actual installed pip 26.3, both pip launchers and module ownership, core imports and SQLite check passed. Native C extension, dynamic and archive-by-path static embedding consumers passed. Installed dylib/dSYM UUID `BB83E55B-BB16-3BAA-8006-C52377FC4A6A` matched; LLDB listed the installed `Python/pylifecycle.c` source at `Py_Initialize`, without source mapping or process launch. No public release or clean-guest acceptance.

#### Artifact checksums (locally signed binary RPMs)

- **`python-3.15.3-2.aarch64.rpm`**

  SHA-256: `6a1c1d96538f4b0c43d7b24b1692986b200f323c3792acb1c5634128e35279e2`

- **`python-debug-3.15.3-2.aarch64.rpm`**

  SHA-256: `7b9939cddbebc95659562024d3fe3c88f1191328b38b55603cba179adc47c7e1`

- **`python-debugsrc-3.15.3-2.aarch64.rpm`**

  SHA-256: `6fa48c0e45c7b067d0bb508c025ae19ebf0aef5136db7a4e1be0c732136c7a8d`

- **`python-devel-3.15.3-2.aarch64.rpm`**

  SHA-256: `22dface8ebeac9b16e38656ec0b1f9418f157751ee1915d54d10c0623989f344`

- **`python-doc-3.15.3-2.aarch64.rpm`**

  SHA-256: `7dd8e3bf88d8907c6c7baeac69ed20ffa1c648225a67f33679d0fb58a2db4a4a`

- **`python-static-devel-3.15.3-2.aarch64.rpm`**

  SHA-256: `595cc56a905e65e0b400232e1ca3e5dc9bd785c3e383f12fe69c8d6316bf0b24`
