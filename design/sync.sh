#!/usr/bin/env bash
# Copy the design system's stylesheets into another site, stamped with the commit they came from.
# Usage: design/sync.sh <dest dir> [file ...]   (files default to tokens.css)
# e.g.   design/sync.sh ../redex/bin/page
#        design/sync.sh ../somesite/assets tokens.css krukah.css
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
dest="${1:?usage: design/sync.sh <dest dir> [file ...]}"
shift
files=("${@:-tokens.css}")
[[ ${#files[@]} -gt 0 ]] || files=(tokens.css)
rev="$(git -C "$here" rev-parse --short HEAD)"
dirty="$(git -C "$here" status --porcelain -- . | head -c1)"
mkdir -p "$dest"
for f in "${files[@]}"; do
  {
    printf '/* Copied from krukah/design/%s at %s%s by design/sync.sh; change it there, not here. */\n' \
      "$f" "$rev" "${dirty:+ (uncommitted)}"
    cat "$here/$f"
  } >"$dest/$f"
  echo "wrote $dest/$f"
done
