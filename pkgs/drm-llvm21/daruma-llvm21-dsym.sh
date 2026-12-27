#!/bin/sh
# Split and validate native LLVM's line-table dSYMs and mapped source paths.
set -eu
root=$1; prefix=$2; dest=$3
app="$root$prefix"; symbols="$root$dest/symbols"; sources="$root$dest/source"
test -d "$app"; mkdir -p "$symbols" "$sources"
find "$app" -type f \( -perm -100 -o -name '*.dylib' -o -name '*.so' \) > .daruma-llvm-images
count=0
while IFS= read -r image; do
  case "$(/usr/bin/file -b "$image")" in Mach-O*) ;; *) continue;; esac
  target="$symbols/${image#"$app/"}.dSYM"; mkdir -p "${target%/*}"
  /usr/bin/dsymutil "$image" -o "$target"
  uuid=$(/usr/bin/dwarfdump --uuid "$image" | awk '{print $2}')
  test -n "$uuid" && test "$uuid" = "$(/usr/bin/dwarfdump --uuid "$target" | awk '{print $2}')"
  /usr/bin/dwarfdump --debug-info "$target" | grep -q DW_TAG_compile_unit
  count=$((count+1))
done < .daruma-llvm-images
test "$count" -gt 0
printf 'Verified LLVM Mach-O/dSYM pairs: %s\n' "$count"
find . -type f \( -name '*.c' -o -name '*.cc' -o -name '*.cpp' -o -name '*.h' -o -name '*.hpp' -o -name '*.hh' -o -name '*.inc' -o -name '*.def' -o -name '*.td' -o -name '*.S' -o -name '*.s' -o -name '*.inl' -o -name '*.m' -o -name '*.mm' \) -print > .daruma-llvm-sources
/usr/local/bin/bsdtar -cf .daruma-llvm-source.tar -T .daruma-llvm-sources
/usr/local/bin/bsdtar -xf .daruma-llvm-source.tar -C "$sources"
