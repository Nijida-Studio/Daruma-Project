#!/bin/sh
# GNU tools and extensions, ODTS #130, #131, #142. Run at the end of %install with objects in place.
set -eu
root=$1
prefix=$2
dest=$3
test -n "$root" && test -d "$root$prefix"
symbols="$root$dest/symbols"
sources="$root$dest/source"
mkdir -p "$symbols" "$sources"
# Only regular files. Do not follow aliases into the installed system.
find "$root$prefix" -type f \( -perm -100 -o -name '*.dylib' -o -name '*.so' \) > .daruma-files
count=0
while IFS= read -r file; do
    case "$(/usr/bin/file -b "$file")" in
        Mach-O*) ;;
        *) continue ;;
    esac
    bundle="$symbols/${file##*/}.dSYM"
    if test -e "$bundle"; then
        bundle="$symbols/${file#"$root$prefix/"}.dSYM"
        mkdir -p "${bundle%/*}"
    fi
    /usr/bin/dsymutil "$file" -o "$bundle"
    uuid=$(/usr/bin/dwarfdump --uuid "$file" | awk '{print $2}')
    test -n "$uuid"
    test "$uuid" = "$(/usr/bin/dwarfdump --uuid "$bundle" | awk '{print $2}')"
    /usr/bin/dwarfdump --debug-info "$bundle" | grep -q DW_TAG_compile_unit
    count=$((count+1))
done < .daruma-files
test "$count" -gt 0
# Include generated sources as well as the patched upstream files.
find . -type f \( -name '*.c' -o -name '*.cc' -o -name '*.cpp' -o -name '*.hh' -o -name '*.y' -o -name '*.l' -o -name '*.hpp' -o -name '*.h' -o -name '*.inc' -o -name '*.def' -o -name '*.S' -o -name '*.inl' \) -print > .daruma-sources
test -s .daruma-sources
/usr/local/bin/bsdtar -cf .daruma-source.tar -T .daruma-sources
/usr/local/bin/bsdtar -xf .daruma-source.tar -C "$sources"
