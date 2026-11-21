#!/bin/sh
# Install the Vala, Swift and Java language servers into Mayoi's plugins folder.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
DEST="${MAYOI_DATA_DIR:-$HOME/.mayoi}/plugins"
mkdir -p "$DEST"
for name in vala swift java; do
  d="$HERE/$name"
  [ -f "$d/plugin.json" ] || continue
  rm -rf "$DEST/$name"
  cp -R "$d" "$DEST/$name"
  printf "  installed %s\n" "$name"
done
printf "\nRestart Mayoi, open a folder, then open a .vala, .swift or .java file.\n"
