#!/usr/local/bin/python3
# SPDX-License-Identifier: Apache-2.0
"""Daruma Rust source, native payload and debug checks for the RPM build."""
import hashlib
import json
import os
from pathlib import Path
import plistlib
import re
import shutil
import stat
import subprocess
import sys
import tempfile

HOST = "aarch64-apple-darwin"
ROOT = Path.cwd()
OUT = ROOT / "build" / HOST
RUST_COMMIT = "4fe83d837d4fb63f0c49e9bf5c74ea07cb8ced25"
CARGO_COMMIT = "6b5fa4792519f6f5da5af5cc67d7f00ae8170532"
CRLF = {
    "MC/AsmParser/preserve-comments-crlf.s",
    "tools/llvm-mca/X86/directives-handle-crlf.s",
    "tools/split-file/Inputs/basic-aa.crlf",
    "tools/split-file/Inputs/basic-bb.crlf",
    "tools/split-file/basic.crlf.test",
}


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def output(*args, **kwargs):
    return subprocess.check_output(args, text=True, **kwargs).strip()


def object_id(kind, data):
    # This is Git's object identifier. The SPEC verifies the original bytes with SHA-256.
    header = kind + b" " + str(len(data)).encode() + b"\0"
    return hashlib.sha1(header + data).digest()


def verify_tree(root, expected, size, crlf=()):
    """Verify all paths, contents, symlink targets and executable modes."""
    count = 0

    def tree(directory):
        nonlocal count
        rows = []
        for path in directory.iterdir():
            mode = path.lstat().st_mode
            name = os.fsencode(path.name)
            order = name
            if stat.S_ISDIR(mode):
                order += b"/"
                kind, digest = b"40000", tree(path)
            else:
                count += 1
                if stat.S_ISLNK(mode):
                    kind, data = b"120000", os.fsencode(os.readlink(path))
                else:
                    require(stat.S_ISREG(mode), f"Unexpected file type {path}")
                    kind = b"100755" if mode & 0o111 else b"100644"
                    data = path.read_bytes()
                    if str(path.relative_to(root)) in crlf:
                        require(b"\r\n" in data, f"Expected a CRLF checkout for {path}")
                        data = data.replace(b"\r\n", b"\n")
                digest = object_id(b"blob", data)
            rows.append((order, kind + b" " + name + b"\0" + digest))
        return object_id(b"tree", b"".join(row for _, row in sorted(rows)))

    actual = tree(root).hex()
    require((actual, count) == (expected, size), f"{root} has {count} files and tree {actual}")
    print(f"Verified {count} files in {root.name}, tree {actual}", flush=True)


def verify_inputs(llvm, tidy):
    verify_tree(llvm / "llvm/test", "8e9121e5bf2a2590e9877f02829c9b2cdb00d623", 68404, CRLF)
    verify_tree(llvm / "third-party/unittest", "a2e2c52a0e61c1bce8a04a0a6e57bef3891149d1", 66)
    verify_tree(tidy, "4af1cda186cbf148a0467c903ea6c9b8823be4d8", 1561)


def cache(path):
    pairs = {}
    for line in path.read_text().splitlines():
        if line.startswith(("#", "//")) or "=" not in line:
            continue
        key, value = line.split("=", 1)
        pairs[key.split(":", 1)[0]] = value
    return pairs


def check_identity(path, release, revision, llvm=None):
    text = output(path, "-vV")
    details = dict(line.split(": ", 1) for line in text.splitlines() if ": " in line)
    require(details.get("host") == HOST and details.get("release") == release and
            details.get("commit-hash") == revision, f"Unexpected compiler identity {path}\n{text}")
    if llvm is not None:
        require(details.get("LLVM version") == llvm, f"Unexpected LLVM version {path}\n{text}")
    print(text, flush=True)


def check_toolchain():
    bootstrap = OUT / "stage0/bin"
    require((bootstrap.parent / ".rustc-stamp").read_text().strip() == "2026-11-12",
            "Incorrect stage0 release date")
    check_identity(bootstrap / "rustc", "1.100.0", "0ef1bc386059596dada8fb65b50425aab2ea637a",
                   "23.1.5")
    check_identity(bootstrap / "cargo", "1.100.0", "3acc79c0c841844675bc53a605922dbfc441e750")
    require((ROOT / "git-commit-info").read_text().splitlines()[0] == RUST_COMMIT,
            "Incorrect release source revision")
    require((ROOT / "src/tools/cargo/git-commit-info").read_text().splitlines()[0] == CARGO_COMMIT,
            "Incorrect Cargo release source revision")
    check_identity(OUT / "stage2/bin/rustc", "1.101.0", RUST_COMMIT, "23.1.8")
    check_identity(OUT / "stage2-tools-bin/cargo", "1.101.0", CARGO_COMMIT)


def check_sanitizer_configuration(values):
    require(values.get("DARWIN_osx_ARCHS") == "arm64", "The native Darwin sanitizer set is incorrect")
    require(values.get("SANITIZER_MIN_OSX_VERSION") == "11.0",
            "The sanitizer minimum must match the arm64 standard library")
    print("Verified arm64 compiler-rt minimum 11.0", flush=True)


def check_build(prefix):
    check_cargo_providers(prefix)
    check_driver_members()
    generated = cache(OUT / "llvm/build/CMakeCache.txt")
    wanted = {
        "CMAKE_OSX_ARCHITECTURES": "arm64",
        "CMAKE_LIBTOOL": str(ROOT / "daruma-llvm-libtool"),
        "LLVM_TARGETS_TO_BUILD": "AArch64;WebAssembly;X86",
        "LLVM_INCLUDE_TESTS": "ON",
        "LLVM_LIT_ARGS": "-sv -j 4",
        "ZLIB_LIBRARY": str(prefix / "lib/libz.dylib"),
        "zstd_LIBRARY": str(prefix / "lib/libzstd.dylib"),
    }
    for key, value in wanted.items():
        require(generated.get(key) == value, f"{key} should be {value}, got {generated.get(key)}")
    targets = output(OUT / "llvm/build/bin/llvm-config", "--targets-built").split()
    require(sorted(targets) == ["AArch64", "WebAssembly", "X86"], f"Wrong LLVM targets {targets}")
    print("Verified LLVM backends", *targets, flush=True)
    for project in ("llvm", "lld", "native/sanitizers"):
        values = cache(OUT / project / "build/CMakeCache.txt")
        sdk = Path(values["CMAKE_OSX_SYSROOT"])
        require(sdk.samefile(os.environ["SDKROOT"]), f"Unexpected SDK in {project}, {sdk}")
        for key, value in values.items():
            if "IGNORE_PREFIX_PATH" not in key and value.startswith("/opt/homebrew/"):
                raise SystemExit(f"Unexpected provider in {project}, {key}={value}")
    check_sanitizer_configuration(cache(OUT / "native/sanitizers/build/CMakeCache.txt"))
    require(output(OUT / "stage2/bin/rustc", "--print", "sysroot") == str(OUT / "stage2"),
            "Incorrect stage2 sysroot")
    check_toolchain()

def darwin_archive_members(path):
    """Read the BSD archive layout written by Darwin libtool and Rust."""
    with path.open("rb") as f:
        require(f.read(8) == b"!<arch>\n", f"Not a BSD archive {path}")
        while header := f.read(60):
            require(len(header) == 60 and header[58:] == b"\x60\n", f"Bad header in {path}")
            size = int(header[48:58].strip())
            long_name = int(header[3:16]) if header.startswith(b"#1/") else 0
            require(0 <= long_name <= size, f"Bad member name size in {path}")
            raw_name = f.read(long_name) if long_name else header[:16].rstrip(b" /")
            name = raw_name.rstrip(b"\0").decode()
            payload = f.read(size - long_name)
            require(len(payload) == size - long_name, f"Truncated {name} in {path}")
            if size & 1:
                require(f.read(1) == b"\n", f"Bad archive padding in {path}")
            if not name.startswith("__.SYMDEF"):
                yield name, payload, int(header[16:28].strip() or b"0")


def apple_archive(args):
    """Keep distinct LLVM objects identifiable when rustc bundles them in one rlib."""
    tool = output("/usr/bin/xcrun", "--find", "libtool")
    require(Path(tool).is_absolute() and Path(tool).name == "libtool", "Missing Apple libtool")
    if "-static" not in args or "-o" not in args:
        os.execv(tool, [tool, *args])
    begin = args.index("-o") + 2
    target = Path(args[begin - 1])
    if not re.fullmatch(r"libLLVM[A-Za-z0-9_+-]*\.a", target.name):
        os.execv(tool, [tool, *args])
    # Rust supplies distinct deterministic member timestamps. Darwin's final
    # linker resets N_OSO timestamps. Qualify basenames before the merge.
    members = [Path(p) for p in args[begin:]]
    require(members and all(p.suffix == ".o" and p.is_file() for p in members),
            f"Unsupported LLVM archive command {args[:begin]}")
    names = [f"{target.stem}-{i:04d}-{p.name}" for i, p in enumerate(members)]
    with tempfile.TemporaryDirectory(prefix="drar.", dir=".") as scratch:
        inputs = []
        for obj, name in zip(members, names, strict=True):
            temporary = Path(scratch).relative_to(Path.cwd()) / name
            os.link(obj, temporary)
            inputs.append(temporary)
        subprocess.run([tool, *args[:begin], *inputs], check=True)
        for obj, expected, actual in zip(members, names, darwin_archive_members(target), strict=True):
            name, content, _ = actual
            blob = obj.read_bytes()
            # Darwin pads an archive member with newlines to the next 8-byte boundary.
            require(name == expected and content[:len(blob)] == blob
                    and content[len(blob):] in {b"\n" * n for n in range(8)},
                    f"Archive member differs from {obj} in {target}")

