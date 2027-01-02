<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — augeas

[Work task #546](https://github.com/Nijida-Studio/Daruma-Project/issues/546)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| 1.15.0 | 1 | Historical drm-augeas, failed gnulib check | [Work task #374](https://github.com/Nijida-Studio/Daruma-Project/issues/374) |
| 1.15.0 | 2 | Private portability check only | [Work task #374](https://github.com/Nijida-Studio/Daruma-Project/issues/374) |
| 1.15.0 | 3 | Private native dependency and API check only | [Work task #374](https://github.com/Nijida-Studio/Daruma-Project/issues/374) |
| 1.15.0 | 4 | Signed and installed locally | [Work task #544](https://github.com/Nijida-Studio/Daruma-Project/issues/544) |

## Source provenance

[Official tarball](https://github.com/hercules-team/augeas/releases/download/release-1.15.0/augeas-1.15.0.tar.gz) from [release-1.15.0](https://github.com/hercules-team/augeas/releases/tag/release-1.15.0). GitHub reported annotated tag 0d449f46472648649d5ef0d73265a39565372db5 verified, targeting fe8af55366b67c6795bb86ba97dbdefda09593a6. Source matched the published digest. Detached signature not independently checked.

SHA-256: `95b2b5c4c10c964024c694d6349024e8033dcfa1aaba88884ea09394908d30ff`

The R4 SPEC was an uncommitted local file. Its DBS snapshot, SRPM copy and [canonical SPEC](augeas.spec) match byte for byte. [Package Epic #535](https://github.com/Nijida-Studio/Daruma-Project/issues/535) · [Documentation item #543](https://github.com/Nijida-Studio/Daruma-Project/issues/543) · [SPEC and build #544](https://github.com/Nijida-Studio/Daruma-Project/issues/544)

SPEC SHA-256: `a21e6ed5af83c7960adac9b711daa40725a3b5b05fc732c95c0949da6d7b27cb`

## Release records

### 1.15.0-1

The historical drm-augeas build stopped twice at the bundled gnulib locale test. The separately run Augeas suite passed with four platform skips. No accepted binary RPM.

### 1.15.0-2

2027-01-02. The [gnulib backport](patches.md) cleared the original failure. Both suites passed with 149 and 260 passes respectively. Inspection identified the need for an explicit GCC runtime dependency and Daruma libxml2 header selection in the API check.

### 1.15.0-3

2027-01-02. Private drm-augeas build with the GCC runtime dependency, pkg-config compiler flags and an additional static API test. Superseded by release 4. No installation or publication.

### 1.15.0-4

2027-01-02. Sallah, Daruma GCC 16.2.0-7, RPM 6.1.1. DBS built six native packages plus one source RPM. The main package retains the tools. Development files, static archives, symbols, sources and documentation are separate. No translation catalogs were present. The old names are scoped to the corresponding main, devel and debug packages with strictly older versions obsoleted.

Unmodified gnulib tests passed 149 with 14 Windows skips, including a pass for test-nl_langinfo-mt. Augeas passed 260 with four Linux skips. Both reported zero failures and errors. The extracted payload passed shared and static C API and augtool checks. All seven Mach-O UUIDs matched the dSYM bundles. No overlap between binary manifests or with installed RPM paths. All five unsigned header and payload digests per artifact passed. At build completion, signing and installation were pending; see the verified local installation record below.

#### Artifact checksums

- **`augeas-1.15.0-4.aarch64.rpm`**

  SHA-256: `aec692e7c57eba43dad9b451dc1dbfa3d8e90b9adfad27d22728aa8f327f7600`

- **`augeas-debug-1.15.0-4.aarch64.rpm`**

  SHA-256: `78d973519165b8626a092cf69c774d6d7e23b30a2a98fa8e52a76054333cc7e1`

- **`augeas-debugsrc-1.15.0-4.aarch64.rpm`**

  SHA-256: `ec53b77176c2735fb9cee80387e75098e9874bc347cde2e7747029ce0823fad9`

- **`augeas-devel-1.15.0-4.aarch64.rpm`**

  SHA-256: `ca3626fc289e446b62e64bc082ba6792e311414826345a876a1bca8e65b4a7e4`

- **`augeas-doc-1.15.0-4.aarch64.rpm`**

  SHA-256: `7996a7c987585cc901268bbce41e9731401eda3fdb7e6d5ffa58f37b009585a2`

- **`augeas-static-devel-1.15.0-4.aarch64.rpm`**

  SHA-256: `81b0ddb22d27c3b65e300741cafd54afdd72bb033cccde0ac52ce75abfd28b51`

- **`augeas-1.15.0-4.src.rpm`**

  SHA-256: `a8e4513e15f12b53a9c8c5a13924597dd649e74a50a53b38e0eebd6ccb7a7ec1`

#### Local installation — 2027-01-02

All six binary RPMs signed with the local Daruma build key, fingerprint `3F803D27AC0044D69DE9081DBE712D95F2DC3C52`. Normal trusted-key OpenPGP and all five digest checks passed, as did the RPM transaction test and installation. Installed RPM verification and database verification passed. Inventory added exactly the six expected packages; no earlier RPM was replaced.

Installed pkgconf version 1.15.0, augtool, both shared and static C API consumers and a private Hosts lens fixture passed. The previous drm- SPEC is historical; the unprefixed SPEC is canonical.

Signed binary checksums:

- **`augeas-1.15.0-4.aarch64.rpm`**

  SHA-256: `0e7c546018debc1ae935210786c1726cb816173ab62458c45131b4de52f38501`

- **`augeas-debug-1.15.0-4.aarch64.rpm`**

  SHA-256: `53360fb5f2c5e9864c9baaeb87ffa7de8cd62e3e97a422cf7935abeb64bf78b7`

- **`augeas-debugsrc-1.15.0-4.aarch64.rpm`**

  SHA-256: `afaff6ae4198c6c5d31d69490cec7648ba64680814296cf491318c2fde4b5fdc`

- **`augeas-devel-1.15.0-4.aarch64.rpm`**

  SHA-256: `ade762c69edb7c76b4cde1fac1bf670f7079f1b1f7f80260e9dc3c1083e16552`

- **`augeas-doc-1.15.0-4.aarch64.rpm`**

  SHA-256: `f58b45fa91870c00fa17a6f34a7c8646d82310c33b293877e5ac9368084ec790`

- **`augeas-static-devel-1.15.0-4.aarch64.rpm`**

  SHA-256: `0d1fd988002eb6a217df027dce7840e9a0da3daec233a21133a7a45e0da60262`
