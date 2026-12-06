#!/bin/sh
# Usage: sh list-templates.sh <project-dir>
# Lists template and translation files by extension. Read-only, no network.
set -eu
dir=${1:-}
if [ -z "$dir" ] || [ ! -d "$dir" ]; then
  echo "usage: list-templates.sh <project-dir>" >&2
  exit 2
fi
list=$(find "$dir" \( -name node_modules -o -name .git -o -name dist -o -name build \) -prune -o -type f \
  \( -name '*.html' -o -name '*.htm' -o -name '*.jsx' -o -name '*.tsx' -o -name '*.vue' -o -name '*.svelte' \
     -o -name '*.json' -o -name '*.po' -o -name '*.arb' -o -name '*.xliff' -o -name '*.xlf' \) -print | LC_ALL=C sort)
count=0
echo "templates:"
for ext in html htm jsx tsx vue svelte; do
  for f in $(printf '%s\n' "$list" | grep "\.$ext\$" || true); do
    echo "  $f"
    count=$((count + 1))
  done
done
echo "translations:"
for ext in json po arb xliff xlf; do
  for f in $(printf '%s\n' "$list" | grep "\.$ext\$" || true); do
    echo "  $f"
    count=$((count + 1))
  done
done
echo "locale folders:"
for d in $(find "$dir" -type d \( -name locales -o -name locale -o -name i18n -o -name lang -o -name translations \) -print | LC_ALL=C sort); do
  echo "  $d"
done
echo "total: $count"
exit 0
