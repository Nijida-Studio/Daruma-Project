<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — depot_tools

[Work task #628](https://github.com/Nijida-Studio/Daruma-Project/issues/628)

## Source patches

- [Python 3.15 portability patch](depot_tools-python315.patch): gclient.py now uses whole path components rather than deprecated textual commonprefix, transforms paths actually inside the root into root-relative hook paths, and retains out-of-root or different-drive absolute paths rather than stripping an unrelated partial prefix. gclient_utils.py and git_common.py replace deprecated notifyAll with the equivalent notify_all. CPython 3.15 recommends commonpath; no current upstream depot_tools patch found for this remaining case. No deprecation warning suppression or test assertion weakening. Original Git integration 44/44 passes after patch. Candidate upstream proposal, not submitted. SHA-256 8aaba8368ac643f3aa302de83f51b8bb16aa7969e2f1daf4aebbfbde5ca49014.

 - [No-bootstrap product policy](depot_tools-no-bootstrap.patch): gsutil explicitly refuses to bootstrap itself when launched via Daruma checkout tools; a separately managed authenticated provider or pre-staged pinned input is required. Existing explicit managed installations are not changed. SHA-256 0959506edea39759814a8fa7a89dc54bd8943c0bad45ee61a59cbf91d763e13b. Actual extracted package has no CIPD companion. No upstream submission.

## Daruma packaging and test harness

- Native launcher explicitly uses Daruma Python, avoids unowned system Python path, disables upstream self-update and telemetry, uses documented manual Python bypass only for child wrappers. No installed global Python wheel changes, build-time bootstrap or Git global configuration changes.
- Runtime files explicit, selected upstream root Python modules and private support directory file sets, no agent tooling or test cache. Vendored colorama BSD-3-Clause, schema MIT and repo Apache-2.0 license texts retained separately.
- Upstream pure Python test-only dependency parameterized exact wheel from official lock separately authenticated. Original local repository and fake-CIPD test suites run without network dependency downloads. Actual Chromium build/GUI acceptance must be validated separately.
