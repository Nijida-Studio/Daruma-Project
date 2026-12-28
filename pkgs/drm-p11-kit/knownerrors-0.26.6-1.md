# drm-p11-kit 0.26.6-1 — known errors

[Daruma #336](https://github.com/Nijida-Studio/Daruma-Project/issues/336) · Native Darwin arm64 · Installed on Sallah, 2026-12-28

## P11-KIT-001 — PB · Module lifetime on Darwin

[Upstream configuration](https://github.com/p11-glue/p11-kit/blob/0.26.6/configure.ac#L47-L59) probes the ELF linker option `-z nodelete`. Darwin ld rejected `-z`, leaving the corresponding flag empty. This toolchain difference requires a platform adaptation. There is no evidence of a vendor policy restriction or a defect in Apple's pthread implementation.

Three unpatched builds reported a child process crash during fork before exec. The [Daruma patch](p11-kit-0.26.6-darwin-atfork.patch) retains a reference to the already loaded image containing the fork callback through [Apple's dlopen API](https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man3/dlopen.3.html). The image stays resident until process exit. The results support the lifetime explanation. The exact callback and impact outside the test process remain unverified.

Daruma maintains the patch. Reassess it when upstream, SDK or loader behavior changes. Verify removal with the full DBS suite and independent source rebuild. A portable change may be proposed upstream with authorization.

## P11-KIT-002 — UB · Upstream test readiness diagnostic

[Server setup](https://github.com/p11-glue/p11-kit/blob/0.26.6/p11-kit/test-server.c#L168-L169) checks only for a poll result of -1. A timeout returns zero and passes this check. The test can then report a slot-count mismatch at line 290 without reporting that readiness timed out. This classification covers the diagnostic logic alone. It does not attribute the earlier child crash to the test or to Apple. The upstream tests remain unchanged.

## Daruma packaging

The original SPEC expected catalogs while the configured language selection was empty. It also copied the HTML manual separately from upstream installation. The corrected SPEC selects all 71 supplied catalogs and sends the upstream HTML install to one package documentation directory. Daruma owns these packaging corrections. Manpage regeneration remains unavailable.

## Verification

DBS and the independent SRPM rebuild each recorded 1,142 passes, two upstream skips and zero failures or errors. The skips cover getprogname and missing GnuTLS p11tool. Host RPM verification passed for all four packages. The installed trust module listed 113 CA anchors. No external report.