def check_driver_members():
    base = OUT / "stage2-rustc" / HOST / "release/build/rustc_llvm"
    archives = list(base.glob("*/out/librustc_llvm-*.rlib"))
    require(len(archives) == 1, f"Ambiguous compiler LLVM archive {archives}")
    names = [name for name, _, _ in darwin_archive_members(archives[0]) if name.endswith(".o")]
    require(len(names) == len(set(names)), "Duplicate compiler LLVM archive member")
    groups = ("libLLVMCore", "libLLVMSandboxIR")
    for group in groups:
        require(any(s.startswith(group + "-") and s.endswith("-BasicBlock.cpp.o") for s in names),
                f"Missing distinct BasicBlock object for {group}")
    print("Verified unique compiler archive object names", len(names), flush=True)


def check_signed_source(archive, manifest):
    """Compare every signed release input with the tree after the upstream checks."""
    import tarfile
    with archive.open("rb") as f:
        digest = hashlib.file_digest(f, "sha256").hexdigest()
    require(digest == "cbf1722005834f9a35d2154c8030a20a948da03c5299d6aa33dbca82ea43a04a",
            "Source archive digest changed")
    files = {}
    different = []
    mode_changes = []
    roots = {}
    prefix = "rustc-1.101.0-src/"
    with subprocess.Popen(["/usr/local/bin/xz", "-dc", "-T1", archive],
                          stdout=subprocess.PIPE) as unpack:
        with tarfile.open(fileobj=unpack.stdout, mode="r|", bufsize=128 * 1024, stream=True) as tar:
            for entry in tar:
                if entry.isdir():
                    continue
                require(entry.name.startswith(prefix), f"Invalid source path {entry.name}")
                rel = entry.name[len(prefix):]
                path = Path(rel)
                require(not path.is_absolute() and ".." not in path.parts and rel not in files,
                        f"Unexpected source entry {rel}")
                local = ROOT / path
                if entry.issym():
                    content = os.fsencode(entry.linkname)
                    actual = os.fsencode(os.readlink(local)) if local.is_symlink() else None
                else:
                    require(entry.isfile(), f"Unexpected archive member {rel}")
                    content = tar.extractfile(entry).read()
                    present = local.is_file() and not local.is_symlink()
                    actual = local.read_bytes() if present else None
                    if present and (entry.mode & 0o111) != (local.stat().st_mode & 0o111):
                        mode_changes.append(rel)
                if content != actual:
                    different.append(rel)
                files[rel] = hashlib.sha256(content).hexdigest()
                root = path.parts[0] if len(path.parts) > 1 else "."
                roots[root] = roots.get(root, 0) + 1
        unpack.stdout.read()
        require(unpack.wait() == 0, "Could not read the entire release archive")
    rows = "".join(f"{digest}  {path}\n" for path, digest in sorted(files.items()))
    if manifest:
        manifest.write_text(rows)
    print("Signed release", len(files), "files, manifest", hashlib.sha256(rows.encode()).hexdigest(),
          "counts", sorted(roots.items()), flush=True)
    print("Content differences", len(different), different[:15], "executable bit differences",
          len(mode_changes), mode_changes[:15], flush=True)
    expected = {p for p in files if p.startswith("tests/")}
    tests = {str(p.relative_to(ROOT)) for p in (ROOT / "tests").rglob("*")
             if p.is_file() or p.is_symlink()}
    print("Test inventory changes", len(tests ^ expected), sorted(tests ^ expected)[:15], flush=True)
    require(expected and tests == expected and not different and not mode_changes,
            "The original source or test tree changed")
    verify_tree(ROOT / "src/llvm-project/llvm/test",
                "8e9121e5bf2a2590e9877f02829c9b2cdb00d623", 68404, CRLF)
    verify_tree(ROOT / "src/llvm-project/third-party/unittest",
                "a2e2c52a0e61c1bce8a04a0a6e57bef3891149d1", 66)
    # The release tarball has no Git history. Its release commit is the merge
    # matched by tidy. Compare the affected subtrees to that commit offline.
    require((ROOT / "git-commit-info").read_text().splitlines()[0] == RUST_COMMIT,
            "Unexpected Rust source revision")
    require((ROOT / "compiler/rustc_codegen_gcc/libgccjit.version").read_text().strip()
            == "37ea7cd851f04ee6a313c5067c9fde9328f876aa", "Unexpected GCC gitlink pin")
    verify_tree(ROOT / "compiler/rustc_error_codes",
                "488c7d557ea714a2e77a4bc5bd0459cc66ebfbe9", 520)
    verify_tree(ROOT / "src/rustdoc-json-types",
                "a2a3989eb079b765f3e9b771d2388df4455ba7fc", 4)
    verify_tree(ROOT / "src/tools/tidy", "a7b907b3445704005742585d051a0cd767665605", 52)


MACH = {b"\xcf\xfa\xed\xfe", b"\xce\xfa\xed\xfe", b"\xfe\xed\xfa\xcf", b"\xfe\xed\xfa\xce"}
FAT = {b"\xca\xfe\xba\xbe", b"\xca\xfe\xba\xbf", b"\xbe\xba\xfe\xca", b"\xbf\xba\xfe\xca"}

PROVIDERS = {"libz.1.dylib": "drm-zlib", "libzstd.1.dylib": "drm-zstd",
             "libssl.3.dylib": "drm-openssl", "libcrypto.3.dylib": "drm-openssl",
             "libiconv.2.dylib": "drm-libiconv", "libsqlite3.dylib": "drm-sqlite",
             "libcurl.4.dylib": "drm-curl", "libssh2.1.dylib": "drm-libssh2"}
DARUMA_LIBS = set(PROVIDERS)


def verify_providers(prefix):
    for name, owner in sorted(PROVIDERS.items()):
        path = prefix / "lib" / name
        resolved = path.resolve(strict=True)
        require(resolved.is_relative_to(prefix / "lib"), f"External provider {name}")
        for item in sorted({path, resolved}):
            actual = output(prefix / "bin/rpm", "-qf", "--qf", "%{NAME}", item)
            require(owner == actual, f"Unexpected owner of {item} {actual}")
        require(output("/usr/bin/lipo", "-archs", resolved) == "arm64", f"Bad provider {name}")
        print("Verified native provider", name, owner, flush=True)


def check_cargo_directives(crate, text, expected):
    names = set(re.findall(r"^cargo::?rustc-link-lib=(.+)$", text, re.M))
    flags = re.findall(r"^cargo::?rustc-flags=(.+)$", text, re.M)
    # On Apple, curl-sys emits a single flags directive after its HTTP/2 probe.
    if crate == "curl-sys":
        require(flags == ["-l curl"] and not names, f"Unexpected curl-sys directives {flags} {names}")
        names.add("curl")
    else:
        require(not flags, f"Unexpected {crate} link flags {flags}")
    require(names == expected and "/opt/homebrew" not in text and "/usr/local/Cellar/" not in text,
            f"Unexpected Cargo provider {crate} {sorted(names)}")
    print("Cargo provider", crate, sorted(names), flush=True)


def check_cargo_providers(prefix):
    verify_providers(prefix)
    features = output(prefix / "bin/curl-config", "--features").splitlines()
    require("HTTP2" in features, "Daruma curl must provide HTTP/2")
    directory = OUT / "stage2-tools" / HOST / "release/build"
    # libnghttp2-sys builds a static archive unconditionally. Only Daruma curl
    # supplies HTTP/2 to the executable. Verify that distinction in the image.
    required = {"curl-sys": {"curl"}, "libssh2-sys": {"ssh2"},
                "libgit2-sys": {"static=git2", "iconv", "framework=Security", "framework=CoreFoundation"},
                "libnghttp2-sys": {"static=nghttp2"}, "libsqlite3-sys": {"sqlite3"},
                "libz-sys": {"z"}, "openssl-sys": {"dylib=ssl", "dylib=crypto"}}
    for crate, expected in required.items():
        logs = list((directory / crate).glob("*/run/stdout"))
        require(len(logs) == 1, f"Expected one stage2 build record for {crate}")
        check_cargo_directives(crate, logs[0].read_text(), expected)
        if crate in ("curl-sys", "libssh2-sys"):
            require(not any((logs[0].parent.parent / "out").rglob("*.a")),
                    f"Unexpected private archive for {crate}")
    verify_cargo_loads(OUT / "stage2-tools-bin/cargo", prefix)


