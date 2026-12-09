#!/usr/bin/env bash
# Convert every PDF in lit/pdfs to lit/converted with page markers.
# Text-layer PDFs go through convert_pdf.py; scanned ones fall back to hosted OCR.
cd "$HOME/Documents/thesis_template" || exit 1
for pdf in lit/pdfs/*.pdf; do
  base=$(basename "$pdf" .pdf)
  out="lit/converted/$base.md"
  if [ -f "$out" ] && ! grep -q 'not converted' "$out"; then
    echo "skip  $base (already converted)"; continue
  fi
  echo "start $base $(date +%T)"
  if uv run .claude/skills/lit-review/scripts/convert_pdf.py "$pdf" "$out"; then
    echo "done  $base (text layer)"
  else
    echo "ocr   $base (scanned pages, retrying with hosted OCR) $(date +%T)"
    if uv run .claude/skills/lit-review/scripts/convert_pdf_ocr.py "$pdf" "$out"; then
      echo "done  $base (OCR)"
    else
      echo "FAIL  $base (some pages unreadable even with OCR)"
    fi
  fi
done
echo "ALL DONE $(date +%T)"
