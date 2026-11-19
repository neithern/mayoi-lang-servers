#!/bin/sh
# Install the Vala and Swift language servers into Mayoi's plugins folder.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
DEST="${MAYOI_DATA_DIR:-$HOME/.mayoi}/plugins"
mkdir -p "$DEST"
for d in "$HERE"/vala "$HERE"/swift; do
  [ -f "$d/plugin.json" ] || continue
  name=$(basename "$d")
  rm -rf "$DEST/$name"
  cp -R "$d" "$DEST/$name"
  printf "  installed %s\n" "$name"
done
printf "\nRestart Mayoi, open a folder, then open a .vala or .swift file.\n"
