# SPEC file for daruma-build-system
# Daruma — a Nijida Studio project
#
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
#
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
#
# -----------------------------------------------------------------------------
# ODTS Project Information:
# ODTS Task: #238
#   https://github.com/Nijida-Studio/Daruma-Project/issues/238
# ODTS Task: #236
#   https://github.com/Nijida-Studio/Daruma-Project/issues/236
# ODTS Task: #141
#   https://github.com/Nijida-Studio/Daruma-Project/issues/141
# ODTS Task: #103
#   https://github.com/Nijida-Studio/Daruma-Project/issues/103
# ODTS Task: #14
#   https://github.com/Nijida-Studio/Daruma-Project/issues/14

Name:           daruma-build-system
Version:        0.1.0
Release:        6
Summary:        Daruma build system helpers
License:        Apache-2.0
BuildArch:      noarch

Requires:       daruma-skeleton
Requires:       daruma-rpm-config
Requires:       drm-rpm
Requires:       /bin/sh
# The pre-install script creates this actual local group before payload extraction.
Provides:       group(daruma-build)

%description
Build helper script for the Daruma RPM build environment on macOS.

%prep
# Nothing to prepare.

%build
# Nothing to build.

%install
rm -rf %{buildroot}

mkdir -p %{buildroot}/usr/local/bin
mkdir -p %{buildroot}/opt/daruma.org/tools
mkdir -p %{buildroot}/opt/daruma.org/rpm/build/workspaces
mkdir -p %{buildroot}/usr/local/share/doc/packages/daruma-build-system

cat > %{buildroot}/usr/local/bin/dbs <<'DARUMA_DBS'
#!/bin/sh
set -eu
umask 0002

PATH="%{_bindir}:%{_sbindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export PATH
export LC_ALL=C

DARUMA_ROOT="/opt/daruma.org/rpm/build"
DARUMA_DEFAULT_TMP="/var/opt/daruma/rpm/tmp"
DARUMA_DOC="/usr/local/share/doc/packages/daruma-build-system/README.md"
DARUMA_BUILD="$DARUMA_ROOT"
DARUMA_TMP="$DARUMA_DEFAULT_TMP"
DARUMA_SOURCES="$DARUMA_ROOT/SOURCES"
WORKSPACE=""
lock_dir=""
staged_spec=""
build_tmp=""
snapshot_dir=""
auto_workspace=0

usage() {
    echo "usage: dbs {build [-d NAME|--build-dir NAME] [-c] <specfile>|clean-build {-d NAME|--build-dir NAME}|help}"
    echo "  build produces binary RPMs in RPMS/ and a source RPM in SRPMS/."
    echo "  build NAME        Build SPECS/NAME.spec directly."
    echo "  build -c NAME     Copy from the current directory first."
    echo "  build PATH        Copy an explicitly specified path first."
    echo "  Default           Derive a private workspace from SPEC Name-Version."
    echo "  -d NAME           Override the workspace name; sources are shared."
    echo "Documentation: $DARUMA_DOC"
}

fail() { echo "$*" >&2; exit 1; }
regular_dir() { [ -d "$1" ] && [ ! -L "$1" ]; }
require_dir() {
    regular_dir "$1" && [ -w "$1" ] && [ -x "$1" ] ||
        fail "Not a writable regular build directory: $1. See $DARUMA_DOC"
}

set_workspace() {
    [ -z "$WORKSPACE" ] || fail "Specify the workspace only once."
    case "$1" in
        ''|[!A-Za-z0-9]*|*[!A-Za-z0-9._+~^-]*) fail "Invalid workspace name: $1" ;;
    esac
    WORKSPACE="$1"
}

cleanup() {
    if [ -n "$staged_spec" ]; then rm -f "$staged_spec"; fi
    if [ -n "$build_tmp" ]; then rm -rf "$build_tmp"; fi
    if [ -n "$snapshot_dir" ]; then rm -rf "$snapshot_dir"; fi
    if [ -n "$lock_dir" ]; then rmdir "$lock_dir" || true; fi
}
trap cleanup EXIT
trap 'exit 1' HUP INT TERM

