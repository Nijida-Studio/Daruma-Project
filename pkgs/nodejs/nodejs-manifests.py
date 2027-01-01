# Daruma — a Nijida Studio project
# SPDX-License-Identifier: Apache-2.0
# Node.js Stage 6 #530. Only copy source files actually named by the dSYM.
import os
from pathlib import Path
import shutil
import subprocess
import sys

root, prefix, debug = map(Path, sys.argv[1:])
app = root / prefix.relative_to('/')
bundle = root / debug.relative_to('/') / 'symbols/node.dSYM'
npm = app / 'lib/node_modules/npm'
sources = root / debug.relative_to('/') / 'source'
base = Path.cwd()
dump = subprocess.check_output([
    '/opt/daruma.opt/llvm21/bin/llvm-dwarfdump', '--show-sources', bundle
], text=True)
paths = set()
for line in dump.splitlines():
    p = Path(os.path.normpath(line))
    if not p.is_relative_to(debug / 'source'):
        continue
    rel = p.relative_to(debug / 'source')
    src = base / rel
    if not src.is_file() or not src.resolve().is_relative_to(base):
        raise SystemExit(f'Unresolved local DWARF source {rel}')
    paths.add(rel)
if Path('src/node_http2.cc') not in paths or Path('src/node.cc') not in paths:
    raise SystemExit('Missing mapped Node compilation units')
for rel in sorted(paths):
    dest = sources / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(base / rel, dest)
    dest.chmod(0o644)

# The bundled npm help uses its own documentation and man pages.
# Exclude only the reviewed upstream CI/release files and empty npm config.
for rel in ('.npmrc', 'node_modules/qrcode-terminal/.travis.yml',
            'node_modules/node-gyp/.release-please-manifest.json',
            'node_modules/node-gyp/gyp/.release-please-manifest.json'):
    entry = npm / rel
    if entry.is_symlink() or (rel == '.npmrc' and entry.stat().st_size):
        raise SystemExit(f'Unexpected npm metadata {rel}')
    entry.unlink()

def manifest(name, tree, count=None):
    rows = []
    files = 0
    for p in (tree, *sorted(tree.rglob('*'))):
        path = '/' + p.relative_to(root).as_posix()
        if (p.is_symlink() or p.name.startswith('.') or
                any(c in path for c in '%*?[]"\\\n\r') or
                p.suffix in {'.pyc', '.log', '.tmp', '.o', '.a'}):
            raise SystemExit(f'Unexpected package entry {path}')
        if p.is_file():
            if name == 'devel' and p.suffix not in {'.h', '.gypi'}:
                raise SystemExit(path)
            files += 1
            rows.append(f'"{path}"')
        elif p.is_dir():
            rows.append(f'%dir "{path}"')
        else:
            raise SystemExit(path)
    if not files or (count is not None and files != count):
        raise SystemExit(f'Review {name} file count {files}')
    Path(name + '.files').write_text('\n'.join(rows) + '\n')
    print(f'{name}: {files} files, {len(rows)} entries')

manifest('npm', app / 'lib', 1923)
manifest('devel', app / 'include', 122)
manifest('debugsrc', sources)