def verify_cargo_loads(path, prefix):
    text = output("/usr/bin/otool", "-L", path)
    names = re.findall(r"^\s+(\S+) \(compatibility version ", text, re.M)
    direct = {Path(p).name for p in names if Path(p).parent == prefix / "lib"}
    require(direct == DARUMA_LIBS - {"libzstd.1.dylib"}, f"Unexpected Cargo dependencies {direct}")
    symbols = output("/usr/bin/nm", path)
    kinds = set(re.findall(r"^\s*(?:[0-9a-fA-F]+\s+)?(\w) _(curl|libssh2|nghttp2)_\S+$",
                           symbols, re.M))
    require(kinds == {("U", "curl"), ("U", "libssh2")}, f"Unexpected Cargo transport symbols {kinds}")
    print("Cargo native dependencies", sorted(direct), flush=True)


def check_cargo_metadata(provider, version):
    require(f"host: {HOST}" in provider and "libgit2: 1.9.6 (sys:0.21.0 vendored)" in provider
            and f"libcurl: {version} (sys:0.4.90+curl-8.21.0 system ssl:OpenSSL/" in provider,
            "Missing Cargo host or provider metadata")


# Signed rust-src vendor inputs used only by the WASI target. Keep the offline
# source tree intact. No WASI target library is installed in the native sysroot.
WIT_FILES = {
    "src/rt/libwit_bindgen_cabi_realloc.a":
        "056965a5ed15886088fab589b590227435d2fae945c2b9abcde35950421dd3fb",
    "src/rt/libwit_bindgen_cabi_wasip3.a":
        "ca0e79cb4102bc4ae99c26d660d1c1b0b5c44a7afc5e34fa7d1d5840d8e8303b",
    "src/rt/wit_bindgen_cabi_realloc.o":
        "d4976fe1ff221f7a0664ec1c078587872560682dcfc498faa598a6a8800e351c",
    "src/rt/wit_bindgen_cabi_wasip3.o":
        "fd4245077dfff35d94d223946204988638ec99bab32daa52f18bf13758f768f2",
    "wasi-cli@0.2.0.wasm":
        "60b274319c9dce183269a0e3ad922b8ee4ead915f34d171de9da23a390863119",
}


def check_wit_sources(app):
    folder = app / "lib/rustlib/src/rust/library/vendor/wit-bindgen-0.62.0"
    metadata = (folder / ".cargo-checksum.json").read_bytes()
    require(hashlib.sha256(metadata).hexdigest() ==
            "5abc29df52d06f2c13c259fe390c6015128443f299e76c2b6c09ac7ce6582b88",
            "The original wit-bindgen vendor checksum file has changed")
    require(hashlib.sha256((folder / "build.rs").read_bytes()).hexdigest() ==
            "3f2a0bf44b7d9c11703c4f7cbf40eae392271f96e7b5d7928f8925733cfcfc09",
            "The wit-bindgen build script has changed")
    checksums = json.loads(metadata)
    paths = set()
    for name, digest in WIT_FILES.items():
        path = folder / name
        require(path.resolve(strict=True) == path and path.is_file() and not path.stat().st_mode & 0o111,
                f"Invalid WASI source file {name}")
        content = path.read_bytes()
        require(hashlib.sha256(content).hexdigest() == checksums["files"][name] == digest,
                f"Invalid signed vendor input {name}")
        if path.suffix == ".a":
            obj = path.stem.removeprefix("lib") + ".o"
            require(output("/usr/local/bin/bsdtar", "-tf", path).splitlines() == [obj],
                    f"Unexpected WASI archive members {name}")
            archived = subprocess.check_output(["/usr/local/bin/bsdtar", "-xOf", path, obj])
            require(archived == (path.parent / obj).read_bytes(), f"Wrong WASI object {name}")
        else:
            require(content.startswith(b"\0asm"), f"Invalid Wasm header {name}")
        paths.add(path)
    print("Verified five non-executable wit-bindgen source inputs", flush=True)
    return paths


def check_native_archive(path):
    """Check all object and metadata members, including the target deployment versions."""
    import struct
    parts = [int(n) for n in sdk_version().split(".")]
    sdk = (parts[0] << 16) | (parts[1] << 8) | (parts[2] if len(parts) == 3 else 0)
    count = 0
    for member, data, _ in darwin_archive_members(path):
        # MH_MAGIC_64, CPU_TYPE_ARM64, CPU_SUBTYPE_ARM64_ALL, MH_OBJECT.
        header = struct.unpack_from("<6I", data)
        require(header[:4] == (0xfeedfacf, 0x0100000c, 0, 1), f"Non-native {path}({member})")
        pos = 32
        versions = []
        for _ in range(header[4]):
            cmd, size = struct.unpack_from("<II", data, pos)
            require(size >= 8 and pos + size <= len(data), f"Bad load command in {path}({member})")
            if cmd == 0x32:  # LC_BUILD_VERSION
                require(size >= 24, f"Bad build version in {path}({member})")
                versions.append(struct.unpack_from("<III", data, pos + 8))
            pos += size
        # The Rust object writer leaves SDK zero on relocatable objects.
        require(pos == 32 + header[5] and versions in ([(1, 11 << 16, 0)], [(1, 11 << 16, sdk)]),
                f"Inconsistent Darwin target {versions} in {path}({member})")
        count += 1
    require(count, f"Empty archive {path}")
    print("Validated arm64 archive members", count, path.name, flush=True)
    return count


def binaries(app):
    """Walk only the private prefix. Check all native images, including library helpers."""
    source_inputs = check_wit_sources(app)
    for path in sorted(app.rglob("*")):
        if path in source_inputs:
            continue
        if path.is_symlink():
            require(path.resolve(strict=True).is_relative_to(app), f"External symlink {path}")
            continue
        if not path.is_file():
            continue
        require(path.suffix != ".wasm", f"Unexpected WebAssembly file {path}")
        # File names and executable bits do not reliably identify embedded code.
        with path.open("rb") as f:
            start = f.read(8)
        require(start[:4] != b"\0asm", f"Unexpected WebAssembly object {path}")
        require(start[:4] != b"\x7fELF", f"Unexpected ELF object {path}")
        if start[:4] in MACH | FAT or start == b"!<arch>\n":
            require(output("/usr/bin/lipo", "-archs", path) == "arm64", f"Non-native code {path}")
        if start == b"!<arch>\n":
            check_native_archive(path)
        elif start[:4] in MACH | FAT:
            yield path
        elif path.suffix in (".dylib", ".so", ".o", ".a", ".rlib"):
            raise SystemExit(f"Unexpected native file format {path}")


def uuid(path):
    ids = output("/usr/bin/dwarfdump", "--uuid", path).splitlines()
    require(len(ids) == 1 and "(arm64)" in ids[0], f"Bad UUID for {path}")
    return ids[0].split()[1]


def sdk_version():
    return output("/usr/bin/xcrun", "--sdk", "macosx", "--show-sdk-version")


def linkage(path, app, prefix):
    text = output("/usr/bin/otool", "-l", path)
    names = re.findall(r"^\s+name (.+?) \(offset \d+\)", text, re.M)
    rpaths = re.findall(r"^\s+path (.+?) \(offset \d+\)", text, re.M)
    roots = []
    for rpath in rpaths:
        require(rpath.startswith(("@loader_path/", "@executable_path/")),
                f"Unexpected rpath {path} {rpath}")
        real = (path.parent / rpath.split("/", 1)[1]).resolve()
        require(real.is_relative_to(app) and real.is_dir(), f"Broken rpath {path} {rpath}")
        roots.append(real)
    daruma = set()
    for name in names:
        if name.startswith(("/usr/lib/", "/System/Library/")):
            continue
        if name.startswith("@rpath/"):
            soname = name[7:]
            # A dylib's own LC_ID_DYLIB need not be resolvable by that library.
            if path.name == soname and path.suffix == ".dylib":
                continue
            require(any((r / soname).is_file() for r in roots), f"Unresolved {name} in {path}")
        elif name.startswith(("@loader_path/", "@executable_path/")):
            resolved = (path.parent / name.split("/", 1)[1]).resolve(strict=True)
            require(resolved.is_relative_to(app), f"External load path {name} in {path}")
        elif Path(name).parent == prefix / "lib":
            require(Path(name).is_file(), f"Missing Daruma dependency {name}")
            daruma.add(Path(name).name)
        else:
            raise SystemExit(f"Unexpected load command {name} in {path}")
    versions = re.findall(r"^\s+platform (\d+)\s+minos ([0-9.]+)\s+sdk ([0-9.]+)$", text, re.M)
    require(versions and len(versions) == text.count("cmd LC_BUILD_VERSION"),
            f"Missing platform version information for {path}")
    require({v[2] for v in versions} == {sdk_version()}, f"Incorrect SDK for {path}")
    platforms = [(platform, minimum) for platform, minimum, _ in versions]
    if path.name.startswith("librustc-stable_rt."):
        # Apple compiler-rt can tag the same arm64 slice for macOS and Mac Catalyst.
        require(platforms in ([("1", "11.0")], [("1", "11.0"), ("6", "14.0")]),
                f"Incorrect Darwin runtime platforms for {path} {platforms}")
    else:
        minimum = "11.0" if path.name.startswith("libstd-") else "27.0"
        require(platforms == [("1", minimum)], f"Incorrect macOS target for {path} {platforms}")
    print(path.relative_to(app), "versions", versions, "rpaths", rpaths, "loads", names, flush=True)
    return daruma


