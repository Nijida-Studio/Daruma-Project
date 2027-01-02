<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — libcbor

[Work task #559](https://github.com/Nijida-Studio/Daruma-Project/issues/559)

## Source patches

None.

## Daruma packaging and test harness

The native shared and static CMake builds enable the upstream original tests and examples with the native CMocka test provider. Generated packaging metadata and public and internal upstream-installed headers are packaged separately from the runtime library.
