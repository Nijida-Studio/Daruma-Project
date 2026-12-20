# SPEC file for drm-gcc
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
# ODTS Task: #24
#   https://github.com/Nijida-Studio/Daruma-Project/issues/24
# ODTS Task: #25
#   https://github.com/Nijida-Studio/Daruma-Project/issues/25
# ODTS Task: #26
#   https://github.com/Nijida-Studio/Daruma-Project/issues/26
# ODTS Task: #27
#   https://github.com/Nijida-Studio/Daruma-Project/issues/27
# ODTS Task: #28
#   https://github.com/Nijida-Studio/Daruma-Project/issues/28
# ODTS Task: #29
#   https://github.com/Nijida-Studio/Daruma-Project/issues/29
# ODTS Task: #30
#   https://github.com/Nijida-Studio/Daruma-Project/issues/30
# ODTS Task: #31
#   https://github.com/Nijida-Studio/Daruma-Project/issues/31
# ODTS Task: #32
#   https://github.com/Nijida-Studio/Daruma-Project/issues/32
# ODTS Task: #33
#   https://github.com/Nijida-Studio/Daruma-Project/issues/33
# ODTS Task: #34
#   https://github.com/Nijida-Studio/Daruma-Project/issues/34
# ODTS Task: #35
#   https://github.com/Nijida-Studio/Daruma-Project/issues/35
# ODTS Task: #36
#   https://github.com/Nijida-Studio/Daruma-Project/issues/36
# ODTS Task: #37
#   https://github.com/Nijida-Studio/Daruma-Project/issues/37
# ODTS Task: #38
#   https://github.com/Nijida-Studio/Daruma-Project/issues/38
# ODTS Task: #39
#   https://github.com/Nijida-Studio/Daruma-Project/issues/39
# ODTS Task: #40
#   https://github.com/Nijida-Studio/Daruma-Project/issues/40
# ODTS Task: #41
#   https://github.com/Nijida-Studio/Daruma-Project/issues/41
# ODTS Task: #42
#   https://github.com/Nijida-Studio/Daruma-Project/issues/42
# ODTS Task: #43
#   https://github.com/Nijida-Studio/Daruma-Project/issues/43
# ODTS Task: #44
#   https://github.com/Nijida-Studio/Daruma-Project/issues/44
# ODTS Task: #45
#   https://github.com/Nijida-Studio/Daruma-Project/issues/45
# ODTS Task: #46
#   https://github.com/Nijida-Studio/Daruma-Project/issues/46
# ODTS Task: #47
#   https://github.com/Nijida-Studio/Daruma-Project/issues/47
# ODTS Task: #48
#   https://github.com/Nijida-Studio/Daruma-Project/issues/48
# ODTS Task: #49
#   https://github.com/Nijida-Studio/Daruma-Project/issues/49
# ODTS Task: #50
#   https://github.com/Nijida-Studio/Daruma-Project/issues/50
# ODTS Task: #51
#   https://github.com/Nijida-Studio/Daruma-Project/issues/51
# ODTS Task: #52
#   https://github.com/Nijida-Studio/Daruma-Project/issues/52
# ODTS Task: #53
#   https://github.com/Nijida-Studio/Daruma-Project/issues/53
# ODTS Task: #54
#   https://github.com/Nijida-Studio/Daruma-Project/issues/54
# ODTS Task: #55
#   https://github.com/Nijida-Studio/Daruma-Project/issues/55
# ODTS Task: #56
#   https://github.com/Nijida-Studio/Daruma-Project/issues/56
# ODTS Task: #57
#   https://github.com/Nijida-Studio/Daruma-Project/issues/57
# ODTS Task: #58
#   https://github.com/Nijida-Studio/Daruma-Project/issues/58
# ODTS Task: #59
#   https://github.com/Nijida-Studio/Daruma-Project/issues/59
# ODTS Task: #60
#   https://github.com/Nijida-Studio/Daruma-Project/issues/60

