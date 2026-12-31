#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
build=$(mktemp -d)
trap 'rm -f "$build"/{reading,proofs}.{aux,log,out,pdf,toc}; rmdir "$build"' EXIT
for edition in reading proofs; do
  input=book.tex
  if [ "$edition" = proofs ]; then input='\def\Proofs{1}\input{book.tex}'; fi
  for pass in 1 2 3; do
    pdflatex -output-directory="$build" -halt-on-error -interaction=nonstopmode -jobname="$edition" "$input"
  done
done
python -B audit.py "$build"
if [ "$#" -gt 0 ] && [ "$1" = --check ]; then exit 0; fi
mv "$build/reading.pdf" ../../GFD-Circulation-in-the-Octahedral-Core.pdf
mv "$build/proofs.pdf" ../../GFD-Circulation-in-the-Octahedral-Core-With-Proofs.pdf
