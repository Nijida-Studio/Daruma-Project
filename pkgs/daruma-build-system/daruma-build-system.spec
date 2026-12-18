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
# ODTS Task: #8
#   https://github.com/Nijida-Studio/Daruma-Project/issues/8

Name:           daruma-build-system
Version:        0.1.0
Release:        1
Summary:        Daruma build system helpers
License:        Apache-2.0
BuildArch:      noarch

Requires:       daruma-skeleton
Requires:       /bin/sh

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
mkdir -p %{buildroot}/usr/local/share/doc/packages/daruma-build-system

cat > %{buildroot}/usr/local/bin/dbs <<'DARUMA_DBS'
#!/bin/sh
set -eu
umask 0002

# Search for rpmbuild in the Daruma bin directory and then the caller's PATH.
RPMBUILD_SEARCH_PATH="%{_bindir}${PATH:+:$PATH}"
PATH="%{_bindir}:%{_sbindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export PATH

DARUMA_BUILD="/opt/daruma.org/rpm/build"
DARUMA_MACROS="/etc/opt/daruma.org.d/macros.d/macros.daruma"
DARUMA_TMP="/var/opt/daruma/rpm/tmp"
DARUMA_DOC="/usr/local/share/doc/packages/daruma-build-system/README.md"

usage() {
    echo "usage: dbs {build [-c] <specfile>|clean-build|help}"
    echo "  build NAME        Build SPECS/NAME.spec directly."
    echo "  build -c NAME     Copy from the current directory first."
    echo "  build PATH        Copy an explicitly specified path first."
    echo "Documentation: $DARUMA_DOC"
}

check_access() {
    if [ ! -w "$DARUMA_BUILD/SPECS" ] ||
       [ ! -w "$DARUMA_BUILD/BUILD" ] ||
       [ ! -w "$DARUMA_BUILD/BUILDROOT" ] ||
       [ ! -w "$DARUMA_BUILD/RPMS" ] ||
       [ ! -w "$DARUMA_TMP" ]; then
        echo "The Daruma build environment is not writable." >&2
        echo "Ask an administrator to add your account to daruma-build." >&2
        echo "See $DARUMA_DOC" >&2
        exit 1
    fi
}

