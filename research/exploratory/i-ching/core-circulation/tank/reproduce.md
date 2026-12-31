# Reproduction

These runs use engine c62b0f7. Run these commands from core-circulation with Node, Python, NumPy 2, SciPy, SymPy and Matplotlib. Set the paths before changing directories.

    export OPENBLAS_NUM_THREADS=1
    export PYTHONPATH="$PWD/../gfd-engine:$PWD/chirality-audit"
    (cd ../gfd-engine && node ../core-circulation/tank/late.js base && node ../core-circulation/tank/late.js small .4 .00005 .000005 && node ../core-circulation/tank/late.js high .565)
    (cd tank && python -B tangent.py && python -B summarize.py && python -B joint.py && python -B plot.py)

The specialist README files give their commands. Data files are already included. Re-running commands overwrites generated measurements. The original archive is at https://github.com/fielddynamics/research/tree/0bbe2205855ad8dff7e9b822d5f5fa1b073569e8/research/exploratory/i-ching/gfd-engine.

The JS long runs record every 0.05 units. In order the columns are time, norm of the chamber inversion-odd projection, rotating power, core power, net current from A to core, core to B, negative to positive cap, direct A to B, minimum and maximum of the six cap currents in common XYZ order, power in A and the scalar contribution to waist flow. The reported maximum sampled energy or power drifts at integer times were 1.89e−11, 4.44e−11 and 3.69e−10 for base, small and high. A positive sample requires all six cap currents to agree in sign and all three through-currents to be positive. Negative reverses the through-currents. Either cap sense is permitted. Each required magnitude must exceed 10⁻⁸. No time interpolation is used in the baseline. The replication folder includes the separate event detector.

In the tangent files the columns are time, norm gain of the initial unit odd tangent, linearized waist current for that tangent and norm of the even core. The base perturbation's reduced odd amplitude is approximately √2 × 0.00005 before rescaling. Files nonlinear and refine have the even TIME perturbation, while unperturbed has only the stationary Pascal background.
