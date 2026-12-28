---
package: drm-p11-kit
updated: 2026-12-28
---

# Known errors — drm-p11-kit

## P11-KIT-001 — Fork handler lifetime on Darwin arm64

- **Scope** — [#336](https://github.com/Nijida-Studio/Daruma-Project/issues/336), p11-kit 0.26.6, Daruma GCC 16.2.0 on Darwin 27.2.0.
- **Observed** — Three unmodified builds failed the slot count assertion in /server/open-session. macOS reported a child process crash in the atfork call chain before exec. The test continued after a ten-second wait without a server socket. No failure in a deployed application has been established.
- **Portability** — [Upstream configure.ac](https://github.com/p11-glue/p11-kit/blob/0.26.6/configure.ac#L47-L59) requests ELF linker support for keeping the library loaded. Darwin ld rejects -z and the probe leaves LDFLAGS_Z_NODELETE empty. The observed behavior is consistent with a callback outliving its loadable image. The exact callback was not independently identified.
- **Daruma adaptation** — [The Darwin patch](p11-kit-0.26.6-darwin-atfork.patch) uses dladdr and [Apple dlopen with RTLD_NOLOAD](https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man3/dlopen.3.html) to retain a process-lifetime reference to the already loaded image containing the callback. It excludes the main executable. This intentionally keeps the affected image resident until exit. No global loader settings, pthread substitution or test changes are required.
- **Verification** — Full DBS suite passed with 1,142 passes and two upstream skips. Recheck the upstream loader policy and run the complete suite and independent source rebuild on toolchain, SDK or upstream changes.

[Version-specific handling and verification for 0.26.6-1](knownerrors-0.26.6-1.md)
