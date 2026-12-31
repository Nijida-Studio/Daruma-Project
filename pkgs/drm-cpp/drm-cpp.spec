# Daruma — a Nijida Studio project
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #166
# https://github.com/Nijida-Studio/Daruma-Project/issues/166
Name:           drm-cpp
Version:        16
Release:        1
Summary:        Unversioned Daruma C preprocessor provider
License:        Apache-2.0
URL:            https://daruma.nijida.de/
BuildArch:      noarch
Requires:       daruma-skeleton
Requires:       drm-gcc >= 16
Requires:       drm-gcc < 17
Requires:       %{_bindir}/cpp-16
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-gcc >= 16
BuildRequires:  drm-gcc < 17
Provides:       cpp = %{version}

%description
Optional Daruma-managed unversioned cpp command for tools expecting that
name. It selects the installed Daruma GCC 16 C preprocessor by a relative
symbolic link and leaves Apple's /usr/bin/cpp untouched. The package does
not include or replace any compiler binary or change user PATH settings.
The provider major is explicit so a future GCC major cannot silently
leave the link dangling.

%prep
# All payload content is defined by this Daruma SPEC.

%build

%install
/usr/bin/install -d "%{buildroot}%{_bindir}"
/bin/ln -s cpp-16 "%{buildroot}%{_bindir}/cpp"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH SDKROOT CPPFLAGS CFLAGS
STAGED="%{buildroot}%{_bindir}/cpp"
test -L "$STAGED"
test "$(/usr/bin/readlink "$STAGED")" = cpp-16
test -x "%{_bindir}/cpp-16"
# Stage the actual RPM link with a private reference to its installed provider.
TESTDIR="$(/usr/bin/mktemp -d "${TMPDIR:-/private/tmp}/drm-cpp-check.XXXXXX")"
trap '/bin/rm -f "$TESTDIR/cpp" "$TESTDIR/cpp-16" "$TESTDIR/versioned.out" "$TESTDIR/unversioned.out"; /bin/rmdir "$TESTDIR"' EXIT
/bin/ln -s "%{_bindir}/cpp-16" "$TESTDIR/cpp-16"
/bin/cp -P "$STAGED" "$TESTDIR/cpp"
printf '#include <stdio.h>\n' | "%{_bindir}/cpp-16" > "$TESTDIR/versioned.out"
export PATH="$TESTDIR:$PATH"
test "$(command -v cpp)" = "$TESTDIR/cpp"
printf '#include <stdio.h>\n' | cpp > "$TESTDIR/unversioned.out"
/usr/bin/cmp "$TESTDIR/versioned.out" "$TESTDIR/unversioned.out"
printf 'PASS: original unversioned stdio.h probe and identical versioned output\n'

%files
%defattr(-,root,wheel,-)
%{_bindir}/cpp
