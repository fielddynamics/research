# Decoded Velocity to Effective Mass

> **Visual research edition** · DOC-27 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/04-galactic-dynamics/02-decoded-velocity-to-effective-mass.md)
> This page is an expanded editorial reading of the source. The original page, with its full derivations, citations, HTML widgets and figures, is preserved unchanged below under [Original treatment](#original-treatment).

![Decoded Velocity to Effective Mass — explanatory diagram](../diagrams/04-galactic-dynamics/02-decoded-velocity-to-effective-mass.svg)

## Invert the spherical relation explicitly

At radius $r>0$ with circular velocity $v$, define $g=v^2/r$. The simple constitutive law implies $g_{\rm bar}=g^2/(a_0+g)$. The effective spherical baryonic mass is then

$$M_{\rm dec}(r)=\frac{r^2g_{\rm bar}}{G}=\frac{rv^4}{G(a_0r+v^2)}.$$

The original pipeline smooths the observed curve with a stated 6.2% Gaussian diffraction rule, interpolates onto a 500-point grid, decodes, then returns to observed radii. Treat the smoothing as a documented processing choice; preserve the raw velocities, exact kernel definition and its boundary handling for reproducibility. Report sensitivity to removing or varying the smoother.

## Validate independently

At fixed $r$, the logarithmic velocity sensitivity is $\partial\ln M/\partial\ln v=4-2v^2/(a_0r+v^2)$, ranging from 2 to 4. Small velocity errors are therefore amplified in the mass proxy. Propagate observational covariance, distance and inclination errors, and compare to independent photometry using consistent geometry. In a disk, effective spherical mass is not necessarily literal enclosed mass; use a forward acceleration proxy or full AQUAL solution to make the comparison well-defined.

A recovered velocity is a round-trip algebraic check only. The scientific test is the residual against independently observed baryonic structure.

## Formal proof foundations — November 2026

The spherical decoder is an exact algebraic consequence of the quasi-static field equation; this is an established mathematical result rather than a numerical inversion procedure. Its comparison against independent photometry is the observational test. Smoothing and effective spherical mass versus actual disk mass must remain explicit.

| Proof | Recorded checks | Result established |
|---|---:|---|
| [sst quasi static limit](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-quasi-static-limit/) | 26 | Under the stated SST reading, quasi-static AQUAL, forward and inverse spherical equations, BTFR, TetB share and gamma=1 follow. |
| [constitutive law tug of war](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-tug-of-war/) | 42 + Lean | Scalar share and exchange law, degree-one equivalence, quiet/drive/brake diagnostic, bound-law counterexample. |

## Research continuity

Related engine synthesis: **Constitutive law; snapshot accounting**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/04-galactic-dynamics/02-decoded-velocity-to-effective-mass.md) · Git blob `29f5f23c1953838b68516715d9c2073192e37589`. The original source is preserved; the proof foundations above distinguish established mathematical results, conditional theorems and remaining physical identification questions.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/04-galactic-dynamics/02-decoded-velocity-to-effective-mass.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

Interactive viewer for the GFD inverse mass decode pipeline.

The decode takes observed circular velocities and, using only the GFD interpolating function and Newton's constants, algebraically extracts the enclosed baryonic mass at each radius. No mass model is assumed, iterated, or optimised. The result can then be compared against independent photometric baryonic mass estimates.

### Pipeline

1. Observed velocities are smoothed with 6.2% Gaussian diffraction
2. The smoothed curve is interpolated onto a 500-point fine grid
3. The GFD interpolating function mu(x) = x/(x+1) is algebraically inverted
4. Decoded mass is interpolated back to observed radii

### Features

- Galaxy selector across the full SPARC catalog
- Decoded mass vs forward baryonic mass comparison
- Per-framework mass residuals (M_decoded - M_forward)
- Surface density and acceleration ratio profiles

### Scientific context

The decoded mass is the physical output of the inverse pipeline. If GFD correctly describes the gravitational dynamics, the decoded mass at each radius should match the baryonic mass inferred from photometry. The velocity match is by construction and is not the claim; the science is in the mass comparison.