# Stage 3: native three-stage compiler bootstrap on Apple Silicon.
%global gcc_major 16
%global gcc_runtime_dir %{_libdir}/gcc/%{gcc_major}
%global gcc_libexec_dir %{_prefix}/libexec
%global gcc_docdir %{_defaultdocdir}/packages/%{name}
# Preserve compiler and runtime symbols; debug packages are Stage 6.
%global __strip /usr/bin/true
%global __brp_strip %{nil}
%global __brp_strip_static_archive %{nil}
%global __brp_strip_comment_note %{nil}
# RPM 4.20's upstream helper invokes GNU rm --force. Perform the same
# cleanup with portable commands in the install section on macOS.
%global __brp_remove_la_files %{nil}

Name:           drm-gcc
Version:        16.2.0
Release:        3
Summary:        GNU Compiler Collection for Apple Silicon macOS
License:        GPL-3.0-or-later AND GPL-3.0-or-later WITH GCC-exception-3.1 AND GFDL-1.3-no-invariants-or-later
URL:            https://gcc.gnu.org/
Source0:        https://ftp.gnu.org/gnu/gcc/gcc-%{version}/gcc-%{version}.tar.xz
# Source0 SHA256: e6738e29597f733270731aa90600f37ffdc045079dfc27ec7e8192cc81085c3e
# Darwin compatibility patch, pinned to the exact reviewed source.
Patch0:         https://raw.githubusercontent.com/Homebrew/homebrew-core/bf73162a6193d2cb19689d57b1bfa04ff71f15cd/Patches/gcc/gcc-16.2.0.diff
# Patch0 SHA256: 578a78ae0bc62a02f260b6a20c7f23e71deee16ed644e9cb5619247be4df5a71
Patch1:         drm-gcc-16.2.0-optimization-node-identity.patch
# Patch1 SHA256: 0fbfeb0ee0b38883dba3a6602f6d8ae1a4843cccbca1062caa0280800f5ef40a
Patch2:         drm-gcc-16.2.0-darwin-quick-exit.patch
# Patch2 SHA256: 844bdca96d5bd3234f737e1e68815972ea98c71d38b90a4e48a1a46ccf2e2bf2
Patch3:         drm-gcc-16.2.0-darwin-nan-sign.patch
# Patch3 SHA256: 12783c99312163df691a76d282b6335da9c278fda745c5eb7a949df1f7c01273
Patch4:         drm-gcc-16.2.0-darwin-nested-exception.patch
# Patch4 SHA256: f3b7083831aa298bb3ae8419b6f163ed46eff2064dcbde6f07073fb649d89636
Patch5:         drm-gcc-16.2.0-neon-long-double.patch
# Patch5 SHA256: 1a8e2a24d62ff7fb0897522113e7318d86a9a5dcc5d57522ba4d99fdf643cea2
Patch6:         drm-gcc-16.2.0-PR126063-backport.patch
# Patch6 SHA256: fd76458538adf185c77b24efbe90a0bc90681e17209366b52ad483a75570176b
Patch7:         drm-gcc-16.2.0-darwin-aapcs64-assembly.patch
# Patch7 SHA256: d4a170e0233d2b8e8264969e64ada1960e4415985d4e8fb32e267ad540212a92
Patch8:         drm-gcc-16.2.0-darwin-aapcs64-arguments.patch
# Patch8 SHA256: e565d3748d4adee884c17f5f6c8481e176f65a79a72e6215ab282c68172cb078
Patch9:         drm-gcc-16.2.0-darwin-aapcs64-dfp.patch
# Patch9 SHA256: 6b8007da5d081ef848331261fb24b92e7e43da8c83968a84066fc6e59673436f
Patch10:         drm-gcc-16.2.0-darwin-aapcs64-alignment.patch
# Patch10 SHA256: 927b7540e86576766a328ae27743470dd745eb196ad0f0735b840137e3940076
Patch11:         drm-gcc-16.2.0-darwin-aapcs64-va-arg.patch
# Patch11 SHA256: a8bbd195a4acbb157050085b0bd3358549c576a8a42aeb9eafb0f06f0e69be30
Patch12:         drm-gcc-16.2.0-darwin-aapcs64-return.patch
# Patch12 SHA256: 6f1a1ac2adf83ea90b00ce062eb807906377c06edc74664e8cf0de529e6f1068
Patch13:         drm-gcc-16.2.0-darwin-scanasm-labels.patch
# Patch13 SHA256: 98a83f09dd522bb5373af0edcb8a3ad616b35f5b6a2f11b78fd53b791caa7e13
Patch14:         drm-gcc-16.2.0-darwin-cmpbr.patch
# Patch14 SHA256: ca5c8f911baafa6c5f95889e44d391a93faf4493cf86b5d3c42161e89b224321
Patch15:        drm-gcc-16.2.0-darwin-sve-signed-reductions.patch
# Patch15 SHA256: 302b9b91319fb3918771c831df22d38deaf9fff9d0f18d65ebef593988a0fe9b
Patch16:        drm-gcc-16.2.0-darwin-sve-clast.patch
# Patch16 SHA256: 527538190b239574dbe2b8b475a54e8fa09c92d9a952fc18f83217d0020067e6
Patch17:        drm-gcc-16.2.0-darwin-sve-last.patch
# Patch17 SHA256: fa3595ca18601f36a06b1dfbeb3c340cb341f57dc5adfa21eaf22dfb50767493
Patch18:        drm-gcc-16.2.0-aarch64-variant-pcs-elf.patch
# Patch18 SHA256: 0d859560a57a0261cb39a387676d8192239ee14823c000b967dca45fd3e7593c
Patch19:        drm-gcc-16.2.0-darwin-scanasm-calls.patch
# Patch19 SHA256: f264d7dea9aa20ec740de92c4bfb4a8d48726f1a4d56193408702cd4024ea1b8
Patch20:        drm-gcc-16.2.0-darwin-sve-pcs-return.patch
# Patch20 SHA256: 2694fcc5e7f3643486c3dd07527aceb4033682c97df2928d2d1f4e28e6e50862
Patch21:        drm-gcc-16.2.0-aarch64-sve-big-endian.patch
# Patch21 SHA256: 48e5707a40dddb3a01358aa1e696d897471e5596bf39a721b874edbd6ec09503
Patch22:        drm-gcc-16.2.0-darwin-sve-pcs-varargs.patch
# Patch22 SHA256: 42e3b8f376672330795ad1f76b8d9e002f228e4ff3d663ce06432a1b64770b28
Patch23:        drm-gcc-16.2.0-darwin-sve-pcs-stack-clash.patch
# Patch23 SHA256: 155a3aa711ce0ee4d1c400d7ef8123bcab8ec40c0bb66033cb67bcc9abeabf12
Patch24:        drm-gcc-16.2.0-darwin-sve-pcs-saves.patch
# Patch24 SHA256: b09da55fa73a42b71d1db54af0ffa27e74247d399a55406d66cf008f5361b700
Patch25:        drm-gcc-16.2.0-aarch64-sve-big-endian-tests.patch
# Patch25 SHA256: bd0b8f1ea082f224d2a200a38bab8055ebb45bd5ed272cf408ea6e7a5b7e36ca
Patch26:        drm-gcc-16.2.0-aarch64-sve-ilp32.patch
# Patch26 SHA256: fabb769d185a1411e2b1cd4c3cf67102604fcda396823d914acaa7aa7c21ad61
Patch27:        drm-gcc-16.2.0-darwin-sve-extract.patch
# Patch27 SHA256: b20b4d4972c439beb96807a1b6a0fce82137cae5828d99237b7ce1930eefe715
Patch28:        drm-gcc-16.2.0-darwin-scanasm-tailcalls.patch
# Patch28 SHA256: 31b9f3b5d6a34d0c7fdaa4b527630f33b922bffbe8ece2b78cf1191fb6ae7205
Patch29:        drm-gcc-16.2.0-darwin-neon-int64.patch
# Patch29 SHA256: bb1c32fd338149d11998353c2695ce6af14a874bb37ce6a1b90511c8826748d4
Patch30:        drm-gcc-16.2.0-aarch64-big-endian-tests.patch
# Patch30 SHA256: 1e80d5e4908b9b1178fbb565d49c4750ded48e0d38bd1fbcb5b6639ac373f373
Patch31:        drm-gcc-16.2.0-darwin-sve-dwarf-bit-stride.patch
# Patch31 SHA256: a8f58d40667ef850639cbdf72ded18156a5ec6d8b0754e4889a4ee2754de4a9f
Patch32:        drm-gcc-16.2.0-darwin-sve-peel-ind.patch
# Patch32 SHA256: 04108be1740879468da40bf606cc8c527ede0e3200a0a483af63c5df8ca364cf
Patch33:        drm-gcc-16.2.0-aarch64-pr122069-unsigned-char.patch
# Patch33 SHA256: bb0b5ad99dcaea0629b7b6dc8d3dc2e68a22bad50320df6aecdd31765c843e63
Patch34:        drm-gcc-16.2.0-darwin-advsimd-complex.patch
# Patch34 SHA256: bc2c8dd430541255d17ef6975fe779ec4ced91540ff2c98727c8ed2d0327f39b
Patch35:        drm-gcc-16.2.0-aarch64-advsimd-lto.patch
# Patch35 SHA256: 4621ba4ab632aeb283fbcf25acdaed58fb368b3885d082b50aaf2460458c44b4
Patch36:        drm-gcc-16.2.0-aarch64-bfcvt-nosimd.patch
# Patch36 SHA256: f7c6f5fc650e4b186475a4a4e6b7f63e66e98e398f698c2cbd029882197968f7

Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-gmp
Requires:       drm-mpfr
Requires:       drm-mpc
Requires:       drm-isl
Requires:       drm-zlib
Requires:       drm-zstd
Requires:       drm-libiconv
BuildRequires:  daruma-base-system
BuildRequires:  drm-gmp
BuildRequires:  drm-mpfr
BuildRequires:  drm-mpc
BuildRequires:  drm-isl
BuildRequires:  drm-zlib
BuildRequires:  drm-zstd
BuildRequires:  drm-libiconv
BuildRequires:  drm-m4
BuildRequires:  drm-bison
BuildRequires:  drm-texinfo
BuildRequires:  drm-dejagnu
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}
Provides:       gcc = %{version}-%{release}
Provides:       gcc-c++ = %{version}-%{release}
Provides:       gcc-fortran = %{version}-%{release}