# Select a single workspace and take its lock before staging or cleaning.
# mkdir is atomic; never remove a lock held by another operation.
select_workspace() {
    require_dir "$DARUMA_ROOT"
    regular_dir "$DARUMA_SOURCES" && [ -r "$DARUMA_SOURCES" ] && [ -x "$DARUMA_SOURCES" ] ||
        fail "Not a readable regular source directory: $DARUMA_SOURCES"
    if [ -n "$WORKSPACE" ]; then
        parent="$DARUMA_ROOT/workspaces"
        require_dir "$parent"
        DARUMA_BUILD="$parent/$WORKSPACE"
        DARUMA_TMP="$DARUMA_BUILD/TMP"
        if [ "$1" = build ] && [ ! -e "$DARUMA_BUILD" ] && [ ! -L "$DARUMA_BUILD" ]; then
            mkdir -m 0700 "$DARUMA_BUILD" 2>/dev/null ||
                regular_dir "$DARUMA_BUILD" || fail "Cannot create workspace: $DARUMA_BUILD"
        fi
        require_dir "$DARUMA_BUILD"
        [ "$(/usr/bin/stat -f '%%u' "$DARUMA_BUILD")" = "$(/usr/bin/id -u)" ] ||
            fail "Workspace is owned by a different account: $DARUMA_BUILD"
    fi
    candidate_lock="$DARUMA_BUILD/.dbs-lock"
    mkdir -m 0700 "$candidate_lock" 2>/dev/null ||
        fail "Workspace is busy or locked: $DARUMA_BUILD"
    lock_dir="$candidate_lock"
    if [ -n "$WORKSPACE" ] && [ "$1" = build ]; then
        for subdir in BUILD BUILDROOT RPMS SPECS SRPMS TMP; do
            dir="$DARUMA_BUILD/$subdir"
            if [ ! -e "$dir" ] && [ ! -L "$dir" ]; then mkdir -m 0700 "$dir"; fi
        done
    fi
    for subdir in BUILD BUILDROOT RPMS SPECS SRPMS; do require_dir "$DARUMA_BUILD/$subdir"; done
    require_dir "$DARUMA_TMP"
}

# Query the actual main source package, not subpackages or the filename.
# Parse a private snapshot so the SPEC selected for the build cannot change
# between metadata extraction and staging. The staged identity is checked
# again with the actual workspace macros before invoking rpmbuild.
spec_identity() {
    LC_ALL=C "%{_bindir}/rpmspec" --define "_topdir $2" \
        --define "_sourcedir $DARUMA_SOURCES" \
        -q --srpm --queryformat '%%{NAME}-%%{VERSION}\n' "$1"
}

stage_spec() {
    source_spec="$1"
    [ -f "$source_spec" ] && [ -r "$source_spec" ] || fail "Cannot read SPEC file: $source_spec"
    if [ ! "$source_spec" -ef "$destination" ]; then
        staged_spec=$(mktemp "$DARUMA_BUILD/SPECS/.dbs-spec.XXXXXXXX")
        echo "Copying SPEC file to $destination"
        cp "$source_spec" "$staged_spec"
        chmod 0664 "$staged_spec"
        mv -f "$staged_spec" "$destination"
        staged_spec=""
    fi
}

