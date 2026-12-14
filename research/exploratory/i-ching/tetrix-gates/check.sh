#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
export SOURCE_DATE_EPOCH=1797206400
python -B hexagrams.py >geometry.txt
python -B gates.py >>geometry.txt
python -B local.py >local.txt
python -B forecast.py >forecast.txt
python -B plot.py
cat geometry.txt forecast.txt