def stage_links(root, app, prefix, commands):
    bindir = root / prefix.relative_to("/") / "bin"
    bindir.mkdir(parents=True, exist_ok=True)
    for name in commands:
        target = app / "bin" / name
        require(target.is_file() and os.access(target, os.X_OK), f"Missing program {target}")
        link = bindir / name
        link.symlink_to(os.path.relpath(target, bindir))
        require(link.samefile(target), f"Invalid public link {link}")


LLVM_TOOLS = {"llc", "llubi", "llvm-ar", "llvm-as", "llvm-cov", "llvm-dis",
              "llvm-link", "llvm-nm", "llvm-objcopy", "llvm-objdump", "llvm-profdata",
              "llvm-readobj", "llvm-size", "llvm-strip", "opt"}


def remove_installer_files(app):
    lib = app / "lib/rustlib"
    items = (lib / "components").read_text().splitlines()
    expected = {"rust-docs", f"rust-std-{HOST}", "rustc", "cargo", "rust-analyzer-preview",
                "rustfmt-preview", "clippy-preview", "llvm-tools-preview", "rust-src"}
    require(len(items) == len(expected) and set(items) == expected, f"Unexpected components {items}")
    tools = (lib / "manifest-llvm-tools-preview").read_text().splitlines()
    require(len(tools) == len(LLVM_TOOLS) and {Path(line).name for line in tools} == LLVM_TOOLS,
            f"Unexpected LLVM tools {tools}")
    for component in items:
        require(re.fullmatch(r"[a-z0-9_.-]+", component), f"Bad component {component}")
        (lib / f"manifest-{component}").unlink()
    for name in ("components", "install.log", "rust-installer-version", "uninstall.sh"):
        (lib / name).unlink()
    require(not list(lib.glob("manifest-*")), "Unexpected rust-installer metadata")
    print("Staged rust-installer components", items, flush=True)


def debug_map(destination):
    return {f"/rustc/{RUST_COMMIT}": str(destination),
            f"/rustc-dev/{RUST_COMMIT}": str(destination),
            "/rustc/llvm": str(destination),
            "/cargo/deps": str(destination / "vendor"),
            "/cargo/build-dir": str(destination / "generated")}


def collect_sources(bundle, mapping, source_dir, files):
    for line in output("/usr/bin/dwarfdump", "--show-sources", bundle).splitlines():
        # SDK and external provider headers stay with the developer toolchain.
        if line.startswith(("/Applications/", "/Library/Developer/", "/usr/include/",
                            "/usr/local/include/", "/System/Library/")):
            continue
        line = os.path.normpath(line)
        if line in files or line in ("", ".") or re.fullmatch(r"<[^>]+>", Path(line).name):
            continue
        for key in mapping:
            if line.startswith(key + "/"):
                relative = Path(line).relative_to(key)
                break
        else:
            raise SystemExit(f"Unmapped DWARF source {line} in {bundle}")
        package_path = Path(mapping[key]).relative_to(mapping["/rustc/llvm"]) / relative
        target = source_dir / package_path
        if key == "/cargo/build-dir":
            # The compiler and each tool have separate Cargo target directories.
            matches = [p / relative for p in OUT.glob("stage2-*") if (p / relative).is_file()]
            require(matches and all(p.read_bytes() == matches[0].read_bytes() for p in matches),
                    f"Ambiguous or missing generated source {line}")
            original = matches[0].resolve()
        else:
            original = (ROOT / package_path).resolve()
        require(original.is_relative_to(ROOT) and original.is_file(), f"Missing source {line}")
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            shutil.copyfile(original, target)
            target.chmod(0o644)
        require(target.read_bytes() == original.read_bytes(), f"Source mismatch {line}")
        files[line] = (package_path, hashlib.sha256(original.read_bytes()).hexdigest())


def relocation_record(bundle, image, destdir=None):
    """Check dsymutil's binary identity and preserve its relocation data verbatim."""
    require(image.is_absolute() and ".." not in image.parts and bundle.name == image.name + ".dSYM",
            f"Wrong image for {bundle}")
    folder = bundle / "Contents/Resources/Relocations"
    record = folder / "aarch64" / (image.name + ".yml")
    require(record.resolve() == record and record.is_file() and
            {p for p in folder.rglob("*.yml")} == {record}, f"Invalid relocation map {bundle}")
    data = record.read_bytes()
    header, separator, entries = data.partition(b"\nrelocations:")
    require(separator and data.count(b"\nbinary-path:") == 1 and
            entries.endswith(b"\n...\n") and
            (entries.lstrip() == b"[]\n...\n" or entries.startswith(b"\n  - {")),
            f"Bad relocation map {record}")
    lines = header.splitlines()
    require(len(lines) == 3 and lines[0] == b"---" and
            lines[1].split() == [b"triple:", b"'arm64-apple-darwin'"],
            f"Wrong relocation architecture {record}")
    key, colon, value = lines[2].partition(b":")
    source = destdir / image.relative_to("/") if destdir is not None else image
    old = b"'" + os.fsencode(source) + b"'"
    require(key == b"binary-path" and colon and value.lstrip() == old and header.endswith(old),
            f"Unexpected relocation binary {record}")
    if destdir is not None:
        # dsymutil records its input under DESTDIR. Change only this generated field.
        require(record.stat().st_nlink == 1 and os.fsencode(destdir) not in entries,
                f"Unexpected staged relocation data in {record}")
        new = b"'" + os.fsencode(image) + b"'"
        replacement = header.removesuffix(old) + new + separator + entries
        record.write_bytes(replacement)
        require(record.read_bytes() == replacement, f"Failed to write {record}")
    return record


def symbols(path, app, directory, source_dir, mapping, files):
    identity = uuid(path)
    bundle = directory / (str(path.relative_to(app)) + ".dSYM")
    bundle.parent.mkdir(parents=True, exist_ok=True)
    symbols_run = subprocess.run(["/usr/bin/dsymutil", "-j", "4", path, "-o", bundle],
                                 text=True, capture_output=True)
    diagnostics = symbols_run.stdout + symbols_run.stderr
    if diagnostics:
        print(diagnostics, file=sys.stderr, flush=True)
    require(symbols_run.returncode == 0 and not diagnostics.strip(), f"Incomplete dSYM {path}")
    require(uuid(bundle) == identity, f"Mismatched dSYM {path}")
    summary = json.loads(output("/usr/bin/dwarfdump", "--statistics", bundle))
    require(summary["#functions"] > 0 and summary["#bytes within functions"] > 0,
            f"Missing debug functions {path}")
    collect_sources(bundle, mapping, source_dir, files)
    metadata = bundle / "Contents/Resources" / (identity + ".plist")
    with metadata.open("xb") as f:
        plistlib.dump({"DBGSourcePathRemapping": mapping, "DBGVersion": "3"}, f)
    # Work on a new inode. The upstream installer can preserve hardlinks into its image.
    with tempfile.TemporaryDirectory(dir=path.parent) as temp:
        copy = Path(temp) / path.name
        subprocess.run(["/usr/bin/strip", "-S", "-o", copy, path], check=True)
        copy.chmod(path.stat().st_mode & 0o777)
        if path.parent.name == "gcc-ld":
            # The Rust wrappers live one level below bin and use only system dylibs.
            loads = output("/usr/bin/otool", "-L", copy)
            require("@rpath/" not in loads, f"Wrapper needs its rpath {path}")
            if "path @loader_path/../lib " in output("/usr/bin/otool", "-l", copy):
                subprocess.run(["/usr/bin/install_name_tool", "-delete_rpath",
                                "@loader_path/../lib", copy], check=True)
        subprocess.run(["/usr/bin/codesign", "--force", "--sign", "-", "--timestamp=none", copy],
                       check=True)
        require(uuid(copy) == identity, f"Strip changed the UUID {path}")
        subprocess.run(["/usr/bin/codesign", "--verify", "--strict", copy], check=True)
        copy.replace(path)
    print("Verified", identity, path.relative_to(app), "functions", summary["#functions"], flush=True)
    return identity

def lit_site():
    # lit's built-in diff changes PYTHONPATH for subsequent commands.
    # Expose only the two verified packages through a private, disposable site.
    base = Path(os.environ["TMPDIR"]) / "llvm-test-python"
    base.mkdir(mode=0o700)
    env = dict(os.environ, PYTHONUSERBASE=str(base), PYTHON_CPU_COUNT="1",
               PYTHONPATH=str(ROOT / "src/llvm-project/llvm/utils/lit/lit"))
    env.pop("PYTHONNOUSERSITE", None)
    packages = Path(output(sys.executable, "-B", "-c",
                           "import site; print(site.getusersitepackages())", env=env))
    require(packages.resolve().is_relative_to(base.resolve()), "Unexpected LLVM test site")
    packages.mkdir(mode=0o700, parents=True)
    yaml_root, pygments_root = map(Path, os.environ["PYTHONPATH"].split(os.pathsep))
    expected = []
    for name, directory in (("yaml", yaml_root), ("pygments", pygments_root)):
        src = directory / name
        require(src.is_absolute() and src.is_dir(), f"Missing {src}")
        (packages / name).symlink_to(src, target_is_directory=True)
        expected.append(str(src.resolve()))
    probe = """
import json, os, site, yaml, pygments.lexers.c_cpp
from pathlib import Path
print(json.dumps([site.ENABLE_USER_SITE, os.cpu_count(),
                  str(Path(yaml.__file__).resolve().parent),
                  str(Path(pygments.__file__).resolve().parent)]))
"""
    actual = json.loads(output(sys.executable, "-B", "-c", probe, env=env))
    require(actual == [True, 1, *expected], f"Unexpected LLVM Python providers {actual}")
    print("Private opt-viewer providers", *expected, flush=True)
    return str(base)



