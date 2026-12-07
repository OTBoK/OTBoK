#!/bin/sh
# Download every OTBoK content page from the old pmwiki site.
#
#   source/pmwiki/<Group>.<Name>.pmwiki   wiki source  (?action=source)
#   source/html/<Group>.<Name>.html       the page as pmwiki displays it
#
# The page list is source/pmwiki/pages.txt (one Group.Name per line).
# Run from the repo root:  sh tools/fetch.sh
set -eu

SITE="https://otbok.info/index.php"
LIST="source/pmwiki/pages.txt"
mkdir -p source/pmwiki source/html

while read -r page; do
  [ -n "$page" ] || continue
  # Names like Guilloché must be URL-encoded.
  n=$(printf '%s' "$page" | python3 -c 'import sys, urllib.parse; print(urllib.parse.quote(sys.stdin.read(), safe=".-"))')
  curl -sfL "$SITE?n=$n&action=source" -o "source/pmwiki/$page.pmwiki" || echo "FAILED source: $page"
  curl -sfL "$SITE?n=$n" -o "source/html/$page.html" || echo "FAILED page: $page"
  sleep 0.3   # be gentle with the old server
done < "$LIST"

echo "Downloaded $(ls source/html | wc -l | tr -d ' ') pages."
