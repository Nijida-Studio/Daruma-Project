# SPEC file for drm-bzip2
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
# ODTS Task: #133
#   https://github.com/Nijida-Studio/Daruma-Project/issues/133
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #15
#   https://github.com/Nijida-Studio/Daruma-Project/issues/15

Name:           drm-bzip2
Version:        1.0.8
Release:        4
Summary:        Block-sorting lossless data compression tools and library
License:        bzip2-1.0.6
URL:            https://sourceware.org/bzip2/
Source99:       daruma-dsym.sh
Source0:        https://sourceware.org/pub/bzip2/bzip2-%{version}.tar.gz
# Source0 SHA256: ab5a03176ee106d3f0fa90e381da478ddae405918153cca248e682cd0c4a2269

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}

Provides:       bzip2 = %{version}-%{release}
Provides:       libbz2 = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Block-sorting compression tools and the libbz2 shared library for macOS.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}

%description devel
Development interfaces for software using %{name}.

%package debug
Summary:        Mach-O symbols and matching sources for %{name}
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no

%description debug
Matching dSYM bundles and source files from the same build of %{name}.

%prep
%setup -q -n bzip2-%{version}

# Backport upstream commit 33866efaf4b5e8d3ccdff89ba4af9e20955f4069.
/usr/bin/sed -i '' 's/MaybeUInt64_FMT "%%Lu"/MaybeUInt64_FMT "%%llu"/' bzip2recover.c
/usr/bin/grep -F 'MaybeUInt64_FMT "%%llu"' bzip2recover.c

%build
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"

# The upstream shared-library Makefile is for ELF systems. Build Mach-O
# directly from the same six library sources on macOS.
%{__cc} -O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64 -fPIC -D_FILE_OFFSET_BITS=64 -c blocksort.c huffman.c crctable.c randtable.c compress.c decompress.c bzlib.c bzip2.c bzip2recover.c -Werror=format
%{__cc} -dynamiclib \
    -install_name "%{_libdir}/libbz2.1.0.dylib" \
    -compatibility_version 1.0 -current_version %{version} \
    blocksort.o huffman.o crctable.o randtable.o compress.o decompress.o bzlib.o \
    -o libbz2.%{version}.dylib

ln -s libbz2.%{version}.dylib libbz2.1.0.dylib
ln -s libbz2.%{version}.dylib libbz2.dylib

# Link the command to the just-built library, not the SDK's libbz2.
%{__cc} -O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64 -D_FILE_OFFSET_BITS=64 \
    bzip2.o ./libbz2.%{version}.dylib -o bzip2
%{__cc} -O2 -g -gdwarf-4 -Wa,-fdebug-prefix-map=$PWD=%{debug_path}/source -fdebug-prefix-map=$PWD=%{debug_path}/source -arch arm64 -D_FILE_OFFSET_BITS=64 \
    bzip2recover.o -o bzip2recover

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
/usr/bin/install -d "%{buildroot}%{_bindir}" \
    "%{buildroot}%{_libdir}/pkgconfig" \
    "%{buildroot}%{_includedir}" \
    "%{buildroot}%{_mandir}/man1" \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"

/usr/bin/install -m 0755 bzip2 bzip2recover bzgrep bzmore bzdiff "%{buildroot}%{_bindir}/"
ln -s bzip2 "%{buildroot}%{_bindir}/bunzip2"
ln -s bzip2 "%{buildroot}%{_bindir}/bzcat"
ln -s bzgrep "%{buildroot}%{_bindir}/bzegrep"
ln -s bzgrep "%{buildroot}%{_bindir}/bzfgrep"
ln -s bzmore "%{buildroot}%{_bindir}/bzless"
ln -s bzdiff "%{buildroot}%{_bindir}/bzcmp"

/usr/bin/install -m 0755 libbz2.%{version}.dylib "%{buildroot}%{_libdir}/"
ln -s libbz2.%{version}.dylib "%{buildroot}%{_libdir}/libbz2.1.0.dylib"
ln -s libbz2.1.0.dylib "%{buildroot}%{_libdir}/libbz2.dylib"
/usr/bin/install -m 0644 bzlib.h "%{buildroot}%{_includedir}/"