%description
Native GNU C, C++, Objective-C, Objective-C++ and Fortran compilers
for Apple Silicon. Versioned commands coexist with Apple Clang and
the system linker, assembler, SDK, and libSystem.

The Stage 3 package uses a full three-stage native compiler bootstrap,
starting with Apple Clang and comparing the resulting GCC stages. Daruma
supplies the numerical and compression libraries, GNU Make, M4, Bison,
Texinfo and DejaGnu. Apple Flex, Expect and Tcl are temporary host tools.
Native language support and clean build validation are deferred to
subsequent Daruma stages.

%prep
%setup -q -n gcc-%{version}
%patch -P 0 -p1
%patch -P 1 -p1
%patch -P 2 -p1
%patch -P 3 -p1
%patch -P 4 -p1
%patch -P 5 -p1
%patch -P 6 -p1
%patch -P 7 -p1
%patch -P 8 -p1
%patch -P 9 -p1
%patch -P 10 -p1
%patch -P 11 -p1
%patch -P 12 -p1
%patch -P 13 -p1
%patch -P 14 -p1
%patch -P 15 -p1
%patch -P 16 -p1
%patch -P 17 -p1
%patch -P 18 -p1
%patch -P 19 -p1
%patch -P 20 -p1
%patch -P 21 -p1
%patch -P 22 -p1
%patch -P 23 -p1
%patch -P 24 -p1
%patch -P 25 -p1
%patch -P 26 -p1
%patch -P 27 -p1
%patch -P 28 -p1
%patch -P 29 -p1
%patch -P 30 -p1
%patch -P 31 -p1
%patch -P 32 -p1
%patch -P 33 -p1
%patch -P 34 -p1
%patch -P 35 -p1
%patch -P 36 -p1

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
unset LD MACOSX_DEPLOYMENT_TARGET
export CC=/usr/bin/clang
export CXX=/usr/bin/clang++
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g0"
export CXXFLAGS="-O2 -g0"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-L%{_libdir} -Wl,-headerpad_max_install_names"
export CFLAGS_FOR_TARGET="-O2 -g0"
export CXXFLAGS_FOR_TARGET="-O2 -g0"
export FFLAGS_FOR_TARGET="-O2 -g0"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export MAKEINFO="%{_bindir}/makeinfo"
export M4="%{_bindir}/m4"
export BISON="%{_bindir}/bison"
export FLEX=/usr/bin/flex

