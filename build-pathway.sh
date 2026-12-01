#!/bin/sh
set -eu

root=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
output=${1:-"$root/_site/index.html"}
mkdir -p -- "$(dirname -- "$output")"
stage=$(mktemp -d "$(dirname -- "$output")/.pathway.XXXXXX")
trap 'rm -f "$stage/index.html"; rmdir "$stage"' EXIT

pandoc "$root/README.md" -f gfm+tex_math_dollars -t html5 --mathml --standalone \
  --lua-filter="$root/pathway-map.lua" --template="$root/pathway.template.html" \
  --metadata "revision=$(git -C "$root" rev-parse HEAD)" -o "$stage/index.html"
mv -f -- "$stage/index.html" "$output"
