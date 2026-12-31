# Verification of the isolated A012 release

From this directory with SciPy, NumPy, and the existing engine and audit code on PYTHONPATH, use

    export PYTHONPATH="$PWD/../../gfd-engine:$PWD/../chirality-audit"
    export OPENBLAS_NUM_THREADS=1
    python -B replicate.py tighter 2e-12 500
    python -B replicate.py looser 2e-10 500
    python -B compare.py
    python -B replicate.py fine 2e-12 300 .005
    python -B checkfine.py
    python -B roots.py

The reference ../tank/base.csv comes from late.js. The independent audits use DOP853 and the Python reconstruction of the 134-coordinate matrix. Compare the 11 scalar diagnostics on identical grids. The flags require both caps to have all edges oriented in one common direction and three net currents A→core, waist and core→B to have matching signs above the stated threshold. The direct chamber bond sum can have the opposite sign and larger magnitude. Report times as detections at the chosen sampling, not onsets. roots.py additionally checks zero crossings of the core power derivative and is sensitive to very short simultaneous alignments. These instantaneous measurements cannot establish sustained flow or travel of a single packet.
