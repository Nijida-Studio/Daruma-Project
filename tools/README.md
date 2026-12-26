# Daruma build helpers

## Mach-O debug packages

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

## Mixed C and GNU Fortran builds

For a package that runs programs mixing C stdio and GNU Fortran on the
same redirected standard streams, select the [ODTS #164](https://github.com/Nijida-Studio/Daruma-Project/issues/164)
trial explicitly from the checkout. Stage the package's sources and
patches as for a regular DBS build.

```sh
tools/dbs-mixed-fortran.sh ./path/to/package.spec
```

The helper calls the installed `/usr/local/bin/dbs build` with the supplied
arguments, including optional `-c`, and returns its exit status. It sets
`GFORTRAN_UNBUFFERED_PRECONNECTED=y` for the whole build. The selection
applies to GNU Fortran child processes in every phase. It leaves separate
file units buffered. Frequent small writes to redirected standard streams
can be slower. The helper rejects conflicting caller settings.

This checkout-only trial does not change the default DBS invocation or
install a profile. Record the selection with the build results. Rebuilds
from an SRPM also need the same selection to reproduce this environment.
Programs run later outside DBS keep their normal runtime defaults.
Applications that require ordering should explicitly flush at both
language boundaries when they control the source.

## Rust compiler and debug sources

The [Rust package](https://github.com/Nijida-Studio/Daruma-Project/issues/234)
uses `tools/daruma-rust.py` as Source99. The SPEC pins this file and the
16 other inputs. Verify the signed Rust source and bootstrap archives,
then stage all inputs in the shared SOURCES directory. If an existing
Source99 has a different checksum, resolve that difference before building.
The source RPM includes the helper.

Run the following from the repository root with DBS 0.1.0-6 or later.

```sh
/usr/local/bin/dbs build "$PWD/pkgs/drm-rust/drm-rust.spec"
```

DBS selects the Name-Version workspace. Use the same SPEC and helper
revision throughout the build. Rust, LLVM and the test suites use four
jobs. Apple Clang and the python.org interpreter are temporary bootstrap
dependencies pending [#235](https://github.com/Nijida-Studio/Daruma-Project/issues/235)
and [#171](https://github.com/Nijida-Studio/Daruma-Project/issues/171).
The production compiler uses remapped paths. The test build uses
real source paths so upstream fixture lookups can read the original files.
The build selects only the Apple Silicon Rust standard library. The LLVM
backends for AArch64, WebAssembly and X86 are included in the compiler.

Cargo links Daruma curl with HTTP/2 and uses the same Daruma libssh2
for Git over SSH. See [#224](https://github.com/Nijida-Studio/Daruma-Project/issues/224)
and [#307](https://github.com/Nijida-Studio/Daruma-Project/issues/307).
On Apple, `curl-sys` checks `curl-config --features` before selecting
the native library. The locked `libnghttp2-sys` crate always builds an
archive. The symbol checks ensure it contributes no nghttp2 definitions
to Cargo. Daruma curl loads Daruma nghttp2 at runtime.

Until a compatible Daruma libgit2 is available, Cargo uses the signed
release's libgit2 sources. Recheck that choice when the native provider
becomes available. The toolchain also requires Daruma OpenSSL, zlib,
zstd, SQLite and libiconv.


The RPM check runs LLVM, the default stage2 suite, Cargo, rustfmt, Clippy
and the standard library architecture generator. Look for the four exit
codes in the build log. A nonzero value fails the package. Host tools use
the deployment minimum of the native providers. Test clients and the
standard library retain the upstream arm64 minimum. Use a short private
temporary directory outside the source tree with no period in its path.
The SPEC sets this up for every phase.

Track the separate LLDB, Rust Analyzer and JavaScript checks in
[#241](https://github.com/Nijida-Studio/Daruma-Project/issues/241).

The installed `COPYRIGHT.html` and `COPYRIGHT-library.html` include the
external Cargo packages. When a release tarball places `vendor` inside the
source tree, the upstream generator classifies these dependencies as
local. During staging the helper exposes that same directory under a
private Cargo home and runs the unmodified generator offline. It verifies
both reports against the signed inputs checked in
[#292](https://github.com/Nijida-Studio/Daruma-Project/issues/292).
Recheck the workspace list, package metadata and embedded notices before
updating the two report hashes for a new release.

Rust's generator omits top-level `COPYING`, `THIRD_PARTY` and
`THIRD_PARTY.txt` files. The helper also preserves these originals under
`share/doc/rustc/vendor-notices/<crate-version>/` for packages in the
toolchain report. Verify their paths and digests against the source
archive when updating the package.

Before the tests rebuild any object files, the helper collects the dSYMs
and referenced sources from the private installation. For LLVM archives
it assigns unique member names before the static link and verifies each
member against its original object. This lets dsymutil distinguish files
such as the two LLVM `BasicBlock.cpp` implementations.

The host tools use the Daruma deployment minimum. For compiler-rt, the
CMake configuration selects `SANITIZER_MIN_OSX_VERSION` from the standard
library's deployment target. Check the first CMake configuration in a
clean workspace. An existing cache can retain an earlier sanitizer
minimum. The build checks both the cached value and the final dynamic
library load commands. See
[#248](https://github.com/Nijida-Studio/Daruma-Project/issues/248).

In the private installation, Apple `dsymutil` records each staged image
in a relocation map. The helper verifies the architecture and file name
before replacing only `binary-path` with the installed image path. The
relocation entries stay byte-identical. See
[#301](https://github.com/Nijida-Studio/Daruma-Project/issues/301).

Two generated lint examples in the compiler book contain local source
paths. On a private copy of the generated Markdown, the helper removes
the build directory from those two paths and keeps the file names, lines
and columns. The build's own `rustbook` regenerates the search index and
its links. The helper compares every other rendered change against those
two path corrections and the new index name. See
[#302](https://github.com/Nijida-Studio/Daruma-Project/issues/302).

The debug RPM stores `uuids.tsv`, `paths.tsv`, `sources.sha256` and
`source-map.lldb` alongside the symbols and sources. Use the UUID index
to select the dSYM for the exact executable or library. When inspecting
an extracted package, point the LLDB source mappings at the extracted
debug tree. No system-wide source symlink is necessary.
