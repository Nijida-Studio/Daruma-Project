<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — cmocka

[Work task #572](https://github.com/Nijida-Studio/Daruma-Project/issues/572)

## Source patches

None.

## Daruma packaging and test harness

The CMake shared and static native builds enable original unit tests and examples. The package ships text documentation, not the optional Doxygen-generated site, which would require external theme downloads and the still-pending Doxygen package. No functional tests are removed.

Clang 21's Darwin target diagnoses `-fstack-clash-protection` as unused, while CMocka's configure probe initially treats the flag as supported. Set only `WITH_STACK_CLASH_PROTECTION=OFF` for this native target, preserving all other hardening options and the strict `-Werror` flag on the original test. The additional staged consumer uses the same SDKROOT as the native CMake build.