case "${1:-}" in
  build)
    shift
    copy=0
    while [ "$#" -gt 0 ]; do
        case "$1" in
          -c) copy=1; shift ;;
          -d|--build-dir) [ "$#" -ge 2 ] || fail "Missing workspace name."; set_workspace "$2"; shift 2 ;;
          --) shift; break ;;
          -*) fail "Unknown option: $1" ;;
          *) break ;;
        esac
    done
    [ "$#" -eq 1 ] && [ -n "$1" ] || { usage >&2; exit 1; }
    spec="$1"
    case "$spec" in */*) copy=1 ;; esac
    name="${spec##*/}"
    case "$name" in
      ''|.|..|.spec) fail "Invalid SPEC name: $spec" ;;
      *.spec) ;;
      *) name="$name.spec" ;;
    esac
    if [ -z "$WORKSPACE" ]; then
        auto_workspace=1
        if [ "$copy" = 1 ]; then
            case "$spec" in /*) ;; *) spec="$PWD/$spec" ;; esac
            if [ ! -f "$spec" ]; then case "$spec" in *.spec) ;; *) spec="$spec.spec" ;; esac; fi
        else
            spec="$DARUMA_ROOT/SPECS/$name"
        fi
        [ -f "$spec" ] && [ -r "$spec" ] || fail "Cannot read SPEC file: $spec"
        require_dir "$DARUMA_DEFAULT_TMP"
        snapshot_dir=$(mktemp -d "$DARUMA_DEFAULT_TMP/dbs-spec.XXXXXXXX")
        cp "$spec" "$snapshot_dir/$name"
        spec="$snapshot_dir/$name"
        automatic_name=$(spec_identity "$spec" "$DARUMA_ROOT") || fail "Cannot determine package Name-Version from SPEC."
        set_workspace "$automatic_name"
        copy=1
    fi
    select_workspace build
    destination="$DARUMA_BUILD/SPECS/$name"
    if [ -L "$destination" ] || [ -d "$destination" ]; then fail "Invalid SPEC destination: $destination"; fi
    if [ "$copy" = 1 ]; then
        case "$spec" in /*) ;; *) spec="$PWD/$spec" ;; esac
        if [ ! -f "$spec" ]; then case "$spec" in *.spec) ;; *) spec="$spec.spec" ;; esac; fi
        stage_spec "$spec"
    elif [ -n "$WORKSPACE" ] && [ ! -e "$destination" ]; then
        # A named workspace can start from an already-staged shared SPEC.
        stage_spec "$DARUMA_ROOT/SPECS/$name"
    fi
    [ -f "$destination" ] && [ -r "$destination" ] || fail "SPEC file not found: $destination. Use -c or a path to copy it."
    if [ "$auto_workspace" = 1 ]; then
        staged_identity=$(spec_identity "$destination" "$DARUMA_BUILD") || fail "Cannot determine staged package Name-Version."
        [ "$staged_identity" = "$WORKSPACE" ] || fail "SPEC Name-Version depends on workspace macros; use -d NAME explicitly."
    fi
    echo "Build workspace: $DARUMA_BUILD"
    build_tmp=$(mktemp -d "$DARUMA_TMP/dbs.XXXXXXXX")
    LC_ALL=C "%{_bindir}/rpmbuild" \
        --define "_topdir $DARUMA_BUILD" \
        --define "_sourcedir $DARUMA_SOURCES" \
        --define "_tmppath $build_tmp" -ba "$destination"
    ;;

  clean-build)
    shift
    while [ "$#" -gt 0 ]; do
        case "$1" in
          -d|--build-dir) [ "$#" -ge 2 ] || fail "Missing workspace name."; set_workspace "$2"; shift 2 ;;
          *) fail "Unknown clean-build argument: $1" ;;
        esac
    done
    [ -n "$WORKSPACE" ] || fail "Specify the workspace to clean with -d NAME."
    select_workspace clean
    for name in BUILD BUILDROOT; do
        /usr/bin/find "$DARUMA_BUILD/$name" -mindepth 1 -maxdepth 1 -exec rm -rf {} +
    done
    ;;

  help|-h|--help) usage ;;
  *) usage >&2; exit 1 ;;
esac
DARUMA_DBS

cat > %{buildroot}/opt/daruma.org/tools/daruma-build-permissions <<'DARUMA_PERMISSIONS'
#!/bin/sh
set -eu

PATH="/usr/bin:/bin:/usr/sbin:/sbin"
export PATH
BUILD="/opt/daruma.org/rpm/build"
TMP="/var/opt/daruma/rpm/tmp"
GROUP="daruma-build"

check_directory() {
    if [ ! -d "$1" ] || [ -L "$1" ] ||
       [ "$(stat -f '%%u' "$1")" != 0 ]; then
        echo "Expected a root-owned regular directory: $1" >&2
        exit 1
    fi
}

check_directory "$BUILD"
chgrp "$GROUP" "$BUILD"
chmod 3775 "$BUILD"

for name in BUILD BUILDROOT RPMS SOURCES SPECS SRPMS; do
    dir="$BUILD/$name"
    check_directory "$dir"
    chgrp "$GROUP" "$dir"
    chmod 2775 "$dir"
done

check_directory "$BUILD/workspaces"
chgrp "$GROUP" "$BUILD/workspaces"
chmod 3775 "$BUILD/workspaces"

check_directory "$TMP"
chgrp "$GROUP" "$TMP"
chmod 3770 "$TMP"
DARUMA_PERMISSIONS

cat > %{buildroot}/usr/local/share/doc/packages/daruma-build-system/README.md <<'DARUMA_README'
# Daruma Build System

The `daruma-build-system` package provides the `dbs` build helper for
Daruma's RPM build environment on macOS.

DBS uses Daruma's `rpmbuild` directly. RPM automatically loads
`/etc/opt/daruma.org.d/macros.d/macros.daruma` from the
`daruma-rpm-config` package. If RPM preserves local settings and writes
a `macros.daruma.rpmnew` file, merge the Daruma macro definitions into
the active file before building. The build PATH contains the Daruma
and macOS standard binary directories.

## Grant build access

The installer creates the local group `daruma-build` if it does not
already exist. No user is automatically added to the group.

An administrator must grant build access explicitly to each trusted
build user. Replace `USERNAME` with the macOS account name:

```sh
sudo dseditgroup -o edit -n /Local/Default -a USERNAME -t user daruma-build
```

When running as root, omit `sudo`. Log out of macOS and log back in
before starting builds so that the new group membership takes effect.

Verify membership:

```sh
id -Gn
```

The output should contain `daruma-build`.

Only trusted users should be members of this group: the build workspace
is shared among its members. Do not run `dbs` with `sudo`.

## Build environment

| Path | Owner:group | Mode |
| --- | --- | --- |
| `/opt/daruma.org/rpm/build` | `root:daruma-build` | `3775` |
| `BUILD`, `BUILDROOT`, `RPMS`, `SOURCES`, `SPECS`, `SRPMS` | `root:daruma-build` | `2775` |
| `/var/opt/daruma/rpm/tmp` | `root:daruma-build` | `3770` |
| `/opt/daruma.org/rpm/build/workspaces` | `root:daruma-build` | `3775` |

The RPM database in `/var/opt/daruma/rpm/db` is not made writable
by build users. Administrative RPM installation remains separate.

Set-GID preserves the shared group on directories. The build root is
also sticky to protect its root-owned subdirectories against renaming or
deletion by ordinary group members. The temporary directory is sticky,
and each build uses a private temporary subdirectory.

## Build a package

Place any required sources in `/opt/daruma.org/rpm/build/SOURCES`.

Build a SPEC file that is already in `SPECS`. The `.spec` suffix
is optional in the argument:

```sh
dbs build package
dbs build package.spec
```

To copy a SPEC file from the current directory before building, use
`-c`. With an explicit path, copying is selected automatically:

```sh
dbs build -c package
dbs build ./package.spec
dbs build /path/to/package.spec
```

Without `-d`, DBS reads the actual source package Name and Version from
the supplied SPEC (including expanded RPM macros), chooses the workspace
`Name-Version`, and stages a private copy there. A bare name resolves
against the shared `SPECS/` directory; an explicit path or `-c` resolves
against the supplied file. The SPEC filename and Release do not change
the automatic workspace name.

Each successful build runs `rpmbuild -ba` once. Binary packages, including
any subpackages, go to `RPMS/<architecture>/`. The matching source RPM
goes to `SRPMS/`. Both directories must be writable. A failed build may
leave partial outputs. Check the exit status before using any artifacts.

## Automatic and named parallel workspaces

The default workspace is `Name-Version`. Use `-d NAME` or `--build-dir NAME`
to override it. A name, not a path, selects an independent workspace under
`/opt/daruma.org/rpm/build/workspaces/`. For example:

```sh
dbs build -d ruby ruby.spec
dbs build --build-dir python /path/to/python.spec
dbs build -d ruby -c ruby.spec
dbs clean-build -d ruby
```

A new named workspace is created on its first build, privately owned by
its invoking account. BUILD, BUILDROOT, SPECS, RPMS, SRPMS and TMP are
separate per workspace. The default SOURCES cache remains shared; keep
shared inputs immutable while a build is accessing them. A named build
with a bare SPEC name uses its own SPEC copy if present; otherwise it
copies the corresponding already-staged shared SPEC. Explicit `-c`
or a SPEC path replaces the selected workspace's copy. Output RPMs are
in that workspace, even for identical package identifiers in another
workspace. Installation remains a separate administrative operation.

A workspace name starts with an ASCII letter or digit and contains only
letters, digits, dot, underscore, plus, tilde, caret or hyphen. Absolute paths, separators,
relative traversal and symlinked workspace directories are rejected.
Concurrent builds may use different names. Each build or clean operation
holds a filesystem lock in its selected workspace. A stale `.dbs-lock`
left by an abrupt process termination must only be removed after checking
that no build or clean operation still uses that workspace. Direct
`rpmbuild` invocations bypass DBS locks, and may not share a live workspace.

Do not run simultaneous builds in the same workspace. Cleaning always
requires an explicit workspace name. To clean only its BUILD and BUILDROOT
directories (never sources, SPECs or RPM outputs):

```sh
dbs clean-build -d package-1.0
```
The legacy shared build tree is never cleaned implicitly.

## Help

```sh
dbs help
```

Installed documentation:
`/usr/local/share/doc/packages/daruma-build-system/README.md`.
DARUMA_README

chmod 0755 %{buildroot}/usr/local/bin/dbs
chmod 0755 %{buildroot}/opt/daruma.org/tools/daruma-build-permissions
chmod 0644 %{buildroot}/usr/local/share/doc/packages/daruma-build-system/README.md

%check
helper="%{buildroot}%{_bindir}/dbs"
/bin/sh -n "$helper"
"$helper" help | /usr/bin/grep -F 'SRPMS/'
if "$helper" build; then
    echo "Expected a missing SPEC argument to fail" >&2
    exit 1
fi

# Candidate integration tests use a private root, not the live shared workspace.
fixture=$(mktemp -d "%{_tmppath}/dbs-workspaces-test.XXXXXXXX")
trap 'rm -rf "$fixture"' EXIT
root="$fixture/root"
for name in BUILD BUILDROOT RPMS SOURCES SPECS SRPMS workspaces; do mkdir -p "$root/$name"; done
mkdir -p "$fixture/tmp" "$fixture/spec-a" "$fixture/spec-b"
/usr/bin/sed \
    -e "s|^DARUMA_ROOT=.*|DARUMA_ROOT=\"$root\"|" \
    -e "s|^DARUMA_DEFAULT_TMP=.*|DARUMA_DEFAULT_TMP=\"$fixture/tmp\"|" \
    "$helper" > "$fixture/dbs"
chmod 0755 "$fixture/dbs"
testdbs="$fixture/dbs"

printf 'shared source\n' > "$root/SOURCES/dbs-workspace-source.txt"
printf 'default sentinel\n' > "$root/BUILD/default-sentinel"
for w in a b; do
    cat > "$fixture/spec-$w/dbs-workspace-fixture.spec" <<'FIXTURE_SPEC'
Name: dbs-workspace-fixture
Version: 1.0
Release: 1
Summary: Synthetic DBS workspace check
License: Apache-2.0
BuildArch: noarch
Source0: dbs-workspace-source.txt

@P@description
Synthetic isolated fixture; never install.

@P@prep
:

@P@build
# Hold the lock long enough to verify same-workspace rejection.
sleep 5

@P@install
mkdir -p "@P@{buildroot}/usr/local/share/dbs-workspace-fixture"
cp "@P@{SOURCE0}" "@P@{buildroot}/usr/local/share/dbs-workspace-fixture/source.txt"
echo FIXTURE_MARKER > "@P@{buildroot}/usr/local/share/dbs-workspace-fixture/marker.txt"
printf '@P@@P@s\n' "@P@{_topdir}" "@P@{_sourcedir}" "@P@{_tmppath}" > "@P@{buildroot}/usr/local/share/dbs-workspace-fixture/paths.txt"

@P@files
/usr/local/share/dbs-workspace-fixture/
FIXTURE_SPEC
    /usr/bin/sed -i '' "s/FIXTURE_MARKER/$w/;s/@P@/%%/g" "$fixture/spec-$w/dbs-workspace-fixture.spec"
done
"$testdbs" build -d a "$fixture/spec-a/dbs-workspace-fixture.spec" > "$fixture/a.log" 2>&1 &
pid_a=$!
"$testdbs" build --build-dir b "$fixture/spec-b/dbs-workspace-fixture.spec" > "$fixture/b.log" 2>&1 &
pid_b=$!
i=0
while [ ! -d "$root/workspaces/a/.dbs-lock" ] || [ ! -d "$root/workspaces/b/.dbs-lock" ]; do
    i=$((i + 1)); [ "$i" -le 50 ] || { cat "$fixture/a.log" "$fixture/b.log"; exit 1; }
    sleep 0.1
done
if "$testdbs" clean-build -d a > "$fixture/collision.log" 2>&1; then
    echo 'Expected active workspace clean rejection' >&2; exit 1
fi
/usr/bin/grep -F 'Workspace is busy or locked' "$fixture/collision.log"
if "$testdbs" build -d b "$fixture/spec-a/dbs-workspace-fixture.spec" > "$fixture/build-collision.log" 2>&1; then
    echo 'Expected active workspace build rejection' >&2; exit 1
fi
/usr/bin/grep -F 'Workspace is busy or locked' "$fixture/build-collision.log"
wait "$pid_a" || { cat "$fixture/a.log"; exit 1; }
wait "$pid_b" || { cat "$fixture/b.log"; exit 1; }
for w in a b; do
    work="$root/workspaces/$w"
    binary="$work/RPMS/noarch/dbs-workspace-fixture-1.0-1.noarch.rpm"
    source="$work/SRPMS/dbs-workspace-fixture-1.0-1.src.rpm"
    test -f "$binary" && test -f "$source"
    %{_bindir}/rpm -K --nosignature "$binary" "$source"
    mkdir -p "$fixture/extract-$w" "$fixture/source-$w"
    (cd "$fixture/extract-$w"; %{_bindir}/rpm2cpio "$binary" | /usr/bin/cpio -idm --quiet)
    (cd "$fixture/source-$w"; %{_bindir}/rpm2cpio "$source" | /usr/bin/cpio -idm --quiet)
    payload="$fixture/extract-$w/usr/local/share/dbs-workspace-fixture"
    test "$(cat "$payload/marker.txt")" = "$w"
    cmp "$payload/source.txt" "$root/SOURCES/dbs-workspace-source.txt"
    cmp "$fixture/source-$w/dbs-workspace-source.txt" "$root/SOURCES/dbs-workspace-source.txt"
    %{_bindir}/rpm -qpl "$source"
    cmp "$fixture/source-$w/dbs-workspace-fixture.spec" "$fixture/spec-$w/dbs-workspace-fixture.spec"
    /usr/bin/grep -Fx "$work" "$payload/paths.txt"
    /usr/bin/grep -Fx "$root/SOURCES" "$payload/paths.txt"
    /usr/bin/grep -F "$work/TMP/dbs." "$payload/paths.txt"
    test ! -e "$work/.dbs-lock"
    test -z "$(ls -A "$work/TMP")"
    echo "Workspace $w: matching source and binary payloads, private build macros and shared source verified."
done
test -f "$root/BUILD/default-sentinel"
test -z "$(ls -A "$root/RPMS")"
test -z "$(ls -A "$root/SRPMS")"
# Clean scope: no sources/outputs/default/other workspace deletion, including dot files.
touch "$root/workspaces/a/BUILD/.hidden" "$root/workspaces/a/BUILDROOT/remove" "$root/workspaces/b/BUILD/keep"
"$testdbs" clean-build -d a
test ! -e "$root/workspaces/a/BUILD/.hidden"
test ! -e "$root/workspaces/a/BUILDROOT/remove"
test -f "$root/workspaces/b/BUILD/keep"
test -f "$root/BUILD/default-sentinel"
test -f "$root/SOURCES/dbs-workspace-source.txt"
test -f "$root/workspaces/a/RPMS/noarch/dbs-workspace-fixture-1.0-1.noarch.rpm"
for bad in '../a' '/tmp' '.hidden' 'a/b'; do
    if "$testdbs" build -d "$bad" "$fixture/spec-a/dbs-workspace-fixture.spec"; then exit 1; fi
done
ln -s "$root" "$root/workspaces/symlink"
if "$testdbs" clean-build -d symlink; then exit 1; fi
if "$testdbs" build -d; then exit 1; fi
# Auto-selection uses parsed main package metadata, including expansion, not
# the filename. Different versions must build concurrently; identical name and
# version must still contend for the same lock.
cp "$fixture/spec-a/dbs-workspace-fixture.spec" "$root/SPECS/legacy.spec"
/usr/bin/sed 's/^Version: 1.0$/%%global fixture_ver 2.0\
Version: %%{fixture_ver}/' "$fixture/spec-b/dbs-workspace-fixture.spec" > "$fixture/spec-b/alias.spec"
# Add a distinct subpackage: rpmspec --srpm must select the source identity.
cat >> "$fixture/spec-b/alias.spec" <<'SUBPACKAGE'

@P@package extra
Summary: Empty synthetic subpackage
@P@description extra
Synthetic subpackage.
@P@files extra
SUBPACKAGE
/usr/bin/sed -i '' 's/@P@/%%/g' "$fixture/spec-b/alias.spec"
"$testdbs" build legacy > "$fixture/auto-a.log" 2>&1 &
pa=$!
"$testdbs" build "$fixture/spec-b/alias.spec" > "$fixture/auto-b.log" 2>&1 &
pb=$!
auto_a="$root/workspaces/dbs-workspace-fixture-1.0"
auto_b="$root/workspaces/dbs-workspace-fixture-2.0"
i=0
while [ ! -d "$auto_a/.dbs-lock" ] || [ ! -d "$auto_b/.dbs-lock" ]; do
    i=$((i + 1)); [ "$i" -le 50 ] || { cat "$fixture/auto-a.log" "$fixture/auto-b.log"; exit 1; }
    sleep 0.1
done
if "$testdbs" build "$fixture/spec-b/dbs-workspace-fixture.spec" > "$fixture/auto-collision.log" 2>&1; then exit 1; fi
/usr/bin/grep -F 'Workspace is busy or locked' "$fixture/auto-collision.log"
wait "$pa" || { cat "$fixture/auto-a.log"; exit 1; }
wait "$pb" || { cat "$fixture/auto-b.log"; exit 1; }
test -f "$auto_a/RPMS/noarch/dbs-workspace-fixture-1.0-1.noarch.rpm"
test -f "$auto_b/RPMS/noarch/dbs-workspace-fixture-2.0-1.noarch.rpm"
test -f "$auto_a/SRPMS/dbs-workspace-fixture-1.0-1.src.rpm"
test -f "$auto_b/SRPMS/dbs-workspace-fixture-2.0-1.src.rpm"
cmp "$auto_a/SPECS/legacy.spec" "$root/SPECS/legacy.spec"
cmp "$auto_b/SPECS/alias.spec" "$fixture/spec-b/alias.spec"
"$testdbs" build -d fallback legacy > "$fixture/fallback.log" 2>&1 || { cat "$fixture/fallback.log"; exit 1; }
cmp "$root/workspaces/fallback/SPECS/legacy.spec" "$root/SPECS/legacy.spec"
test -f "$root/workspaces/fallback/SRPMS/dbs-workspace-fixture-1.0-1.src.rpm"
if "$testdbs" clean-build; then exit 1; fi
test -f "$root/BUILD/default-sentinel"
test -f "$root/workspaces/b/BUILD/keep"
touch "$auto_a/BUILD/auto-remove" "$auto_b/BUILD/auto-keep"
"$testdbs" clean-build -d dbs-workspace-fixture-1.0
test ! -e "$auto_a/BUILD/auto-remove"
test -f "$auto_b/BUILD/auto-keep"
test -f "$root/BUILD/default-sentinel"
test -z "$(ls -A "$root/RPMS")"
test -z "$(ls -A "$root/SRPMS")"
test -z "$(ls -A "$fixture/tmp")"
echo 'PASS: automatic Name-Version, macro-expanded version, same-workspace lock, explicit overrides, isolated outputs and explicit cleanup.'

%pre
if ! /usr/sbin/dseditgroup -o read -n /Local/Default daruma-build >/dev/null 2>&1; then
    /usr/sbin/dseditgroup -o create -n /Local/Default -r "Daruma build users" daruma-build || exit 1
fi

%post
/opt/daruma.org/tools/daruma-build-permissions || exit 1

cat <<'DARUMA_HELP'
Daruma build environment is ready.

An administrator must add every authorized build user to daruma-build:

    sudo dseditgroup -o edit -n /Local/Default -a USERNAME -t user daruma-build

Replace USERNAME with the macOS account name.
When running as root, omit sudo.
Log out and back in to activate the new group membership.

Documentation: /usr/local/share/doc/packages/daruma-build-system/README.md
DARUMA_HELP

%triggerin -- daruma-skeleton
/opt/daruma.org/tools/daruma-build-permissions

%files
%attr(3775,root,daruma-build) %dir /opt/daruma.org/rpm/build/workspaces
%attr(0755,root,wheel) /usr/local/bin/dbs
%attr(0755,root,wheel) /opt/daruma.org/tools/daruma-build-permissions
%attr(0755,root,wheel) %dir /usr/local/share/doc/packages
%attr(0755,root,wheel) %dir /usr/local/share/doc/packages/daruma-build-system
%attr(0644,root,wheel) %doc /usr/local/share/doc/packages/daruma-build-system/README.md
