<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — popt 1.19-6

[Work task #432](https://github.com/Nijida-Studio/Daruma-Project/issues/432)

## Verification summary

2027-01-01. Exact canonical ordinary DBS rebuild passed; unchanged `testit.sh` **1 PASS, 0 SKIP, 0 FAIL, 0 XFAIL/XPASS/ERROR**. Main RPM contains DE and JA message catalogs, the optional `popt-lang` contains the other 34; all 36 byte-identical to installed release 5 and independently decoded. No shared or duplicate manifest paths. The actual extracted main-only dynamic library emitted German `Unbekannte Option`, Japanese `不明なオプション` and English `unknown option` in both C and en_US. Shared and actual archive-by-path static consumers, native ABI, and matching Darwin debug/source checks passed. All seven binary RPMs and SRPM passed five RPM6 digests each, unsigned.

## Known errors

No unresolved functional runtime bug established. The initial packaging attempt's awk character-class syntax error was corrected without altering the upstream test assertions or translations. Earlier metadata fixes recorded in [patches.md](patches.md) remain unchanged.

## Acceptance and limitations

### Local migration

Release 5 remained installed during the canonical release-6 build and audit. After the Python RPM build ended, all seven release-6 binary RPMs were signed and verified against the trusted local keyring, then installed after the ordinary transaction test passed. Only the seven matching release-5 packages were replaced. All package and database verification checks, installed DE/JA main and 34 optional catalog ownership, and installed shared and static consumers passed.

### Clean-guest acceptance

Pending. Verify fresh default-only installation and full upgrade with optional translations from release 5, and release-6 installation in the clean VM. No public release claimed.

### Other limitations

- Source language English is the built-in upstream fallback: no artificial English catalog was introduced. German and Japanese are actual shipped upstream translations; all remaining upstream translations are optional and preserved.
- Static Popt uses the existing native dynamic libiconv/libintl providers; no wholly static dependency closure is asserted.
- Exact extracted native dylib/dSYM UUID `16AF56FC-903F-3513-96D6-2D0D7984DA40` matched, with all five compiled translation units present. LLDB source listing located packaged `popt.c:156` via staging source map, without launching a live process. Installed-path debug/source acceptance passed without a source map; LLDB listed the actual installed source without launching a process.

See [release history](releases.md#119-6) for exact checksums and retained AMTS evidence. Release-5 history is preserved separately.