case "${1:-}" in
  build)
    shift
    copy=0
    if [ "${1:-}" = "-c" ]; then
        copy=1
        shift
    fi

    if [ "$#" -ne 1 ] || [ -z "$1" ]; then
        echo "usage: dbs build [-c] <specfile>" >&2
        exit 1
    fi

    spec="$1"
    case "$spec" in
      */*) copy=1 ;;
      -*) echo "Unknown option: $spec" >&2; exit 1 ;;
    esac

    name="${spec##*/}"
    case "$name" in
      *.spec) ;;
      ""|.|..) echo "Invalid SPEC name: $spec" >&2; exit 1 ;;
      *) name="$name.spec" ;;
    esac
    destination="$DARUMA_BUILD/SPECS/$name"

    check_access
    if [ -L "$destination" ] || [ -d "$destination" ]; then
        echo "Invalid SPEC destination: $destination" >&2
        exit 1
    fi

    staged_spec=""
    build_tmp=""
    cleanup() {
        if [ -n "$staged_spec" ]; then
            rm -f "$staged_spec"
        fi
        if [ -n "$build_tmp" ]; then
            rm -rf "$build_tmp"
        fi
    }
    trap cleanup EXIT
    trap 'exit 1' HUP INT TERM

    if [ "$copy" = 1 ]; then
        case "$spec" in
          /*) ;;
          *) spec="$PWD/$spec" ;;
        esac

        if [ ! -f "$spec" ]; then
            case "$spec" in
              *.spec) ;;
              *) spec="$spec.spec" ;;
            esac
        fi

        if [ ! -f "$spec" ] || [ ! -r "$spec" ]; then
            echo "Cannot read SPEC file: $spec" >&2
            exit 1
        fi

        if [ ! "$spec" -ef "$destination" ]; then
            staged_spec=$(mktemp "$DARUMA_BUILD/SPECS/.dbs-spec.XXXXXXXX")
            echo "Copying SPEC file to $destination"
            cp "$spec" "$staged_spec"
            chmod 0664 "$staged_spec"
            mv -f "$staged_spec" "$destination"
            staged_spec=""
        fi
    fi

    if [ ! -f "$destination" ] || [ ! -r "$destination" ]; then
        echo "SPEC file not found: $destination" >&2
        echo "Use dbs build -c NAME or dbs build PATH to copy a SPEC file." >&2
        exit 1
    fi

    if ! rpmbuild=$(PATH="$RPMBUILD_SEARCH_PATH" command -v rpmbuild); then
        echo "Put the bootstrap Homebrew RPM tools or Daruma's native RPM on PATH." >&2
        exit 1
    fi
    if [ ! -r "$DARUMA_MACROS" ]; then
        echo "Cannot read Daruma RPM macros: $DARUMA_MACROS" >&2
        exit 1
    fi

    build_tmp=$(mktemp -d "$DARUMA_TMP/dbs.XXXXXXXX")
    LC_ALL=C "$rpmbuild" --load "$DARUMA_MACROS" \
        --define "_tmppath $build_tmp" -bb "$destination"
    ;;

  clean-build)
    check_access
    rm -rf "$DARUMA_BUILD/BUILD"/*
    rm -rf "$DARUMA_BUILD/BUILDROOT"/*
    ;;

  help|-h|--help)
    usage
    ;;

  *)
    usage >&2
    exit 1
    ;;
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

check_directory "$TMP"
chgrp "$GROUP" "$TMP"
chmod 3770 "$TMP"
DARUMA_PERMISSIONS

cat > %{buildroot}/usr/local/share/doc/packages/daruma-build-system/README.md <<'DARUMA_README'
# Daruma Build System

The `daruma-build-system` package provides the `dbs` build helper for
Daruma's RPM build environment on macOS.

For Stage 1, copy the bootstrap `macros.daruma` to
`/etc/opt/daruma.org.d/macros.d/macros.daruma`. If Homebrew RPM or its
helpers need to find the file through their default search path, link
`/opt/homebrew/etc/rpm/macros.daruma` to that file. In Stage 2, the
`daruma-rpm-config` package takes ownership of the central file.

During the bootstrap, put Homebrew's `rpmbuild` on your `PATH`.
Each `dbs` invocation searches Daruma's bin directory first and then
the caller's `PATH`. Once Daruma's `rpmbuild` is installed, `dbs` picks
it up automatically. It explicitly
loads the central Daruma macros during the bootstrap. The build PATH
contains the Daruma and macOS standard binary directories.

If an existing Zsh session still resolves a direct `rpmbuild` call to
Homebrew after installation, make sure Daruma's bin directory comes
first in `PATH` and run `rehash`.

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

Copying installs the SPEC into `/opt/daruma.org/rpm/build/SPECS/`
with a `.spec` suffix, replacing any older copy. A SPEC file already
at its destination is used directly. Without `-c` or a path, no
copying or overwriting occurs.

Binary RPMs are written to the `RPMS` directory.

Do not run simultaneous builds or clean operations in the shared build
workspace. To clean the build and buildroot directories:

```sh
dbs clean-build
```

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
%attr(0755,root,wheel) /usr/local/bin/dbs
%attr(0755,root,wheel) /opt/daruma.org/tools/daruma-build-permissions
%attr(0755,root,wheel) %dir /usr/local/share/doc/packages
%attr(0755,root,wheel) %dir /usr/local/share/doc/packages/daruma-build-system
%attr(0644,root,wheel) %doc /usr/local/share/doc/packages/daruma-build-system/README.md