test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT"
test -x "$MAKEINFO"
test -x "$FLEX"

darwin_major="$(/usr/bin/uname -r | cut -d. -f1)"
target="aarch64-apple-darwin$darwin_major"

# GCC recommends a separate object tree, outside the source tree.
srcdir="$(pwd -P)"
mkdir -p ../gcc-obj
cd ../gcc-obj
%if 0%{?daruma_resume_gcc}
# Local recovery only: requires --noprep and an already verified full bootstrap.
# The build must have reached stage 3 and passed GCC's stage comparison.
test -f Makefile
test -f config.status
test "$(cat stage_last)" = stage3
test -f compare
test ! -e .bad_compare
for program in xgcc cc1 cc1plus f951; do
    test -x "gcc/$program"
done
echo "Resuming the completed GCC bootstrap; install and tests still run."
%else
"$srcdir/configure" \
    --build="$target" \
    --host="$target" \
    --target="$target" \
    --prefix="%{_prefix}" \
    --bindir="%{_bindir}" \
    --libdir="%{gcc_runtime_dir}" \
    --libexecdir="%{gcc_libexec_dir}" \
    --mandir="%{_mandir}" \
    --infodir="%{_datadir}/info" \
    --with-sysroot="$SDKROOT" \
    --with-gmp="%{_prefix}" \
    --with-mpfr="%{_prefix}" \
    --with-mpc="%{_prefix}" \
    --with-isl="%{_prefix}" \
    --with-zstd="%{_prefix}" \
    --with-system-zlib \
    --with-libiconv-prefix="%{_prefix}" \
    --with-gcc-major-version-only \
    --program-suffix=-%{gcc_major} \
    --with-pkgversion="Daruma GCC %{version}-%{release}" \
    --enable-languages=c,c++,objc,obj-c++,fortran \
    --enable-checking=release \
    --disable-multilib \
    --enable-bootstrap \
    --disable-nls

