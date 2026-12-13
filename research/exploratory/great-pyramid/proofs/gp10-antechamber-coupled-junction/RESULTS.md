# GP-10 · Verification and numerical results

## Reproduction

```sh
python -m pip install -r requirements.txt
python -m pytest -q
python verify_gp10_antechamber_junction.py
python generate_figures.py
```

No external files, network calls or proprietary solvers are needed. `results/verify_output.txt` is the actual pytest run. `results/cutoffs.csv` lists the even and odd cutoffs at each refinement, `results/grooves.csv` the groove reflection and transmission with their bounds, and `results/summary.txt` the scalars quoted in the README. Randomised checks use fixed seeds.

**101 passed.** Three test files cover the section (`test_section.py`), the plane-wave networks (`test_networks.py`) and the junction and doorway (`test_junction.py`). The analytic proofs are in [GP-10](README.md); the tests alone cannot prove continuum statements, physical premises or original intent.

## Antechamber section

| Refinement | Cells | First non-constant even (Hz) | Second even (Hz) | First odd (Hz) |
|---:|---:|---:|---:|---:|
| 1 | 288 | 41.45642 | 89.83218 | 109.52957 |
| 2 | 1128 | 41.57054 | 90.41898 | 109.81613 |
| 3 | 2556 | 41.60524 | 90.55374 | 109.90325 |
| 4 | 4512 | 41.61800 | 90.60473 | 109.93860 |

The tensor grid has lines at x = ±W₁/2, ±W₂/2 and y = h_w, so the step is represented exactly at every level (GP-9's stepped gallery mesh does the same). Each cutoff rises monotonically and moves by at most 0.051 Hz from r = 3 to r = 4; these are convergence indicators, not certified continuum errors. Every level lies inside the analytic bounds f_e1 ≤ 48.7302 Hz and 103.8764 ≤ f_o1 ≤ 141.9509 Hz. Rectangular benchmarks (equal tiers) match the analytic Neumann eigenvalues to 2%.

The strongest statement does not need the solver: at least two even propagating modes, the constant one included, and no odd one, on 48.74–103.87 Hz. Between 90.60 and 103.87 Hz there are three even modes. Frequency compatibility does not imply excitation.

## Grooves

Plane-wave power reflected (R) and transmitted (T) by the three illustrative groove pairs, with the Theorem 2 bounds, from `results/grooves.csv`.

| f (Hz) | R segment | bound | R compliance | bound | T segment | lower bound |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 0.00100 | 0.00105 | 0.00029 | 0.00029 | 0.99900 | 0.99895 |
| 20 | 0.00349 | 0.00414 | 0.00116 | 0.00117 | 0.99651 | 0.99586 |
| 30 | 0.00616 | 0.00913 | 0.00257 | 0.00262 | 0.99384 | 0.99087 |
| 50 | 0.00712 | 0.02376 | 0.00684 | 0.00726 | 0.99288 | 0.97624 |
| 70 | 0.00203 | 0.04230 | 0.01261 | 0.01417 | 0.99797 | 0.95770 |
| 83.98 | 7.9 × 10⁻⁸ | 0.05589 | 0.01716 | 0.02031 | 0.99999992 | 0.94411 |
| 100 | 0.00294 | 0.07054 | 0.02253 | 0.02862 | 0.99706 | 0.92946 |
| 120 | 0.00959 | 0.08542 | 0.02891 | 0.04085 | 0.99041 | 0.91458 |

The segment model is the physical one for an open-faced groove (README, Theorem 2). At low frequency it reflects about 1.9² ≈ 3.6 times the power of the compliance-only model, because the reduced series inertance adds to the compliance at the same order. At 83.98 Hz, the first non-trivial Z₃ phase step, the segment reflection nearly vanishes: the Born null is a null of reflection. The compliance model does not reach it as closely because its elements are not small there (second-order terms). The bound is position-independent and loosens with frequency; actual reflection depends on positions and stays below 1% in this table for the segments.

Limitations: the groove dimensions and pitch are illustrative; the grooves sit in the lower tier only, which the one-dimensional model ignores; above about 41.6 Hz the Antechamber carries a second even mode, so the plane-wave model of the grooves is not complete there.

## Passages and chamber

| Quantity | Value |
|---|---:|
| Cutoff for any passage with both sides ≤ 48.6 in | 138.929 Hz |
| P₁ / P₂ cutoff (illustrative) | 157.023 / 160.761 Hz |
| First non-planar mode across P₂ at 50 / 81.81 Hz | 7.89 × 10⁻⁴ / 1.55 × 10⁻³ |
| King's Chamber first transverse cutoff (E–W) | 16.379 Hz |
| Doublets (2,2,k)/(4,1,k), k = 0..3 | 73.25, 78.91, 93.86, 114.52 Hz |
| Largest split allowed by ±0.12 in | 0.038, 0.036, 0.030, 0.025 Hz |
| \|g(2,2,k)/g(4,1,k)\|, illustrative doorway | 1.5859 for every k |

The doorway ratio depends strongly on the offset (figure 3): it diverges where I₄ vanishes (about 31 and 134 in) and dips toward zero where I₂ vanishes (about 82 in). The true offset (Petrie §§51–52) fixes which mode of each doublet is bright.

## Junction algebra

Random three-subdomain weighted graphs with the gallery–antechamber–chamber block structure (five seeds, six eigenvalues each) give a reduced secular matrix with relative smallest singular value at most 6.8 × 10⁻¹⁰ at the global eigenvalues and at least 4.85 × 10⁻² midway between them, a symmetric Antechamber map, a negative-definite dS/dλ and a mediator Cauchy–Schwarz ratio at most 0.9998. These verify the algebra of Theorem 4, not the aperture maps of the real chambers.
