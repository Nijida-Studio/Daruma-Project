# SPEC file for drm-lua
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
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #15
#   https://github.com/Nijida-Studio/Daruma-Project/issues/15

%global lua_abi 5.4

Name:           drm-lua
Version:        5.4.9
Release:        3
Summary:        Lua scripting language and embeddable shared library
License:        MIT
URL:            https://www.lua.org/
Source0:        https://www.lua.org/ftp/lua-%{version}.tar.gz
# Source0 SHA256: 2335b6c582a52654f94612bf10d2f4672805d05329aa6568b1d8cd9e5c6fb8e6

Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  %{__make}
BuildRequires:  %{__gzip}
BuildRequires:  %{__tar}

Provides:       lua = %{version}-%{release}
Provides:       lua5.4 = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%description
Lua is a lightweight, embeddable scripting language. This package provides
the Lua interpreter, bytecode compiler, versioned shared library, C API
headers and pkg-config metadata for Apple Silicon macOS. For the bootstrap
it retains the Lua 5.4 ABI and does not depend on GNU Readline.

%prep
%setup -q -n lua-%{version}

%build
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT/usr/include"

# Compile the upstream core and standard libraries as position-independent
# objects. Do not select the upstream macosx target, which enables readline.
%{__make} -C src -j"$(/usr/sbin/sysctl -n hw.logicalcpu)" \
    CC=%{__cc} SYSCFLAGS="-DLUA_USE_MACOSX" \
    MYCFLAGS="-O2 -arch arm64 -fPIC" \
    liblua.a lua.o luac.o

# The upstream Makefile builds a static archive. Turn it into a versioned
# Mach-O library and link both programs against that exact library.
%{__cc} -arch arm64 -dynamiclib \
    -Wl,-force_load,src/liblua.a \
    -install_name "%{_libdir}/liblua.%{lua_abi}.dylib" \
    -compatibility_version "%{lua_abi}" -current_version "%{version}" \
    -o "src/liblua.%{version}.dylib" -lm

%{__cc} -arch arm64 -o src/lua src/lua.o "src/liblua.%{version}.dylib" -lm
%{__cc} -arch arm64 -o src/luac src/luac.o "src/liblua.%{version}.dylib" -lm

%install
%{daruma_compilers}
/usr/bin/install -d "%{buildroot}%{_bindir}" \
    "%{buildroot}%{_libdir}/pkgconfig" \
    "%{buildroot}%{_includedir}/lua%{lua_abi}" \
    "%{buildroot}%{_mandir}/man1" \
    "%{buildroot}%{_defaultdocdir}/packages/%{name}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"

/usr/bin/install -m 0755 src/lua src/luac "%{buildroot}%{_bindir}/"
/usr/bin/install -m 0755 "src/liblua.%{version}.dylib" "%{buildroot}%{_libdir}/"
ln -s "liblua.%{version}.dylib" "%{buildroot}%{_libdir}/liblua.%{lua_abi}.dylib"
ln -s "liblua.%{lua_abi}.dylib" "%{buildroot}%{_libdir}/liblua.dylib"

/usr/bin/install -m 0644 src/lua.h src/luaconf.h src/lualib.h src/lauxlib.h src/lua.hpp \
    "%{buildroot}%{_includedir}/lua%{lua_abi}/"
/usr/bin/install -m 0644 doc/lua.1 doc/luac.1 "%{buildroot}%{_mandir}/man1/"
for documentation in doc/*.html doc/*.css doc/*.gif doc/*.png; do
    if [ -f "$documentation" ]; then
        /usr/bin/install -m 0644 "$documentation" "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
    fi
done
/usr/bin/awk '
    /^[[:space:]]*\* Copyright \(C\)/ { show=1 }
    show {
        if ($0 ~ /^[[:space:]]*\*+\/[[:space:]]*$/) exit
        sub(/^[[:space:]]*\* ?/, "")
        print
    }
' src/lua.h > "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"
test -s "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"

cat > "%{buildroot}%{_libdir}/pkgconfig/lua.pc" <<'PC'
prefix=%{_prefix}
exec_prefix=${prefix}
libdir=%{_libdir}
includedir=%{_includedir}/lua%{lua_abi}

Name: Lua
Description: Embeddable Lua scripting language
Version: %{version}
Libs: -L${libdir} -llua
Libs.private: -lm
Cflags: -I${includedir}
PC
ln -s lua.pc "%{buildroot}%{_libdir}/pkgconfig/lua%{lua_abi}.pc"

%check
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH

# Test the installed-layout binaries against the staged shared library.
export DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}"
lua="%{buildroot}%{_bindir}/lua"
luac="%{buildroot}%{_bindir}/luac"
"$lua" -E -e 'assert(_VERSION == "Lua 5.4"); assert(math.maxinteger == 9223372036854775807)'
printf 'return 6 * 7\n' > daruma-lua-test.lua
"$luac" -o daruma-lua-test.luac daruma-lua-test.lua
"$lua" -E -e 'assert(dofile("daruma-lua-test.luac") == 42)'
unset DYLD_LIBRARY_PATH

# Verify the public C API independently of the bundled interpreter.
cat > daruma-lua-test.c <<'C'
#include <lua.h>
#include <lauxlib.h>
#include <lualib.h>
int main(void) {
    lua_State *L = luaL_newstate();
    if (!L) return 1;
    luaL_openlibs(L);
    int status = luaL_dostring(L, "return 6 * 7");
    int failed = status != LUA_OK || lua_tointeger(L, -1) != 42;
    lua_close(L);
    return failed;
}
C
%{__cc} -arch arm64 \
    -I"%{buildroot}%{_includedir}/lua%{lua_abi}" \
    daruma-lua-test.c "%{buildroot}%{_libdir}/liblua.%{version}.dylib" \
    -o daruma-lua-test
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-lua-test

for binary in "$lua" "$luac" "%{buildroot}%{_libdir}/liblua.%{version}.dylib"; do
    test "$(/usr/bin/lipo -archs "$binary")" = arm64
    linked_libraries="$(/usr/bin/otool -L "$binary" | /usr/bin/sed '1d')"
    printf '%%s\n' "$linked_libraries"
    if printf '%%s\n' "$linked_libraries" | /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/'; then
        echo "Unexpected dependency: $binary" >&2
        exit 1
    fi
done
/usr/bin/otool -L "$lua" | /usr/bin/grep -F "%{_libdir}/liblua.%{lua_abi}.dylib"
/usr/bin/otool -L "$luac" | /usr/bin/grep -F "%{_libdir}/liblua.%{lua_abi}.dylib"

%files
%defattr(-,root,wheel,-)
%{_bindir}/lua
%{_bindir}/luac
%{_libdir}/liblua.dylib
%{_libdir}/liblua.%{lua_abi}.dylib
%{_libdir}/liblua.%{version}.dylib
%{_libdir}/pkgconfig/lua.pc
%{_libdir}/pkgconfig/lua%{lua_abi}.pc
%dir %{_includedir}/lua%{lua_abi}
%{_includedir}/lua%{lua_abi}/*.h
%{_includedir}/lua%{lua_abi}/lua.hpp
%{_mandir}/man1/lua.1*
%{_mandir}/man1/luac.1*
%doc %{_defaultdocdir}/packages/%{name}/
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE
