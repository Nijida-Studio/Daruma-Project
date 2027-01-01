#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
# Exact compiled library sources and Darwin symbols, not unrelated test sources.
set -eu
root=$1
dest=$2
lib="$root/usr/local/lib/libpopt.0.dylib"
symbol="$root$dest/symbols/libpopt.0.dylib.dSYM"
source="$root$dest/source"
test -f "$lib"; test ! -L "$lib"
mkdir -p "$root$dest/symbols" "$source/src"
/usr/bin/dsymutil "$lib" -o "$symbol"
uuid=$(/usr/bin/dwarfdump --uuid "$lib" | awk '{print $2}')
test -n "$uuid"
test "$uuid" = "$(/usr/bin/dwarfdump --uuid "$symbol" | awk '{print $2}')"
/usr/bin/dwarfdump --debug-info "$symbol" > daruma-popt-debug-info.log
# The library has five translation units; lookup3.c is included by poptint.c.
for f in popt.c poptparse.c poptconfig.c popthelp.c poptint.c; do
  grep -E "DW_AT_name.*[/\"]${f}\"" daruma-popt-debug-info.log >/dev/null
  install -m0644 "src/$f" "$source/src/$f"
done
for f in lookup3.c popt.h poptint.h system.h; do
  install -m0644 "src/$f" "$source/src/$f"
done
install -m0644 config.h "$source/config.h"
grep -F "$dest/source" daruma-popt-debug-info.log >/dev/null
printf 'Daruma Popt dSYM UUID %s; five library translation units/source mapping verified\n' "$uuid"
