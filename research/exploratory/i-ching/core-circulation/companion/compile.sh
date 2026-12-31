#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
for pass in 1 2; do
  pdflatex -halt-on-error -interaction=nonstopmode book.tex
done
grep 'Output written' book.log
