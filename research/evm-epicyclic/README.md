# Epicyclic EVM: one global epicycle series per signal

Research prototype for [`fielddynamics/evm`](https://github.com/fielddynamics/evm),
built on the repository's `de442s.bsp` (1849-12-26 to 2150-01-22 TDB).
Goal: minimum file size with sub-metre accuracy, and much faster runs.

RESULTS_TABLE

## Why the current EVM is large and slow

Measured on the kernel before changing anything:

1. **It fits redundant signals.** DE442s stores 14 Chebyshev segments, but
   199→1 and 299→2 are identically zero, and Earth→EMB is *exactly*
   −0.0123000370 × Moon→EMB (residual 3e-12 km over the span). Every one of
   the 105 reference pairs is a linear combination of **11 signals**:
   barycentres 1–9 and the Sun relative to the SSB, plus the geocentric Moon.
   EVM fits 14 targets, and its Earth−Sun target re-encodes both the 4,670 km
   lunar wobble and the Sun's reflex motion, which other targets also carry.
2. **It pays per FFT bin, not per physical line.** With a Hann window,
   Jupiter has only 63 spectral lines above 0.1 m in 300 years, the Sun 235,
   EMB 999, the Moon about 2,300. A rectangular-window FFT smears them over
   *every* bin (6,850 of 6,850 for Jupiter). EVM's periodic padding limits the
   smearing, but each kept bin still costs 52 bytes (uint32 bin plus six
   float64), and the span is cut into 102 independent pieces that each
   re-encode the same lines.
3. **float64 everywhere.** Sub-metre accuracy never needs 53-bit mantissas
   on small terms.

## The model: deferent + epicycles with slow epicycles

For one signal over the whole span, with s = (t − t_c)/h ∈ [−1, 1] and τ = t − t_c:

    r(t) = Σ_p c_p T_p(s)                                      deferent
         + Σ_j Σ_{p ≤ P_j} T_p(s) [a_jp cos ω_j τ + b_jp sin ω_j τ]   epicycles

* Each ω_j is an **epicycle** at a refined, off-grid frequency (no bins).
* T_p(s), p ≥ 1, are **slower epicycles riding on ω_j**. A degree-P
  Chebyshev modulation is the same thing as a cluster of sidebands too
  close to ω_j for 300 years to resolve. When an orbit *shifts*
  (precession, the ~900-year Jupiter–Saturn great inequality, tidal drift
  in the Moon's longitude), the shift is absorbed as slow modulation of an
  existing epicycle instead of new lines. This is the idea that "a shift
  is an epicycle at slower speed", made exact.
* The **deferent** T_p(s) carries content slower than the span resolves.

One series covers all 300 years. There are no segments and no joins, so
there are no join discontinuities.

## How it is fitted (and why it is fast)

| Step | Method | Why |
| --- | --- | --- |
| Discovery | Blackman–Harris (−92 dB) windowed, 4× zero-padded FFT of the residual; log-parabolic peak refinement | Each pass peels off two decades at once. The earlier Hann loop needed about 60 passes; this needs about 10. |
| Shift vs new line | A residual peak inside an epicycle's band raises that epicycle's modulation degree. Outside every band it becomes a new epicycle. | Implements "shift = slower epicycle" |
| Band ownership | Epicycles visited by radius; each claims ±BAND·(P+1) resolution widths; neighbours' degrees capped to the free gap | Removed a 2/3 rank deficit (Pluto: 2,099 → 605 columns, 36 s → 9 s) |
| Degree rule | P_j ≈ log10(radius / target) | Large epicycles need longer modulation to reach 1e-4 km |
| Least squares | Column-equilibrated Tikhonov QR (λ = 1e-13) with residual refinement | Signals span 13 decades (1e9 km to 1e-4 km). Rank truncation was discontinuous, and the ridge is smooth. |
| Ends of span | Extra samples at step/8 within 64 days of each end, plus 1,601 Chebyshev–Lobatto nodes | High-degree T_p vary fastest at the ends. Errors had concentrated in the first and last 16 days. |
| Large K | **Anchored** correction solves: carry the previous model and solve only for the residual, by streamed QR (K ≤ 6000) or LSQR on a float32 design | The anchor reduces dynamic range from 1e9 km to metres, so cheap solvers suffice and each discovery pass is a refinement step. Mars was stuck at 30 km without it. |

## Packing

* Frequencies: integers on a grid of res/2¹⁶ (res = 2π/span). After
  rounding, the coefficients are refit by anchored correction, so the
  rounding costs no accuracy.
* Coefficients: rounded to one absolute step q per signal. Every basis
  function is bounded by 1, so q bounds the error directly. q is found by
  bisection against a 0.225 m maximum on a selection grid.
* Zigzag varints in (degree, line) order, then LZMA.
* `epi/runtime.py` decodes and evaluates position and analytic velocity
  with the Python standard library alone.

## Validation protocol

* Truth: direct jplephem evaluation of the original kernel segments.
* Holdout: seeded uniform-random epochs over the full span (never on a
  training grid), both kernel endpoints, and 10,000 extra epochs within
  64 days of each end.
* All 14 NAIF targets are rebuilt from the 11 decoded signals. Local
  (catalogue reference), SSB, and all 105 pairwise errors are measured.
* Maxima are sampled maxima, not continuous bounds.

## Reproduce

```sh
# from the evm checkout's environment (numpy, scipy, jplephem)
python fit_signals.py --out fits 9 8 7 6 5 10 4 2 1 3 301   # per-signal eras from epi/eras.py
python quantize.py --fits fits --out packed 9 8 7 6 5 10 4 2 1 3 301
python evaluate_all.py --packed packed --out results.json
```

Run fits and quantization one at a time on a 15 GB machine: the
largest solves hold a ~4 GB design matrix. `EPI_QR_MEM` (bytes, default
5e9) caps the single-shot QR; above it the solver streams row chunks.
`epi/source.py` points at `/home/user/fielddynamics/evm/de442s.bsp`;
change `KERNEL` for another location.

## Files

| File | Purpose |
| --- | --- |
| `epi/source.py` | The 11 independent signals and the reconstruction of all 14 NAIF targets |
| `epi/fit.py` | Discovery, band ownership, deferent choice, Tikhonov QR, anchored solvers |
| `epi/eras.py` | Era boundaries, smooth C³ overlap blending, EPA1 container |
| `epi/codec.py` | EPI1 integer packing (NumPy) |
| `epi/runtime.py` | Standard-library decoder: position and analytic velocity, era blending |
| `fit_signals.py`, `fit_era.py` | Fitting drivers |
| `quantize.py` | Frequency rounding, anchored refit, step bisection, decoded holdout |
| `evaluate_all.py` | 14 targets, local/SSB/105-pair errors against the kernel |