def llvm_checks():
    build = OUT / "llvm/build"
    cfg = build / "test/lit.site.cfg.py"
    original = cfg.read_bytes()
    require(b"config.have_opt_viewer_modules = 1" in original,
            "The four opt-viewer tests need PyYAML and Pygments")
    # Supply the private Python site and worker limit to lit child processes.
    # This file is CMake output. Leave the upstream test tree unchanged.
    extra = b"""
# Only the disposable test site may supply PyYAML and Pygments to opt-viewer.
config.environment.pop("PYTHONNOUSERSITE", None)
config.environment.update(
    PYTHONUSERBASE=os.environ["DARUMA_LIT_BASE"],
    PYTHONDONTWRITEBYTECODE="1",
    PYTHON_CPU_COUNT="1",
)
"""
    controlled = original + extra
    try:
        cfg.write_bytes(controlled)
        # Report every original result category by name. Do not select, skip,
        # reclassify, retry or update any test through inherited lit options.
        env = {k: v for k, v in os.environ.items() if not k.startswith("LIT_")}
        env["DARUMA_LIT_BASE"] = lit_site()
        env["LIT_OPTS"] = ("--show-pass --show-flakypass --show-xfail --show-unsupported "
                           "--show-skipped --show-excluded --show-fixed")
        subprocess.run(["cmake", "--build", build, "--target", "check-llvm", "--parallel", "4"],
                       env=env, check=True)
        require(cfg.read_bytes() == controlled, "The generated lit environment changed")
    finally:
        if cfg.read_bytes() == controlled:
            cfg.write_bytes(original)



RUN = ("rustc", "cargo", "rustdoc", "rust-lldb")
DEV = ("rustfmt", "cargo-fmt", "cargo-clippy", "clippy-driver", "rust-analyzer")


def verify_root(root, app):
    require(root.is_absolute() and root != Path("/") and root.is_dir(), "Private root required")
    require(root.resolve() == root and app.resolve().is_relative_to(root), "Bad staging prefix")
    require(app.is_dir() and (app / "bin/rustc").is_file(), f"Missing rustc in {app}")


# Rust 1.101.0, checked against the signed vendored manifests and notice files.
# These reports are generated by upstream, including its CRLF normalization.
NOTICES = {
    "COPYRIGHT.html": (1502, 2592, "52bbaa39ec86b32565e411ba7240111acc0a48c4fc38037bcc1776e500f8f7d3"),
    "COPYRIGHT-library.html": (231, 446, "6ff267b906703be75054cd9148037ad347f3afa78f189108e60bd9933a0e3766"),
}


def check_notices(directory):
    for name, (packages, notices, expected) in NOTICES.items():
        path = directory / name
        require(path.resolve() == path and path.is_file(), f"Missing generated report {name}")
        data = path.read_bytes()
        require(data.count(b"<h3>") == packages and data.count(b"<details>") == notices
                and hashlib.sha256(data).hexdigest() == expected, f"Incomplete report {name}")
        print("Verified", name, packages, "external packages and", notices, "notices", flush=True)


def check_vendor_notices(directory):
    rows = []
    for path in sorted(directory.rglob("*")):
        require(path.resolve() == path, f"Unexpected link in {directory}")
        if path.is_file():
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            rows.append(f"{digest}  {path.relative_to(directory)}\n")
    expected = "0851ebefc571a59e1098a19cf12a22047cc83110a29c63893e1a5463b2b5bc61"
    require(len(rows) == 48 and hashlib.sha256("".join(rows).encode()).hexdigest() == expected,
            "Vendored third-party notices differ from the signed inputs")
    print("Verified", len(rows), "supplemental vendor documents", flush=True)


def stage_vendor_notices(docs):
    # The generator's filename filter omits COPYING and THIRD_PARTY.
    # Preserve these top-level documents for the exact crates in its report.
    directory = docs / "vendor-notices"
    directory.mkdir()
    report = (docs / "COPYRIGHT.html").read_text()
    crates = re.findall(r"<h3>\S+ ([\w-]+-[0-9][\w.+-]*)</h3>", report)
    require(len(set(crates)) == NOTICES["COPYRIGHT.html"][0], "Incomplete external crate list")
    for crate in crates:
        for name in ("COPYING", "THIRD_PARTY", "THIRD_PARTY.txt"):
            source = ROOT / "vendor" / crate / name
            if source.is_file():
                require(source.resolve() == source, f"Expected a regular file at {source}")
                target = directory / crate / name
                target.parent.mkdir(exist_ok=True)
                shutil.copyfile(source, target)
                target.chmod(0o644)
    check_vendor_notices(directory)


def stage_notices(app):
    """Run the original generator with a private Cargo view of the same offline inputs."""
    docs = app / "share/doc/rustc"
    manifest_list = ROOT / "src/bootstrap/src/core/build_steps/vendor.rs"
    manifests = re.findall(r'^\s*\("([^"]+/Cargo\.toml)",', manifest_list.read_text(), re.M)
    require(len(manifests) == len(set(manifests)) == 13, "Unexpected upstream vendor workspaces")
    config = (ROOT / ".cargo/config.toml").read_text()
    require(config.count('directory = "vendor"') == 1, "Unexpected release vendor configuration")
    with tempfile.TemporaryDirectory(prefix="notices-", dir=os.environ["TMPDIR"]) as tmp:
        # generate-copyright classifies everything under the source tree as
        # in-tree unless it is below CARGO_HOME. Keep this view local to the
        # generator. Both views resolve to the original signed directories.
        work = Path(tmp)
        home = work / ".cargo"
        home.mkdir()
        vendor = home / "vendor"
        vendor.symlink_to(ROOT / "vendor", target_is_directory=True)
        require(not work.is_relative_to(ROOT) and vendor.samefile(ROOT / "vendor"),
                "Expected a private view of the release vendor directory")
        (home / "config.toml").write_text(
            config.replace('directory = "vendor"', f'directory = "{vendor}"'))
        tools = OUT / "stage0/bin"
        env = dict(os.environ, HOME=tmp, CARGO_HOME=str(home), CARGO_NET_OFFLINE="true",
                   CARGO=str(tools / "cargo"), RUSTC=str(tools / "rustc"), SRC_DIR=str(ROOT),
                   CARGO_MANIFESTS=",".join(str(ROOT / p) for p in manifests),
                   VENDOR_DIR=str(ROOT / "vendor"), LICENSE_METADATA=str(ROOT / "license-metadata.json"),
                   DEST=str(work / "COPYRIGHT.html"), DEST_LIBSTD=str(work / "COPYRIGHT-library.html"))
        subprocess.run([OUT / "stage1-tools-bin/generate-copyright"], env=env, cwd=work, check=True)
        check_notices(work)
        for name in NOTICES:
            previous = docs / name
            require(previous.resolve() == previous and previous.is_file(), f"Missing {name}")
            marker = b'<h2 id="out-of-tree-dependencies">'
            old, new = previous.read_bytes(), (work / name).read_bytes()
            require(old.count(marker) == 1 and old.partition(marker)[0] == new.partition(marker)[0],
                    f"In-tree content differs in {name}")
            # Never write through a link into the retained bootstrap output.
            replacement = docs / (name + ".daruma")
            with replacement.open("xb") as file:
                file.write(new)
            replacement.chmod(0o644)
            replacement.replace(previous)
        check_notices(docs)
    stage_vendor_notices(docs)


def compiler_book_files(directory):
    """Check Rustbook's content-addressed search data and local references."""
    require(directory.is_dir() and directory.resolve() == directory,
            f"Missing compiler book {directory}")
    assets = {}
    for path in directory.rglob("*"):
        require(not path.is_symlink(), f"Unexpected compiler book link {path}")
        if path.is_file():
            assets[path.relative_to(directory)] = path.read_bytes()
    indices = [p for p in assets if p.match("searchindex-*.js")]
    require(len(indices) == 1, "Expected one compiler book search index")
    index = indices[0]
    sha = hashlib.sha256(assets[index]).hexdigest()
    require(index == Path(f"searchindex-{sha[:8]}.js"), f"Incorrect search index hash {index}")
    links = set()
    for path, data in assets.items():
        for name in re.findall(rb"searchindex-[0-9a-f]{8}\.js", data):
            require(name == os.fsencode(index), f"Stale compiler book search link in {path}")
            links.add(path)
    pages = {p for p in assets if p.suffix == ".html"} - {Path("toc.html")}
    scripts = {p for p in assets if p.match("searcher-*.js")}
    require({Path("index.html"), Path("print.html")} <= pages and len(scripts) == 1 and
            links == pages | scripts, "Incomplete compiler book search links")
    return assets, index


