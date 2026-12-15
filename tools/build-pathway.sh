#!/bin/sh
set -eu

tools_dir=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
root=$(CDPATH='' cd -- "$tools_dir/.." && pwd)
output=${1:-"$root/_site/index.html"}
mkdir -p -- "$(dirname -- "$output")"
stage=$(mktemp -d "$(dirname -- "$output")/.pathway.XXXXXX")
trap 'rm -f "$stage/index.html" "$stage/diagram.md"; rmdir "$stage"' EXIT

# Keep the large graph out of the route tables on GitHub.
{
  printf '%s\n' '```mermaid'
  cat "$tools_dir/pathway.mmd"
  printf '\n%s\n' '```'
} > "$stage/diagram.md"

pandoc "$root/research/ROUTES.md" "$stage/diagram.md" -f gfm+tex_math_dollars -t html5 --mathml --standalone \
  --lua-filter="$tools_dir/pathway-map.lua" --template="$tools_dir/pathway.template.html" \
  --metadata "title=Map of the Beal search" --metadata "revision=$(git -C "$root" rev-parse HEAD)" -o "$stage/index.html"
mv -f -- "$stage/index.html" "$output"
