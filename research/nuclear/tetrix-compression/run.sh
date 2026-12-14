#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export MPLCONFIGDIR="${MPLCONFIGDIR:-/tmp/tetrix-mpl}"
python -B 01_geometry.py
python -B 02_equilibrium.py
python -B 03_transport.py
python -B 03_certificate.py
(cd 04-resonance/clock && python -B echo.py)
python -B 04_resonance.py
python -B 04_bridge.py
python -B reference/tools/matched.py
python -B 05_masses.py
python -B 05_validation.py
python -B report.py
