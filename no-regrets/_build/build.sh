#!/usr/bin/env bash
# Build the mccfr atlas into no-regrets/{atlas.html,data.json}, from a checkout of krukah/nlhe: its workspace holds
# mccfr's theory (as a dependency, in .lake/packages/mccfr) and nlhe's program and cast proofs (§15). The Pages
# workflow runs this on every deploy; the output is not committed.
# Usage: no-regrets/_build/build.sh [path to nlhe, default ../nlhe]
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
site="$(cd "$here/../.." && pwd)"
nlhe="$(cd "${1:-$site/../nlhe}" && pwd)"
mccfr="$nlhe/.lake/packages/mccfr"
out="$site/no-regrets"
mkdir -p "$out"
raw="$(mktemp)"
trap 'rm -f "$raw"' EXIT
(cd "$nlhe" && lake build Mccfr Compute Cast +Cast.Statement && lake env lean "$here/Extract.lean") | grep "^\[" >"$raw" # linters may print warnings around the JSON
python3 "$here/build.py" "$mccfr" "$nlhe" "$raw" "$out/data.json"
# index.html is a page body for the artifact host, which adds the document shell; a plain host needs it here.
# The site's skin swaps the fonts and palettes for the design system's: design/atlas.css (generated from
# design/tokens.json by design/build.py), then krukah.html.
fonts='https://fonts.googleapis.com/css2?family=Fragment+Mono:ital@0;1\&family=Newsreader:ital,opsz,wght@0,6..72,200..800;1,6..72,200..800\&display=swap'
{
  printf '<!doctype html>\n<html lang="en">\n<meta charset="utf-8">\n'
  printf '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
  sed "s#https://fonts.googleapis.com/css2?[^\"]*#$fonts#" "$here/index.html"
  printf '<style>\n'
  cat "$site/design/atlas.css"
  printf '</style>\n'
  cat "$here/krukah.html"
} >"$out/atlas.html"
echo "wrote $out/atlas.html and $out/data.json"
