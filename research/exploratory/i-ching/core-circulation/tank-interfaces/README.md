# Native links mix chamber parity

The isolated cell inversion S swaps A with B and swaps the two triangular caps. A symmetric initial cell stays symmetric in isolation and has zero waist current. On an open diamond star, each neighbor starts empty. Let Bⱼ denote the 134 by 134 signed matrix from the center to neighbor j. The center receives its own signal through the kernel K = Σ BⱼᵀBⱼ at second order. K fails to commute with S. The map from even rotating sites to the odd rotating core via H K has rank two, where H is the isolated cell matrix. The signed Pascal background X alone cancels the first axial return H K X. This means a perturbation can reveal a parity coupling concealed by the symmetric background.

## Short-time sign test

Start with a real symmetric unit-amplitude tile pair u = A012+B012 without normalization, without background, and disable contact to isolate the link mechanism. Let the three positive and negative axial amplitudes be q+ and q−. The directly incident axial amplitude vanishes. In common XYZ order the cap averages and differences start as

    (q+ + q−)/2 = −a t²/2 + O(t³)
    (q+ − q−)/2 = i b t³/6 + O(t⁴)
    a = (4,4,−8)/3 + 4(1,1,1)/√6
    b = 13(−1,1,1)/(162√2).

Here a comes from H²u and b from the positive cap of (I−S)HKu/2. No phase is imposed. The six-edge sum from negative to positive cap is

    J = Im[(Σ q−)* (Σ q+) − q−† q+]
      = [a·b − 9 mean(a) mean(b)] t⁵ /6 + O(t⁷).

The leading coefficient −0.0561062233 was checked by matrix evolution at three short times, including −0.0561062211 at t = 0.0001. The direction reverses if the chamber orientation of all links reverses. This is a short-time response, with no steady pump inferred.

## Nonlinear test

Inspired by the spectrum scan, use r = 0.565 and start the center from rX + 10⁻⁴u/√2 with X = (χ,χ,0). Rescale to restore power 48r². The tiny seed is identical on both chambers and all initial currents vanish. Each site has native corners and unit contact strength. Integrate on open stars with 5, 17, 41 cells using the actual engine matrices and DOP853 with rtol 2×10⁻¹⁰ and atol 2×10⁻¹⁴. Measure every 0.05 over t in (0,80]. The waist uses all six axial links. The scalar contribution is removed separately to measure the rotating part. Require all six cap edges to carry common XYZ sign, and A→core, negative→positive waist, core→B to have common direction. Signs of swirl and of transfer may differ. Thresholds apply to all these tests.

| Cells | Cap co-rotation | Forward / reverse at 10⁻⁸ | Forward / reverse at 10⁻⁴ | Peak absolute waist |
|---:|---:|---:|---:|---:|
| 5 | 1163 | 18 / 5 | 5 / 4 | 0.01788 |
| 17 | 1210 | 9 / 19 | 1 / 5 | 0.001210 |
| 41 | 1197 | 14 / 14 | 4 / 5 | 0.001291 |

Removing the seed or disabling contacts leaves no simultaneous samples in five cells. At r = 0.40 the 5-cell test produced no such samples even through 160. In isolation an exact symmetry forbids a waist current for this launch. The computed isolation residual reaches 1.75×10⁻⁹ as roundoff grows. Conjugating all interfaces by S reverses the waist without reversing the common cap circulation, with waist discrepancy below 4×10⁻¹¹ in five cells. Tightening that run's tolerance to 2×10⁻¹² gives the same event counts. Peak power drift was below 3.1×10⁻⁹ for the 80-unit runs.

The experiment shows a mechanism for **transient** parity transfer. Opposite directions both occur, and the apparent preference is sensitive to the boundary. Current signs do not demonstrate a persistent drain or follow a packet through a unique route. Comparing events at neighboring times does not count independent trials. The load is an exploratory choice.

## Reproduction

Run here with the engine and chirality-audit folders on PYTHONPATH. Requires Node, NumPy, SciPy. The probe.py dependency is included here for convenience.

    export OPENBLAS_NUM_THREADS=1
    export PYTHONPATH=/path/to/gfd-engine
    python -B link.py
    python -B extend.py
    python -B -c 'from link import sim; sim(.565,T=80,depth=2); sim(.565,T=80,depth=3)'
    python -B check.py

CSV names are load, defect, duration, depth, contact and optional control. The controls include mirror, isolate and tighter. The script prints a zero mirror residual on import from the earlier probe.py. This checks local exchange, which differs from the chamber inversion S.