# bzip2 1.0.8 does not ship pkg-config metadata.
cat > "%{buildroot}%{_libdir}/pkgconfig/bzip2.pc" <<'PC'
prefix=%{_prefix}
libdir=%{_libdir}
includedir=%{_includedir}

Name: bzip2
Description: Block-sorting lossless data compression library
Version: %{version}
Libs: -L${libdir} -lbz2
Cflags: -I${includedir}
PC

/usr/bin/install -m 0644 bzip2.1 bzgrep.1 bzmore.1 bzdiff.1 "%{buildroot}%{_mandir}/man1/"
for name in bunzip2 bzcat bzip2recover; do
    ln -s bzip2.1 "%{buildroot}%{_mandir}/man1/$name.1"
done
ln -s bzgrep.1 "%{buildroot}%{_mandir}/man1/bzegrep.1"
ln -s bzgrep.1 "%{buildroot}%{_mandir}/man1/bzfgrep.1"
ln -s bzmore.1 "%{buildroot}%{_mandir}/man1/bzless.1"
ln -s bzdiff.1 "%{buildroot}%{_mandir}/man1/bzcmp.1"
/usr/bin/install -m 0644 README CHANGES "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/"

/bin/sh "%{SOURCE99}" "%{buildroot}" "%{_prefix}" "%{debug_path}"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export DYLD_LIBRARY_PATH="$PWD"

# Exercise the dynamically linked binary with the upstream test vectors.
for level in 1 2 3; do
    ./bzip2 "-$level" < "sample$level.ref" > "sample$level.rb2"
    /usr/bin/cmp "sample$level.bz2" "sample$level.rb2"
    if [ "$level" = 3 ]; then
        ./bzip2 -ds < "sample$level.bz2" > "sample$level.tst"
    else
        ./bzip2 -d < "sample$level.bz2" > "sample$level.tst"
    fi
    /usr/bin/cmp "sample$level.ref" "sample$level.tst"
done
unset DYLD_LIBRARY_PATH

/usr/bin/otool -L "%{buildroot}%{_bindir}/bzip2" | /usr/bin/grep -F '%{_libdir}/libbz2.1.0.dylib'
for binary in "%{buildroot}%{_bindir}/bzip2" \
              "%{buildroot}%{_bindir}/bzip2recover" \
              "%{buildroot}%{_libdir}/libbz2.%{version}.dylib"; do
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    linked_libraries="$(/usr/bin/otool -L "$binary")"
    printf '%%s\n' "$linked_libraries"
    if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -q '/opt/homebrew/'; then
        echo "Unexpected Homebrew dependency: $binary" >&2
        exit 1
    fi
done

%files
%defattr(-,root,wheel,-)
%{_bindir}/bzip2
%{_bindir}/bzip2recover
%{_bindir}/bunzip2
%{_bindir}/bzcat
%{_bindir}/bzgrep
%{_bindir}/bzegrep
%{_bindir}/bzfgrep
%{_bindir}/bzmore
%{_bindir}/bzless
%{_bindir}/bzdiff
%{_bindir}/bzcmp
%{_libdir}/libbz2.1.0.dylib
%{_libdir}/libbz2.%{version}.dylib
%{_mandir}/man1/bzip2.1*
%{_mandir}/man1/bzip2recover.1*
%{_mandir}/man1/bunzip2.1*
%{_mandir}/man1/bzcat.1*
%{_mandir}/man1/bzgrep.1*
%{_mandir}/man1/bzegrep.1*
%{_mandir}/man1/bzfgrep.1*
%{_mandir}/man1/bzmore.1*
%{_mandir}/man1/bzless.1*
%{_mandir}/man1/bzdiff.1*
%{_mandir}/man1/bzcmp.1*
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/CHANGES
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE

%files devel
%defattr(-,root,wheel,-)
%{_libdir}/libbz2.dylib
%{_libdir}/pkgconfig/bzip2.pc
%{_includedir}/bzlib.h

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