def stage_compiler_book(app):
    """Render the generated lint examples with release-relative source paths."""
    book = app / "share/doc/docs/html/rustc"
    before, old = compiler_book_files(book)
    prefix = os.fsencode(ROOT) + b"/"
    if all(prefix not in data for data in before.values()):
        return
    chapters = (("allowed-by-default", "std"), ("warn-by-default", "core"))
    refs = {Path(f"lints/listing/{name}.html"): 1 for name, _ in chapters}
    refs.update({Path("print.html"): 2, old: 2})
    require({p: b.count(prefix) for p, b in before.items() if prefix in b} == refs,
            "Unexpected compiler book source references")
    generated = OUT / "md-doc/rustc"
    require(generated.resolve() == generated and generated.is_dir() and
            not any(p.is_symlink() for p in generated.rglob("*")),
            "Missing generated compiler book or unexpected source link")
    with tempfile.TemporaryDirectory(dir=book.parent) as temp:
        # Bootstrap may hardlink files into md-doc. Only edit new private copies.
        source = Path(temp) / "rustc"
        rendered = Path(temp) / "html"
        shutil.copytree(generated, source)
        for chapter, crate in chapters:
            path = source / f"src/lints/listing/{chapter}.md"
            data = path.read_bytes()
            module = f"library/{crate}/src/prelude/mod.rs".encode()
            require(data.count(prefix) == data.count(prefix + module + b":") == 1,
                    f"Unexpected source paths in {chapter}")
            path.write_bytes(data.replace(prefix + module, module))
        # The search index tokenizes the examples. Regenerate it with its own renderer.
        subprocess.run([OUT / "stage1-tools-bin/rustbook", "build", source, "-d", rendered,
                        "--rust-root", ROOT], check=True)
        after, new = compiler_book_files(rendered)
        require(old != new and before.keys() - {old} == after.keys() - {new},
                "Unexpected compiler book file changes")
        require(all(prefix not in data for data in after.values()), "Local paths in compiler book")
        for path in before.keys() - {old}:
            expected = before[path].replace(prefix, b"").replace(os.fsencode(old), os.fsencode(new))
            require(after[path] == expected, f"Unexpected rendering change in {path}")
        for path, data in after.items():
            if before.get(path) != data:
                original = book / (old if path == new else path)
                (rendered / path).chmod(stat.S_IMODE(original.stat().st_mode))
                (rendered / path).replace(book / path)
        (book / old).unlink()
        require(compiler_book_files(book) == (after, new), "Incomplete staged compiler book")
        print("Regenerated compiler book search index", old, new, flush=True)


def stage(root, application, prefix, debug):
    app = root / application.relative_to("/")
    verify_root(root, app)
    stage_notices(app)
    stage_compiler_book(app)
    target = root / debug.relative_to("/")
    target.mkdir(parents=True, exist_ok=False)
    directory = target / "symbols"
    source_dir = target / "source"
    mapping = debug_map(debug / "source")
    remove_installer_files(app)
    stage_links(root, app, prefix, RUN + DEV)
    payload = {}
    files = {}
    used = set()
    for path in binaries(app):
        identity = symbols(path, app, directory, source_dir, mapping, files)
        bundle = directory / (str(path.relative_to(app)) + ".dSYM")
        relocation_record(bundle, application / path.relative_to(app), root)
        used.update(linkage(path, app, prefix))
        payload[str(path.relative_to(root))] = identity
    require(payload and files, "The debug package is empty")
    require(DARUMA_LIBS == used, f"Unexpected Daruma libraries {sorted(used)}")
    for name in ("compiler/rustc/src/main.rs", "library/core/src/ops/function.rs",
                 "src/llvm-project/llvm/include/llvm/ADT/DenseMap.h"):
        require((source_dir / name).is_file(), f"Missing native debug source {name}")
    (target / "uuids.tsv").write_text("".join(
        f"{v}\t/{k}\n" for k, v in sorted(payload.items())))
    (target / "sources.sha256").write_text("".join(
        f"{digest}  source/{rel}\n" for rel, digest in sorted(set(files.values()))))
    (target / "paths.tsv").write_text("".join(
        f"{k}\tsource/{v[0]}\n" for k, v in sorted(files.items())))
    (target / "source-map.lldb").write_text("".join(
        f'settings append target.source-map "{k}" "{v}"\n' for k, v in mapping.items()))
    print("Mach-O files", len(payload), "virtual source paths", len(files), flush=True)


def validate_debug_inventory(target, debug, app, identities):
    """Match every source path and UUID plist to the corresponding private payload."""
    mapping = debug_map(debug / "source")
    expected = "".join(f'settings append target.source-map "{k}" "{v}"\n' for k, v in mapping.items())
    require((target / "source-map.lldb").read_text() == expected, "Unexpected LLDB source map")
    metadata = set()
    for path, ident in identities.items():
        bundle = target / "symbols" / (str(path.relative_to(app)) + ".dSYM")
        plist = bundle / "Contents/Resources" / (ident + ".plist")
        with plist.open("rb") as f:
            contents = plistlib.load(f)
        require(contents == {"DBGSourcePathRemapping": mapping, "DBGVersion": "3"},
                f"Bad UUID source map {plist}")
        metadata.add(plist)
    actual = set((target / "symbols").rglob("Contents/Resources/*.plist"))
    require(metadata == actual, "Unindexed UUID source maps")
    entries = {}
    for pair in (target / "paths.tsv").read_text().splitlines():
        virtual, rel = pair.split("\t")
        require(virtual not in entries, f"Duplicate source {virtual}")
        for key, destination in mapping.items():
            if virtual.startswith(key + "/"):
                source = Path(destination).relative_to(debug) / Path(virtual).relative_to(key)
                require(str(source) == rel and ".." not in source.parts, f"Invalid mapping {virtual}")
                entries[virtual] = rel
                break
        else:
            raise SystemExit(f"Unexpected source prefix {virtual}")
    recorded = set()
    for line in (target / "sources.sha256").read_text().splitlines():
        digest, rel = line.split("  ", 1)
        require(rel.startswith("source/") and ".." not in Path(rel).parts and rel not in recorded,
                f"Invalid source manifest entry {rel}")
        file = target / rel
        require(file.resolve(strict=True) == file and file.is_file(), f"Unexpected path {file}")
        require(hashlib.sha256(file.read_bytes()).hexdigest() == digest, f"Source mismatch {rel}")
        recorded.add(rel)
    actual = {str(p.relative_to(target)) for p in (target / "source").rglob("*") if p.is_file()}
    require(actual == recorded == set(entries.values()), "Incomplete debug source index")
    generated = [p for p in recorded if p.startswith(("source/build/", "source/generated/"))]
    require(generated, "Missing generated debug sources")
    print("Verified", len(metadata), "UUID plists,", len(entries), "virtual paths,",
          len(recorded), "source files and", len(generated), "generated files", flush=True)


