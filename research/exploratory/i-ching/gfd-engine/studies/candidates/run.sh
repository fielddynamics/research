#!/bin/sh
set -eu
# Run this script from the v28 engine source folder.
export PYTHONPATH="$PWD"
export OPENBLAS_NUM_THREADS=1
for name in matched28 priority28 selection28 lift28; do
    python -B "$(dirname "$0")/$name.py"
done
