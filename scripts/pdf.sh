#!/usr/bin/env bash
# Genera temas/pdf/tema-NN.pdf a partir de temas/tema-NN.md (pandoc + Chrome sin interfaz).
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p temas/pdf
tmp=$(mktemp -d)
for md in temas/tema-*.md; do
  base=$(basename "$md" .md)
  title=$(head -1 "$md" | sed 's/^# //')
  grep -v -e '^\[← Los 30 temas\]' -e '^\[Descargar en PDF\]' -e '^\*Índice y estructura' "$md" > "$tmp/$base.md"
  pandoc "$tmp/$base.md" -f gfm -t html5 -s --metadata pagetitle="$title" --css "$PWD/scripts/pdf.css" --embed-resources -o "$tmp/$base.html" 2>/dev/null \
    || pandoc "$tmp/$base.md" -f gfm -t html5 -s --metadata pagetitle="$title" -c "$PWD/scripts/pdf.css" -o "$tmp/$base.html"
  google-chrome --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer --print-to-pdf="temas/pdf/$base.pdf" "file://$tmp/$base.html" >/dev/null 2>&1
  echo "temas/pdf/$base.pdf"
done
rm -rf "$tmp"
