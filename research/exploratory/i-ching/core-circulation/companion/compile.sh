#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
build=$(mktemp -d)
trap 'rm -f "$build"/book.{aux,log,out,pdf,toc}; rmdir "$build"' EXIT
for pass in 1 2; do
  pdflatex -output-directory="$build" -halt-on-error -interaction=nonstopmode book.tex
done
if grep -E 'Overfull|undefined references|undefined on input line' "$build/book.log"; then
  exit 1
fi
python -B audit.py "$build/book.pdf"
mv "$build/book.pdf" ../../GFD-Circulation-in-the-Octahedral-Core.pdf