# A conservative job count protects the local 24 GiB host from memory pressure.
%{__make} -j4 bootstrap \
    BOOT_CFLAGS="-O2 -g0" \
    BOOT_LDFLAGS="-Wl,-headerpad_max_install_names" \
    LDFLAGS_FOR_TARGET="-Wl,-headerpad_max_install_names"
%endif

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export MAKEINFO="%{_bindir}/makeinfo"
srcdir="$(pwd -P)"
cd ../gcc-obj
%{__make} install DESTDIR="%{buildroot}" \
    BOOT_CFLAGS="-O2 -g0" \
    BOOT_LDFLAGS="-Wl,-headerpad_max_install_names" \
    LDFLAGS_FOR_TARGET="-Wl,-headerpad_max_install_names"

rm -f "%{buildroot}%{_datadir}/info/dir"
test -x "%{buildroot}%{_bindir}/gcc-%{gcc_major}"
test -x "%{buildroot}%{_bindir}/g++-%{gcc_major}"
test -x "%{buildroot}%{_bindir}/gfortran-%{gcc_major}"
# Do not install unversioned gcc, cc, c++, g++ or cpp.
for cmd in gcc cc c++ g++ cpp; do
    test ! -e "%{buildroot}%{_bindir}/$cmd"
    test ! -L "%{buildroot}%{_bindir}/$cmd"
done

# gfortran is unambiguous: macOS supplies no native Fortran driver.
if [ ! -e "%{buildroot}%{_bindir}/gfortran" ] && [ ! -L "%{buildroot}%{_bindir}/gfortran" ]; then
    ln -s "gfortran-%{gcc_major}" "%{buildroot}%{_bindir}/gfortran"
fi

/usr/bin/install -d "%{buildroot}%{gcc_docdir}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 "$srcdir"/README* \
    "%{buildroot}%{gcc_docdir}/"
/usr/bin/install -m 0644 "$srcdir"/COPYING* \
    "%{buildroot}%{_defaultlicensedir}/%{name}/"

cd "$srcdir"

# Match RPM's Libtool archive removal policy using BSD-compatible options.
# Remove symlinks before regular files; never touch static .a archives.
for filetype in l f; do
    find "%{buildroot}" -type "$filetype" -name '*.la' \
        -exec /usr/bin/grep -Fq '.la - a libtool library file' {} \; \
        -exec /bin/rm -f {} \;
done

