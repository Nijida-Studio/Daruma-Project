<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — scdoc

[Work task #407](https://github.com/Nijida-Studio/Daruma-Project/issues/407)

## Source patches

None. The official SourceHut archive is unchanged from the verified bootstrap release. No `Patch` entries, no modification of scdoc's source or tests.

## Daruma packaging and test harness

- Native Apple Silicon build using Daruma GCC and Apple SDK. Preserve the upstream make entry points and all original tests.
- The upstream test helper prints `OK` or `FAIL` rather than reliably returning a failure exit status. Daruma's SPEC requires exactly nine scripts, exactly 56 `OK` results and no `FAIL`; this is an external acceptance harness, not a source patch or altered test expectation. See [known errors](knownerrors-1.11.5-2.md).
- The shared Daruma `daruma-dsym.sh` helper is unchanged, with checked SHA-256. Separate `symbols/` and `source/` into different RPMs. Compiler and assembler map build paths to `/usr/local/src/debug/scdoc-1.11.5-2/source`. Verify one scdoc executable/dSYM UUID pair, and all nine C sources plus three headers byte-identical to the official archive. The current build verifies the remapped DWARF compilation directory and matching UUID.
- Native executable and staged man-page generation remain checked. RPM compatibility aliases and bounded obsoletes cover the former `drm-scdoc` and `drm-scdoc-debug` names. No unrelated package SPECS are changed in this pilot.
- The signed local migration to scdoc 1.11.5-2 and its debug/debugsrc RPMs is complete. The superseded bootstrap SPEC is retained until clean-guest migration is accepted; this is one package identity, not a second catalog package. No public release yet.
