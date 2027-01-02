<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — depot_tools

[Work task #627](https://github.com/Nijida-Studio/Daruma-Project/issues/627)

## Release index

| Upstream snapshot | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 2026.12.30 | 1 | Signed and installed; native Git checkout verified | [#625](https://github.com/Nijida-Studio/Daruma-Project/issues/625) |

## Source provenance

- Official snapshot [5155865cca5e79641f6f1c731279a428e2aa1b63](https://chromium.googlesource.com/chromium/tools/depot_tools/+/5155865cca5e79641f6f1c731279a428e2aa1b63), 30 December 2026. Immutable archive SHA-256 33f8f0159c7dd7a0445ab0cddc11c351b968a6b7c49f9ec437e217a190dfeb75; independent Git tree reconstruction matches official 057f88b518bfb473bd59a3e678dfe5740be46345.
- Chromium 152.0.7977.42 pins an older embedded checkout 38c391feba5fb96812f9028da12413ffc39df394; that authentic original archive is SHA-256 2667fea8fa42e4e5f5fc5a4821279487d118d1ab0ca7ec6a2cf53c05dbc6d6e9 and Git tree 90aa1aa5a5b7eb178be7463955afac6fb3ee8eb9. Native original fetch fails removed distutils; gclient needs legacy httplib2. Newer external snapshot includes upstream [fed8b43f48c4f4c2ac0c34aafbf0ec07a4e600cb](https://chromium.googlesource.com/chromium/tools/depot_tools/+/fed8b43f48c4f4c2ac0c34aafbf0ec07a4e600cb) and subsequent compatibility fixes; external launcher snapshot is deliberately distinct from the embedded Chromium source pin. No change to Chromium source yet.
- Test-only parameterized 0.8.1 wheel authenticated by official snapshot vpython.toml.uv.lock SHA-256 9cbb0b69a03e8695d68b3399a8a5825200976536fe1cb79db60ed6a4c8c9efe9, unpacked in private test directory, not installed or shipped in runtime package.

## Release records

### 2026.12.30-1

2027-01-02 — Native Daruma Python 3.15.3 and Apple Git 2.54.0. Seven original independent unit suites passed (230 run, three upstream skips), 509 core Gclient tests passed, 95 original SCM tests (one skip) passed, two four-test local checkout suites passed. Original Git integration suite 44 runs initially had six failures due additional Python 3.15 stderr deprecation diagnostics; after source portability patch original 44 all passed unchanged. Five original fake-CIPD local checkout tests passed, not real CIPD transfer. No implicit virtual Python bootstrap, updater, telemetry, browser downloads, global Git config alteration or Chromium checkout. Normal DBS succeeded: 14 original test files, 894 tests discovered, 890 passed and 4 upstream skips, no failures. Three original fake-GCS tests also passed. Actual staged gclient/fetch help and explicit gsutil bootstrap rejection passed. Independent extracted RPM verifies 197 private source payload files byte-identical to patched authenticated source and a genuine loopback-only pinned Git checkout exact revision and fixture file; 221 total RPM paths. No actual CIPD companion shipped. Local build-key signature and five digests verified against the installed RPM trust database; ordinary dry-run and installation succeeded. Installed gclient/fetch help and RPM file ownership passed; rpm -V and rpmdb --verifydb passed.

- Canonical and copied SPEC SHA-256: 3419fbb637e6b8106ac42a13947cace84fd74f9a958130612722f20f8bc223a8
- Binary RPM pre-sign SHA-256: 6a9af21d823e5cbc5023bc7a9ce041e4b8df3d5ed69d258bd696a8ef295790af
- Source RPM pre-sign SHA-256: 15c99b831c64a037c66cb4d25d2456279da28ae83d49bec7bdbe11c4ec15482e

Five payload/header digests of each RPM pass.

- Binary RPM signed SHA-256: 9fbc3e12b625115b49dbb2d39eca9ad61df241bd60d37791f3942abae8c07922
