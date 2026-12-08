#!/usr/bin/env bash
# Rebuild the Part B PDFs from their markdown sources after editing the .md files.
# Requires pandoc and a LaTeX install with xelatex (macOS: brew install pandoc; brew install --cask basictex).
# Run from anywhere:  bash Deliverables/build_pdfs.sh
set -euo pipefail
cd "$(dirname "$0")"
for doc in "Part B Mathematical Formulation Document" "Part B Customer Document"; do
  pandoc "$doc.md" -f markdown -o "$doc.pdf" --pdf-engine=xelatex \
    -V geometry:margin=1in -V fontsize=11pt -V linestretch=1.1 \
    -V colorlinks=true -V urlcolor=blue
  echo "built $doc.pdf"
done
