# Mach-O debug packages

The Stage 6 SPECs for zlib, bzip2, libiconv, XZ, Zstandard, libarchive,
gzip, Make and pkgconf share `daruma-dsym.sh` (ODTS #132–140). Stage the
helper as Source99 alongside the upstream archives before building from
a checkout. An SRPM produced by DBS already includes the helper.

Run the following from the checkout as a member of daruma-build. The
example assumes that the upstream zlib archive is already in SOURCES.

```sh
install -m 0644 tools/daruma-dsym.sh /opt/daruma.org/rpm/build/SOURCES/
dbs build "$PWD/pkgs/drm-zlib/drm-zlib.spec"
```

DBS 0.1.0-4 or later uses a single RPM build for the binary packages and
the corresponding source RPM. Build one SPEC at a time in a shared tree.
Check the exit status and the reported output paths before using the RPMs.

The helper runs at the end of the install phase while the original object
files are available. It uses macOS file, dsymutil and dwarfdump plus
Daruma bsdtar. Compile with debug information and map the build directory
to the packaged source directory for both GCC and the Darwin assembler.
For each Mach-O executable or dynamic library the helper checks for a
matching dSYM UUID and DWARF compilation units.

The debug RPM installs bundles under
`/usr/local/src/debug/NAME-VERSION-RELEASE/symbols` and corresponding
sources under `source` next to it. In LLDB, load the executable or
library, use `target symbols add /path/to/FILE.dSYM`, then use
`source list -n FUNCTION` to check a source line. When inspecting
unpacked RPMs, map `/usr/local/src/debug` to the unpacked debug tree
with `settings set target.source-map`.
