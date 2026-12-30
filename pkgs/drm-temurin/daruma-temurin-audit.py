#!/opt/daruma.opt/python/bin/python3
# SPDX-License-Identifier: Apache-2.0
"""Verify the official Temurin bundle without altering any of its files."""
import hashlib
import pathlib
import stat
import sys
import tarfile

archive, bundle, archive_root = sys.argv[1:]
bundle = pathlib.Path(bundle)

def digest(stream):
    h = hashlib.sha256()
    for data in iter(lambda: stream.read(1024 * 1024), b""):
        h.update(data)
    return h.hexdigest()

expected = {}
with tarfile.open(archive, "r:gz") as source:
    for member in source:
        path = pathlib.PurePosixPath(member.name)
        assert not path.is_absolute() and ".." not in path.parts, member.name
        assert path.parts[0] == archive_root, member.name
        name = str(pathlib.PurePosixPath(*path.parts[1:]))
        assert name not in expected, name
        assert member.isdir() or member.isfile(), member.name
        assert not member.pax_headers, member.name
        if member.isfile():
            with source.extractfile(member) as f:
                expected[name] = ("file", member.mode, member.size, digest(f))
        else:
            expected[name] = ("dir", member.mode, 0, "")

actual = {}
for path in [bundle, *bundle.rglob("*")]:
    rel = str(path.relative_to(bundle))
    details = path.lstat()
    mode = stat.S_IMODE(details.st_mode)
    if stat.S_ISDIR(details.st_mode):
        actual[rel] = ("dir", mode, 0, "")
    elif stat.S_ISREG(details.st_mode):
        with path.open("rb") as f:
            actual[rel] = ("file", mode, details.st_size, digest(f))
    else:
        raise AssertionError(f"Unexpected file type: {rel}")

if expected != actual:
    for rel in sorted(set(expected) | set(actual)):
        if expected.get(rel) != actual.get(rel):
            print(rel, expected.get(rel), actual.get(rel), file=sys.stderr)
    raise SystemExit(1)
files = sum(v[0] == "file" for v in expected.values())
dirs = len(expected) - files
print(f"Unchanged full Temurin archive: {files} regular files and {dirs} directories; exact names, modes, sizes, and SHA-256 match.")
assert files == 403 and dirs == 90