# A resumed build must not reuse a manifest from an earlier install.
rm -f gcc.files gcc-staged.paths

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export EXPECT=/usr/bin/expect
export TCLSH=/usr/bin/tclsh

# Generate the manifest after RPM post-processing (e.g. man/info compression).
# Capture GCC's target-dependent payload without owning shared FHS parents.
# Stage 6 will replace this monolithic manifest with ABI-specific subpackages.
find "%{buildroot}" ! -type d -print | LC_ALL=C sort > gcc-staged.paths
: > gcc.files
while IFS= read -r staged; do
    path="${staged#%{buildroot}}"
    case "$path" in
        "%{gcc_docdir}/"*|"%{_defaultlicensedir}/%{name}/"*) continue ;;
        "%{_bindir}/"*|"%{_libdir}/gcc/"*|"%{gcc_libexec_dir}/gcc/"*|"%{_includedir}/"*|"%{_datadir}/info/"*|"%{_mandir}/"*|"%{_datadir}/gcc/"*|"%{_datadir}/gcc-%{gcc_major}/"*|"%{_datadir}/gcc-%{version}/"*) ;;
        *) echo "Unexpected GCC payload: $path" >&2; exit 1 ;;
    esac
    printf '%%s\n' "$path" >> gcc.files
done < gcc-staged.paths
test -s gcc.files
# Register package-private directories, leaving shared FHS parents alone.
for subtree in "%{gcc_runtime_dir}" "%{gcc_libexec_dir}/gcc" \
    "%{_includedir}/c++/%{gcc_major}" "%{_datadir}/gcc-%{gcc_major}" "%{_datadir}/gcc-%{version}"; do
    if [ -d "%{buildroot}$subtree" ]; then
        find "%{buildroot}$subtree" -type d | LC_ALL=C sort | while IFS= read -r dir; do
            printf '%%s %%s\n' '%%dir' "${dir#%{buildroot}}"
        done >> gcc.files
    fi
done

cd ../gcc-obj

# Run the complete supported native suite. Do not silently hide failures.
test_status=0
%{__make} -k -j4 check RUNTEST="%{_bindir}/runtest" \
    BOOT_CFLAGS="-O2 -g0" \
    BOOT_LDFLAGS="-Wl,-headerpad_max_install_names" \
    LDFLAGS_FOR_TARGET="-Wl,-headerpad_max_install_names" || test_status=$?
find . -name '*.sum' -type f | LC_ALL=C sort > daruma-test-files
test -s daruma-test-files
summary="%{buildroot}%{gcc_docdir}/testsuite-summary.txt"
: > "$summary"
while IFS= read -r testfile; do
    echo "$testfile" >> "$summary"
    /usr/bin/grep -E '^# of |^(FAIL|UNRESOLVED|ERROR):' "$testfile" >> "$summary" || :
done < daruma-test-files
cat "$summary"
test "$test_status" -eq 0
if /usr/bin/grep -Eq '^# of (unexpected failures|unresolved testcases|unexpected successes)[[:space:]]+[1-9][0-9]*|^(FAIL|UNRESOLVED|ERROR):' "$summary"; then
    echo "GCC test results need review before this RPM is accepted." >&2
    exit 1
fi

# Inspect the staged native tools and dynamic libraries, including rpaths.
for program in gcc g++ gfortran; do
    test "$(/usr/bin/lipo -archs "%{buildroot}%{_bindir}/$program-%{gcc_major}")" = arm64
done
find "%{buildroot}%{_prefix}" -type f \( -name '*.dylib' -o -perm -111 \) -print > daruma-macho-candidates
while IFS= read -r binary; do
    if /usr/bin/otool -L "$binary" > daruma-linkage 2>/dev/null; then
        # otool's heading contains the staged filename, not a dependency.
        /usr/bin/sed '1d' daruma-linkage > daruma-dependencies
        /usr/bin/otool -l "$binary" | /usr/bin/grep -E '^[[:space:]]*path ' >> daruma-dependencies || :
        if /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/' daruma-dependencies; then
            echo "Unexpected dependency or rpath in $binary" >&2
            cat daruma-dependencies >&2
            exit 1
        fi
    fi
done < daruma-macho-candidates

%files -f gcc.files
%defattr(-,root,wheel,-)
%doc %{gcc_docdir}/
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING*