def check_build_paths(app, target, identities):
    """Reject private paths in native files, DWARF data, relocation maps and the rustc book."""
    import mmap
    import pwd
    private = {"/opt/daruma.org/rpm/build/", "/opt/homebrew/", "/private/tmp/dr",
               pwd.getpwuid(os.getuid()).pw_dir.rstrip("/") + "/", str(app) + "/", str(ROOT) + "/"}
    private.discard("/")
    forbidden = [os.fsencode(p) for p in sorted(private)]
    files = list(identities)
    for binary in identities:
        bundle = target / "symbols" / (str(binary.relative_to(app)) + ".dSYM")
        files.append(bundle / "Contents/Resources/DWARF" / binary.name)
    files.extend((target / "symbols").glob("**/Relocations/**/*.yml"))
    files.extend(p for p in (app / "share/doc/docs/html/rustc").rglob("*")
                 if p.is_file() and p.stat().st_size)
    files.extend((app / "lib/rustlib" / HOST / "lib").rglob("*.rlib"))
    total = 0
    for path in files:
        with path.open("rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as data:
            require(not any(data.find(p) >= 0 for p in forbidden), f"Private path in {path}")
            total += len(data)
    print("Verified build path isolation in", len(files), "files with", total, "bytes", flush=True)


def check_deployment(app):
    """Check all test sysroot members and the optional LLD branch before replacing artifacts."""
    require("MACOSX_DEPLOYMENT_TARGET" not in os.environ, "Host minimum leaked into test clients")
    require(os.environ.get("MACOSX_STD_DEPLOYMENT_TARGET") == "11.0", "Unexpected std target")
    require("." not in os.environ["TMPDIR"], "Cargo install diagnostics truncate dotted paths")
    libraries = Path("lib/rustlib") / HOST / "lib"

    def archives(base):
        files = sorted((base / libraries).glob("*.rlib"))
        keys = {p.stem.rsplit("-", 1)[0]: p for p in files}
        require(len(files) == len(keys), f"Duplicate archive names in {base}")
        return keys

    shipped = archives(app)
    built = archives(OUT / "stage2")
    require(len(shipped) == 27 and built.keys() == shipped.keys() | {
        "librustc_public", "librustc_public_bridge"
    }, "Missing test-only compiler libraries or unexpected standard library contents")
    members = sum(check_native_archive(f) for f in built.values())
    require(members == 428, f"Unexpected test sysroot object count {members}")
    case = OUT / "test/run-make/macos-deployment-target-warning"
    actual = case / "rmake_out/ld64.lld"
    expected = app / "lib/rustlib" / HOST / "bin/rust-lld"
    require(actual.is_symlink() and actual.samefile(expected), "Staged LLD branch was not exercised")
    transcript = (case / "macos-deployment-target-warning.err").read_text()
    warning = r"ld64\.lld: warning: .* has version 15\.5(?:\.0)?, which is newer than target minimum of 11\.0(?:\.0)?$"
    require(len(re.findall(warning, transcript, re.M)) == 1, "Missing original LLD warning")
    print("Verified 29 native test archives, 428 members and the staged LLD warning", flush=True)


def check_staged(root, application, prefix, debug):
    app = root / application.relative_to("/")
    verify_root(root, app)
    check_notices(app / "share/doc/rustc")
    check_vendor_notices(app / "share/doc/rustc/vendor-notices")
    compiler_book_files(app / "share/doc/docs/html/rustc")
    target = root / debug.relative_to("/")
    public = root / prefix.relative_to("/") / "bin"
    verify_providers(prefix)
    verify_cargo_loads(app / "bin/cargo", prefix)
    check_identity(app / "bin/rustc", "1.101.0", RUST_COMMIT, "23.1.8")
    check_identity(app / "bin/cargo", "1.101.0", CARGO_COMMIT)
    identities = {}
    for pair in (target / "uuids.tsv").read_text().splitlines():
        ident, path = pair.split("\t")
        identities[root / path.lstrip("/")] = ident
    found = set()
    used = set()
    for path in binaries(app):
        bundle = target / "symbols" / (str(path.relative_to(app)) + ".dSYM")
        require(uuid(path) == uuid(bundle) == identities[path], f"UUID mismatch {path}")
        relocation_record(bundle, application / path.relative_to(app))
        subprocess.run(["/usr/bin/codesign", "--verify", "--strict", path], check=True)
        used.update(linkage(path, app, prefix))
        found.add(path)
    require(set(identities) == found and used == DARUMA_LIBS, "Incomplete binary verification")
    validate_debug_inventory(target, debug, app, identities)
    check_build_paths(app, target, identities)
    for name in RUN + DEV:
        require((public / name).samefile(app / "bin" / name), f"Invalid link {name}")
    for path in (app / "bin", public):
        for command in ("rustc", "cargo", "rustdoc", "rustfmt", "rust-analyzer", "clippy-driver"):
            value = output(path / command, "--version")
            print(command, value, flush=True)
            if command in ("rustc", "cargo", "rustdoc"):
                require("1.101.0" in value, value)
        require(Path(output(path / "rustc", "--print", "sysroot")).samefile(app),
                f"Bad sysroot for {path}")
    libs = app / "lib/rustlib"
    for name in ("std", "core"):
        archives = list((libs / HOST / "lib").glob(f"lib{name}-*.rlib"))
        require(len(archives) == 1, f"Unexpected Rust {name} archives")
        commands = output("/usr/bin/otool", "-l", archives[0])
        require(set(re.findall(r"^\s+minos ([0-9.]+)$", commands, re.M)) == {"11.0"},
                f"Incorrect Darwin deployment target in {archives[0]}")
    require([p.name for p in libs.glob("*-apple-*")] == [HOST], "Unexpected Rust platform")
    require((libs / "src/rust/library/std/src/lib.rs").is_file(), "Missing Rust source")
    for tool in sorted(LLVM_TOOLS | {"rust-lld", "rust-objcopy"}):
        require((libs / HOST / "bin" / tool).is_file(), f"Missing {tool}")
    for runtime in ("asan", "lsan", "rtsan", "tsan"):
        require(len(list((libs / HOST / "lib").glob(f"*rt.{runtime}.dylib"))) == 1,
                f"Missing native sanitizer {runtime}")
    validate_linkers(libs / HOST / "bin")
    validate_lldb(app, target)
    consumer(app, public)
    validate_consumers(app, public)
    validate_backends(app, public)


def consumer(app, public):
    """Use the payload in a clean, offline project outside the bootstrap workspace."""
    with tempfile.TemporaryDirectory(dir="/private/tmp") as work:
        base = Path(work)
        env = {k: os.environ[k] for k in ("PATH", "LC_ALL", "TMPDIR", "SDKROOT")}
        env.update(HOME=work, CARGO_HOME=str(base / "cargo"), CARGO_NET_OFFLINE="true",
                   CARGO_BUILD_JOBS="4", RAYON_NUM_THREADS="4")
        # No project here inherits the source checkout or uses an external registry.
        (base / "src").mkdir()
        (base / "Cargo.toml").write_text(
            '[package]\nname = "daruma-check"\nversion = "0.1.0"\nedition = "2024"\n')
        (base / "src/main.rs").write_text(
            'fn square(n: u32) -> u32 { n * n }\n'
            'fn main() { println!("Daruma {}", square(9)); }\n'
            '#[test]\nfn correctness() { assert_eq!(square(9), 81); }\n')
        (base / "invalid.rs").write_text('fn main() { let _: u32 = "invalid"; }\n')
        for bindir in (app / "bin", public):
            env["PATH"] = str(bindir) + ":/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"

            def run(tool, *args):
                return output(bindir / tool, *args, cwd=base, env=env)

            run("rustc", "--edition=2024", "-O", "src/main.rs", "-o", "direct")
            require(output(base / "direct", env=env) == "Daruma 81", "Incorrect executable")
            err = subprocess.run([bindir / "rustc", "invalid.rs"], cwd=base, env=env,
                                 capture_output=True, text=True)
            require(err.returncode != 0 and "E0308" in err.stderr, "Missing Rust type error")
            run("cargo", "generate-lockfile", "--offline")
            run("cargo", "fmt")
            run("cargo", "fmt", "--check")
            run("cargo", "test", "--frozen", "--jobs", "4")
            run("cargo", "clippy", "--frozen", "--all-targets", "--", "-D", "warnings")
            run("cargo", "doc", "--frozen", "--no-deps")
            exe = base / "target/debug/daruma-check"
            require(run("cargo", "run", "--frozen", "--quiet") == "Daruma 81", "Cargo run failed")
            require(output("/usr/bin/lipo", "-archs", exe) == "arm64", "Foreign executable")
            print("Passed direct, negative, Cargo offline and developer checks", bindir, flush=True)



def validate_linkers(tools):
    wrappers = tools / "gcc-ld"
    for name in ("ld.lld", "ld64.lld", "lld-link", "wasm-ld"):
        version = output(wrappers / name, "--version", stderr=subprocess.STDOUT)
        require("LLD" in version, f"Bad linker version {name} {version}")
        print(name, version, flush=True)
    sdk = os.environ["SDKROOT"]
    version = output("/usr/bin/xcrun", "--sdk", "macosx", "--show-sdk-version")
    with tempfile.TemporaryDirectory() as work:
        source = Path(work) / "native.c"
        source.write_text("int main(void) {return 6 * 7 != 42;}\n")
        obj = source.with_suffix(".o")
        subprocess.run(["/usr/bin/clang", "-isysroot", sdk, "-mmacosx-version-min=27.0",
                        "-arch", "arm64", "-c", source, "-o", obj], check=True)
        for link in ([tools / "rust-lld", "-flavor", "darwin"], [wrappers / "ld64.lld"]):
            exe = Path(work) / Path(link[0]).name
            subprocess.run([*link, "-arch", "arm64", "-platform_version", "macos", "27.0",
                            version, "-syslibroot", sdk, obj, "-lSystem", "-o", exe], check=True)
            require(output("/usr/bin/lipo", "-archs", exe) == "arm64", f"Bad output {exe}")
            subprocess.run([exe], check=True)
            print("Linked and ran native Mach-O with", link[0], flush=True)



def check_driver_line(binary, dwarf, relative, line):
    # A name-only lookup cannot distinguish IR and SandboxIR files with the same basename.
    symbol = b" __ZNK4llvm10BasicBlock10getContextEv"
    with subprocess.Popen(["/usr/bin/nm", "-anU", binary], stdout=subprocess.PIPE) as nm:
        addresses = [int(s.split()[0], 16) for s in nm.stdout if s.rstrip().endswith(symbol)]
        require(nm.wait() == 0 and len(addresses) == 1, "Missing LLVM BasicBlock definition")
    record = output("/usr/bin/dwarfdump", "--lookup=" + hex(addresses[0]), dwarf)
    require("/" + relative in record and
            re.search(r"DW_AT_call_line\s+\(" + str(line) + r"\)", record),
            "Compiler dSYM does not resolve the LLVM function to its original IR source")
    print("Verified LLVM BasicBlock address", hex(addresses[0]), relative, line, flush=True)


def image_and_source(app, target, binary, relative, function, marker):
    """Locate a real line in each matching dSYM and show its packaged source."""
    bundle = target / "symbols" / (str(binary.relative_to(app)) + ".dSYM")
    dwarf = bundle / "Contents/Resources/DWARF" / binary.name
    uuid_file = bundle / "Contents/Resources" / (uuid(binary) + ".plist")
    with uuid_file.open("rb") as f:
        meta = plistlib.load(f)
    require(meta["DBGVersion"] == "3" and meta["DBGSourcePathRemapping"], "Missing LLDB map")
    private = target / "source"
    source = private / relative
    line = next(i for i, t in enumerate(source.read_text().splitlines(), 1)
                if t.strip() == marker)
    mapping = debug_map(private)
    # Apple LLDB applies the UUID plist before the target source map.
    declared = meta["DBGSourcePathRemapping"]
    for virtual, local in tuple(mapping.items()):
        mapping[declared[virtual]] = local
    args = ["/usr/bin/lldb", "--no-lldbinit", "--batch",
            "-o", f'target create --no-dependents "{binary}"',
            "-o", f'target symbols add "{dwarf}"',
            "-o", "settings clear target.source-map"]
    for virtual, local in mapping.items():
        if not Path(local).is_dir():
            continue
        args += ["-o", f'settings append target.source-map "{virtual}" "{local}"']
    if function:
        query = f'image lookup -vn "{function}"'
        requested = source.name
    else:
        check_driver_line(binary, dwarf, relative, line)
        requested = Path(declared["/rustc/llvm"]) / relative
        query = f'image dump line-table "{requested}"'
    args += ["-o", "settings show target.source-map", "-o", query,
             "-o", f'source list -f "{requested}" -l {line}']
    response = subprocess.run(args, text=True, capture_output=True)
    lines = response.stdout.splitlines()
    if function:
        print(response.stdout, response.stderr, flush=True)
        located = any("LineEntry:" in s and "/" + relative + ":" in s for s in lines)
    else:
        located = any(s.startswith(f"Line table for {requested} in ") for s in lines)
        for text in lines:
            if text.startswith("Line table for ") or marker in text or f"/{relative}:{line}:" in text:
                print(text, flush=True)
        if response.stderr:
            print(response.stderr, file=sys.stderr, flush=True)
    require(response.returncode == 0 and marker in response.stdout and located,
            f"LLDB could not locate the compiled line and display {relative} in {binary.name}")


def validate_lldb(app, target):
    image_and_source(app, target, app / "bin/rustc", "compiler/rustc/src/main.rs",
                     "rustc_main::main", "rustc_driver::main()")
    image_and_source(app, target, app / "lib/rustlib" / HOST / "bin/rust-lld",
                     f"build/{HOST}/lld/build/tools/lld/lld-driver.cpp",
                     "main", "return lld_main(argc, argv, {argv[0], nullptr, false});")
    drivers = list((app / "lib").glob("librustc_driver-*.dylib"))
    require(len(drivers) == 1, "Missing or ambiguous compiler driver")
    image_and_source(app, target, drivers[0], "src/llvm-project/llvm/lib/IR/BasicBlock.cpp",
                     None, "return getType()->getContext();")


def validate_backends(app, public):
    """Emit temporary objects only. Never link or run a non-native target."""
    tools = app / "lib/rustlib" / HOST / "bin"
    rustlib = app / "lib/rustlib"
    targets = sorted(p.name for p in rustlib.iterdir() if (p / "lib").is_dir())
    require(targets == [HOST], f"Unexpected Rust target libraries {targets}")
    with tempfile.TemporaryDirectory(dir="/private/tmp") as tmp:
        base = Path(tmp)
        env = dict(HOME=tmp, TMPDIR=tmp, LC_ALL="C", SDKROOT=os.environ["SDKROOT"],
                   PATH=str(public) + ":/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin")
        source = base / "probe.ll"
        source.write_text("define i32 @daruma_answer() {\n  ret i32 42\n}\n")
        for triple, arch, magic in (
                (HOST, "aarch64", b"\xcf\xfa\xed\xfe\x0c\x00\x00\x01"),
                ("x86_64-apple-darwin", "x86_64", b"\xcf\xfa\xed\xfe\x07\x00\x00\x01"),
                ("wasm32-unknown-unknown", "wasm32", b"\x00asm\x01\x00\x00\x00")):
            cpus = output(public / "rustc", "--target", triple, "--print", "target-cpus",
                          env=env, cwd=base)
            require("Available CPUs" in cpus, f"Rust backend unavailable for {triple}")
            obj = base / (triple + ".o")
            output(tools / "llc", "-mtriple=" + triple, "-filetype=obj", source, "-o", obj,
                   env=env, cwd=base)
            with obj.open("rb") as stream:
                require(stream.read(8) == magic, f"Unexpected object header for {triple}")
            header = output(tools / "llvm-readobj", "--file-headers", obj, env=env, cwd=base)
            require("Arch: " + arch in header, f"Incorrect target in {header}")
            names = output(tools / "llvm-nm", obj, env=env, cwd=base)
            require("daruma_answer" in names, f"Missing emitted symbol for {triple}")
            print("Verified Rust backend and temporary LLVM object", triple, flush=True)


def validate_consumers(app, public):
    """Run a local procedural macro, rustdoc, debugger and LLVM coverage tools."""
    tools = app / "lib/rustlib" / HOST / "bin"
    with tempfile.TemporaryDirectory(dir="/private/tmp") as tmp:
        base = Path(tmp)
        env = {k: os.environ[k] for k in ("LC_ALL", "SDKROOT")}
        env.update(HOME=tmp, TMPDIR=tmp, CARGO_HOME=str(base / "cargo"), CARGO_NET_OFFLINE="true",
                   CARGO_BUILD_JOBS="4", RAYON_NUM_THREADS="4", PYTHONDONTWRITEBYTECODE="1",
                   PATH=str(public) + ":/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin")

        def run(*cmd, **kw):
            return output(*cmd, cwd=base, env=env, **kw)

        compiler = public / "rustc"
        require(run(compiler, "--print", "host-tuple") == HOST, "Rust host mismatch")
        minimum = run(compiler, "--print", "deployment-target")
        require(minimum == "MACOSX_DEPLOYMENT_TARGET=11.0", f"Unexpected Rust target {minimum}")
        provider = run(public / "cargo", "-vV")
        print(provider, flush=True)
        check_cargo_metadata(provider, run("/usr/local/bin/pkg-config", "--modversion", "libcurl"))
        # No network access or registry is required for this procedural macro.
        macro = base / "identity.rs"
        macro.write_text("extern crate proc_macro;\n"
                         "#[proc_macro]\n"
                         "pub fn identity(input: proc_macro::TokenStream) -> proc_macro::TokenStream { input }\n")
        dylib = base / "libidentity.dylib"
        run(compiler, "--edition=2024", "--crate-type=proc-macro", macro, "-o", dylib)
        require(run("/usr/bin/lipo", "-archs", dylib) == "arm64", "Wrong macro architecture")
        source = base / "example.rs"
        source.write_text("use identity::identity;\n"
                          "fn main() { let n = identity!(42); println!(\"Answer {n}\"); }\n")
        binary = base / "example"
        run(compiler, "--edition=2024", "--extern", f"identity={dylib}", "-Cinstrument-coverage",
            "-Cdebuginfo=1", "-Csplit-debuginfo=packed", source, "-o", binary)
        require(uuid(binary) == uuid(base / "example.dSYM"), "Consumer dSYM UUID mismatch")
        raw, merged = base / "run.profraw", base / "run.profdata"
        env["LLVM_PROFILE_FILE"] = str(raw)
        require(run(binary) == "Answer 42" and raw.is_file(), "Missing instrumentation profile")
        del env["LLVM_PROFILE_FILE"]
        run(tools / "llvm-profdata", "merge", "-sparse", raw, "-o", merged)
        coverage = json.loads(run(tools / "llvm-cov", "export", binary, "-summary-only",
                                  "-instr-profile=" + str(merged)))
        files = coverage["data"][0]["files"]
        observed = [f for f in files if Path(f["filename"]).name == "example.rs"]
        require(observed and observed[0]["summary"]["functions"]["covered"] >= 1,
                f"Missing coverage for {source}")
        header = run(tools / "llvm-objdump", "--macho", "--private-header", binary).lower()
        info = run(tools / "llvm-readobj", "--file-headers", binary).lower()
        require("arm64" in header and ("aarch64" in info or "arm64" in info),
                "Could not read consumer Mach-O")
        doc = base / "lib.rs"
        doc.write_text("/// ```\n/// assert_eq!(6 * 7, 42);\n/// ```\npub fn answer() -> u32 { 42 }\n")
        docs = run(public / "rustdoc", "--edition=2024", "--test", doc)
        require("1 passed" in docs and "0 failed" in docs, "Rustdoc example failed")
        debugger = run(public / "rust-lldb", "--no-lldbinit", "--batch",
                       "-o", f'target create --no-dependents "{binary}"',
                       "-o", "image lookup -n example::main",
                       "-o", "source list -f example.rs -l 2", stderr=subprocess.STDOUT)
        require("example::main at example.rs" in debugger and "identity!(42)" in debugger
                and "Traceback" not in debugger and "error:" not in debugger, debugger)
        print("Verified proc macro, coverage, LLVM readers, doctest and rust-lldb", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "archive":
        apple_archive(sys.argv[2:])
        sys.exit(0)
    commands = {"llvm": llvm_checks, "sources": verify_inputs, "configuration": check_build,
                "stage": stage, "check": check_staged, "deployment": check_deployment, "verify-release": check_signed_source}
    commands[sys.argv[1]](*map(Path, sys.argv[2:]))
