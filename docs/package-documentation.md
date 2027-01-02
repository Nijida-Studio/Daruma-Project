<p align="right"><a href="../pkgs/README.md">Package database ↑</a></p>

# Daruma package documentation

[Package catalog Epic #232](https://github.com/Nijida-Studio/Daruma-Project/issues/232) · [Documentation Item #414](https://github.com/Nijida-Studio/Daruma-Project/issues/414) · [Work task #416](https://github.com/Nijida-Studio/Daruma-Project/issues/416)

This is the common presentation standard for every Daruma source package, regardless of software size, upstream, or number of binary subpackages. The two initial examples are [scdoc](../pkgs/scdoc/README.md) and [popt](../pkgs/popt/README.md). Apply the same structure as each SPEC is migrated; do not rewrite historical bootstrap records merely to make them match. Format changes never alter a package's build or test semantics.

## Package identity

One package identity is one upstream-named source SPEC directory, not every binary RPM, version, or release. The root package title is its exact package name, without extra marketing or language text. The upstream URL, license, environment, permanent package Epic and README Work Task appear on one metadata line in that order. The words **Package identity** link to this section once the documentation is in place.

Environment is a membership classification, not a feature category, RPM architecture, or list of package-specific dependencies.

- **Base System:** packages in the common working base system.
- **Build Base System:** packages in the minimal common build base, including only genuinely needed runtime and development components of the dependency closure. Keep unrelated subpackages and optional test providers out.
- **Other:** packages outside the bases, installed on demand, including optional applications and package-specific build or test providers.

Specify both base memberships when actually supported. Do not infer direct membership from the existence of optional subpackages. Where membership is not yet decided, mark it pending instead of guessing. The SPEC and actual dependency closure remain authoritative. Do not add a separate per-package `environment.md` or maintain a manual architecture field: Daruma targets Apple Silicon exclusively. The detailed purpose categories for the website are governed separately by #232.

## Files and navigation

For each source package directory `pkgs/<name>/`:

| File | Purpose |
| --- | --- |
| `README.md` | One stable package description in English, German and Japanese; current package status and consistent navigation. |
| `<name>.spec` | Authoritative source package metadata, build recipe, dependencies, tests, package ownership and release. |
| `releases.md` | Append-only release and build history, provenance, verification, artifact checksums and installation/publication status. |
| `patches.md` | Source patch history and Daruma packaging/test-harness adaptations, including explicit absence of source patches. |
| `knownerrors-<version>-<release>.md` | Known errors, corrected behavior and evidence for the exact Daruma release, with acceptance limits distinguished from defects. Create a record for the catalogued release even if no defects were established. |

These are the only Markdown filenames allowed in a catalogued package directory; historical version-specific known-error records may accumulate. Every package always includes the README, releases and patches files, and a known-error record for its catalogued release, even if no defects are known. Additional package-wide guidance belongs in the shared project documentation, not another package Markdown file. Actual patches and supporting source assets belong alongside the SPEC. The source RPM is not a debug/source subpackage. There is no separate per-language README, no `environment.md`, and no duplicate per-subpackage catalog.

### README.md

Use this exact section order and common navigation markup. Substitute real values, links and accurate release status; do not leave placeholders in a package record.

```markdown
<p align="right"><a href="../README.md">Package database ↑</a></p>

# <name>

**[Package identity](../../docs/package-documentation.md#package-identity):** `<name>` · [upstream](<url>) · <license> · **Environment:** <classification>. [Package Epic #N](<issue-url>) · [Work task #N](<issue-url>).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="<name>.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
    <tr><td><a href="releases.md">Release history</a></td><td><a href="#deutsch">Deutsch</a></td></tr>
    <tr><td><a href="patches.md">Patches</a></td><td><a href="#日本語">日本語</a></td></tr>
    <tr>
      <td><a href="#known-errors">Known errors /<br>Acceptance limits</a></td>
      <td><a href="#package-status">Package status /<br>Paketstatus /<br>パッケージの状態</a></td>
    </tr>
  </tbody>
</table>

<br clear="all">

## English

<Description, use, notable features, package/subpackage contents.>

## Deutsch

<Equivalent German description.>

## 日本語

<Equivalent Japanese description.>

## Package status

**English:** <Verified current build, signing, installation, acceptance and publication status.>

**Deutsch:** <Equivalent status.>

**日本語:** <Equivalent status.>

## Known errors

- **<YYYY-MM-DD> · [<version>-<release>](knownerrors-<version>-<release>.md)** — <short verified status or known issue summary>
```

The README is the durable, version-independent package description. Update it only as necessary to reflect real changes in purpose, features, package identity or verified current status; prefer concise additions over rewriting stable content. Keep detailed release-by-release changes in releases.md; append only a short linked record to the Known errors log at the bottom of the README as new release-specific files are added. All languages convey the same facts. Provide a short practical example where helpful. Do not invent a CLI for a library. Put detailed history, provenance, known issues and patch rationale in the linked records, not three times in the README. No repeated menu at the bottom. The stable section anchors and stacked multilingual link labels are deliberate.

All three linked Markdown document types begin with the same right-aligned return link to the package README, followed by their standard title and Work Task link.

### releases.md

Use fixed order:

```markdown
<p align="right"><a href="README.md">Package README ↑</a></p>

# Release history — <name>

[Work task #N](<issue-url>)

## Release index

| Upstream version | Daruma release | Status | Work |
| --- | ---: | --- | --- |
| <version> | <release> | <short status> | <linked work> |

## Source provenance

- Source URL, upstream tag/commit and authentication evidence.
- Original source SHA-256 on its own line.
- Exact built SPEC commit and SHA-256; distinguish documentation-only changes.

## Release records

### <version>-<release>

Describe changes, original test results, supplemental native verification and current build/installation/publication status. Append separate dated build and acceptance entries if a release is rebuilt; do not confuse or mix artifact sets.

#### Artifact checksums

- **`<artifact-filename>.rpm`**

  SHA-256: `<64 hexadecimal digits>`
```

Maintain historical releases and append current evidence. Keep checksum rows as definition-style lists, not wide tables. Date format YYYY-MM-DD. A successful local build, signing, actual installation, clean-guest integration and public release are different states; report only what is verified. Record actual metadata and provenance; do not invent signatures or downgrade an observed test failure to a pass.

### patches.md

Use this sequence even for packages with no source patches:

```markdown
<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — <name>

[Work task #N](<issue-url>)

## Source patches

### Patch0 — <short purpose>

[<patch filename>](<relative path>)

- **Symptom:** <observed behavior>
- **Root cause:** <verified cause or explicitly unresolved>
- **Correction:** <precise effect>
- **Affected:** <versions/releases; FP/PB/UB if verified>
- **Ownership and upstream status:** <house patch / upstream candidate / accepted, evidence and links>
- **Verification:** <original tests and supplemental checks>
- **Retest/removal condition:** <when to revisit>

SHA-256: `<64 hexadecimal digits>`

## Daruma packaging and test harness

<Separate entries for packaging helpers, configuration choices and any external acceptance harness.>
```

Use one section per patch; keep ordinal and path in sync with the SPEC. Use “None” if there are no source patches. Put the exact SHA-256 last in each patch or helper record. FP = established firm/product policy, PB = established platform peculiarity, UB = established upstream bug; do not assign a type without evidence. A house patch is not an upstream submission, and upstream candidate is not upstream acceptance. Do not silently hide original failures, relax signature verification or weaken tests.

### `knownerrors-<version>-<release>.md`

Use the following order:

```markdown
<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — <name> <version>-<release>

[Work task #N](<issue-url>)

## Verification summary

<Actual original test counts, native consumers, known skip/failure conditions.>

## Known errors

### <PKG-001> — <short description>

- **Classification:** <FP/PB/UB or unresolved>
- **Affected:** <exact version/releases>
- **Symptom / impact:** <evidence>
- **Correction / workaround:** <link to patch or unresolved>
- **Verification / status:** <result, open/mitigated/resolved>

## Acceptance and limitations

### Local migration

<Verified/not yet done, with concrete evidence.>

### Clean-guest acceptance

<Verified/not yet done, including remaining checks.>

### Other limitations

<Only applicable platform, packaging, diagnostics and provider limits.>
```

Use stable defect IDs and links. If no defects are established, say so explicitly under Known errors; link corrected source defects in patches instead of inventing new defects. Outstanding acceptance is not a runtime bug. Keep the distinction between actual failure, platform limitation, and unperformed verification. The README itself includes one chronological, release-labelled Known errors log list at its very bottom, below the package status. The menu points to the stable #known-errors anchor, not to one particular release; each log entry links to its version-specific error record and may provide a short verified summary, without duplicating details. Preserve historical entries and stable error IDs. The future website renders this very same README section, with the same menu and position, instead of constructing a separate list.

## SPEC consistency

See the [Daruma packaging policy](packaging-policy.md#file-manifests-and-ownership) for file manifest and ownership rules.

Maintain the approved Daruma copyright/license and issue-link comment header, then the standard metadata fields (Name, Version, Release, Summary, License, URL, pinned source and patch declarations), dependency and compatibility declarations, optional subpackages, descriptions, build phases, file manifests and changelog as appropriate. Actual content varies according to upstream and package functionality. Use the same names for optional subpackages where meaningful (devel, tools, static-devel, debug, debugsrc, doc, lang); do not emit empty or unnecessary RPMs. Preserve verified test semantics and source checksums. Do not impose superficial uniformity by rewriting working build recipes or bumping a release for documentation-only changes.

## Catalog index and review

The [package database](../pkgs/README.md) has one alphabetical hierarchy. All rows use the same # / 0–9 / A–Z layout (# is reserved for non-alphanumeric initials). All links jump to the initial; category links jump directly to the matching category within that initial. Unoccupied characters are plain text. Within each initial, show only occupied categories as independently collapsible sections, open by default, with package names sorted alphabetically. List each source package only once; do not list old prefixed names and binary subpackages as additional identities.

Before marking a catalog task complete, compare file names and section order against this standard, check all links and anchor targets, confirm issue references and current package state, and verify exact artifact/checksum records against the build evidence. Keep the still-unscheduled clean-guest or public release work separate.

For website integration, reuse scdoc and popt as navigation smoke-test fixtures: menu → Known errors footer → version report → package README. Check both raw HTML hrefs and Markdown links, Japanese and other section fragments, SPEC destinations, narrow-screen layout and keyboard navigation. A clean-URL link resolver, if used, must preserve fragments and consistently resolve both link syntaxes. Render the existing log rather than generating a duplicate.
