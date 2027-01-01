# SPEC file for daruma-build-environment-base-system
# Daruma — a Nijida Studio project
#
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
#
# ODTS Task: #179
#   https://github.com/Nijida-Studio/Daruma-Project/issues/179

Name:           daruma-build-environment-base-system
Version:        0.1.0
Release:        1
Summary:        Virgin Daruma native build environment base
License:        Apache-2.0
BuildArch:      noarch

# The macOS host capability contract, skeleton, configuration and DBS helper.
Requires:       daruma-base-system
Requires:       daruma-skeleton
Requires:       daruma-rpm-config
Requires:       daruma-build-system

# Packaging, source acquisition and verified signing tools. The RPM 4
# bootstrap intentionally has no OpenPGP implementation; it is not sufficient
# for this target. The RPM 6 package owns its backend runtime dependencies.
Requires:       drm-rpm >= 6.1.1
Requires:       drm-pkgconf
Requires:       drm-file
Requires:       drm-curl
Requires:       drm-ca-certificates
Requires:       drm-gnupg

# Native shell, utilities and archive tools present in ordinary build scripts.
Requires:       drm-bash
Requires:       drm-coreutils
Requires:       drm-findutils
Requires:       drm-diffutils
Requires:       drm-gawk
Requires:       drm-grep
Requires:       drm-sed
Requires:       drm-patch
Requires:       drm-libarchive
Requires:       drm-gzip
Requires:       drm-bzip2
Requires:       drm-xz
Requires:       drm-zstd

# Common build generators, parser generators and documentation tooling used by
# the base itself. Package-specific generators remain BuildRequires.
Requires:       drm-make
Requires:       drm-m4
Requires:       drm-autoconf
Requires:       drm-automake
Requires:       drm-libtool
Requires:       drm-bison
Requires:       drm-flex
Requires:       drm-cmake
Requires:       drm-ninja
Requires:       drm-meson
Requires:       drm-gettext
Requires:       drm-texinfo
Requires:       drm-scdoc

# Self-hosting compiler and interpreter infrastructure. LLVM 21 is the
# distinct current build toolchain (including Python JIT), not LLVM 23.
# Go and Rust also support rebuilding the RPM 6 archive and OpenPGP providers.
Requires:       drm-gcc
Requires:       drm-cpp
Requires:       drm-llvm21
Requires:       drm-rust
Requires:       drm-go
Requires:       drm-go-car
Requires:       drm-perl
Requires:       drm-python

# Keep the earlier documented proposed capability spelling as a virtual alias.
Provides:       daruma-build-base-system = %{version}-%{release}

%description
Virgin Daruma is a provisional minimal, native build-base meta package for
Apple Silicon macOS and DBS. It declares the common package tools needed for
self-hosted building and RPM package management. The native macOS SDK and
system capabilities are supplied separately by the host. This package owns no
files, configures no services and has no scriptlets.

Each package's specific build dependencies and test-only prerequisites are
resolved separately in its disposable build guest. Runtime library dependencies
are pulled in through the owning RPMs, not duplicated in this metapackage.
The dependency list will be refined through clean-guest builds; this initial
revision does not assert that the future VM has already been provisioned.

%files
