#!/bin/sh
set -eu

tools_dir=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
root=$(CDPATH='' cd -- "$tools_dir/.." && pwd)
output=${1:-"$root/_site/index.html"}
mkdir -p -- "$(dirname -- "$output")"
stage=$(mktemp -d "$(dirname -- "$output")/.pathway.XXXXXX")
trap 'rm -f "$stage/index.html"; rmdir "$stage"' EXIT

pandoc "$root/README.md" -f gfm+tex_math_dollars -t html5 --mathml --standalone \
  --lua-filter="$tools_dir/pathway-map.lua" --template="$tools_dir/pathway.template.html" \
  --metadata "title=Beal proof pathway" --metadata "revision=$(git -C "$root" rev-parse HEAD)" -o "$stage/index.html"
mv -f -- "$stage/index.html" "$output"
