#!/bin/sh
# Split and verify upstream-generated Ruby dSYMs without treating DWARF payloads as executables.
set -eu
root=$1
prefix=$2
dest=$3
app="$root$prefix"
symbols="$root$dest/symbols"
sources="$root$dest/source"
test -d "$app"
mkdir -p "$symbols" "$sources"
find "$app" -type d -name '*.dSYM' -prune -print > .daruma-ruby-dsyms
while IFS= read -r bundle; do
  binary=${bundle%.dSYM}
  test -f "$binary"
  target="$symbols/${bundle#"$app/"}"
  mkdir -p "${target%/*}"
  test ! -e "$target"
  mv "$bundle" "$target"
done < .daruma-ruby-dsyms
find "$app" -type f \( -perm -100 -o -name '*.dylib' -o -name '*.bundle' \) > .daruma-ruby-images
count=0
while IFS= read -r image; do
  case "$(/usr/bin/file -b "$image")" in Mach-O*) ;; *) continue ;; esac
  target="$symbols/${image#"$app/"}.dSYM"
  if test ! -d "$target"; then
    mkdir -p "${target%/*}"
    /usr/bin/dsymutil "$image" -o "$target"
  fi
  image_uuid=$(/usr/bin/dwarfdump --uuid "$image" | awk '{print $2}')
  bundle_uuid=$(/usr/bin/dwarfdump --uuid "$target" | awk '{print $2}')
  test -n "$image_uuid" && test "$image_uuid" = "$bundle_uuid"
  /usr/bin/dwarfdump --debug-info "$target" | grep -q DW_TAG_compile_unit
  count=$((count+1))
done < .daruma-ruby-images
test "$count" -gt 0
printf 'Verified Ruby Mach-O/dSYM pairs: %s\n' "$count"
find . -type f \( -name '*.c' -o -name '*.cc' -o -name '*.cpp' -o -name '*.h' -o -name '*.hpp' -o -name '*.hh' -o -name '*.y' -o -name '*.l' -o -name '*.inc' -o -name '*.def' -o -name '*.S' -o -name '*.s' -o -name '*.inl' -o -name '*.rs' \) -print > .daruma-ruby-sources
test -s .daruma-ruby-sources
/usr/local/bin/bsdtar -cf .daruma-ruby-source.tar -T .daruma-ruby-sources
/usr/local/bin/bsdtar -xf .daruma-ruby-source.tar -C "$sources"
