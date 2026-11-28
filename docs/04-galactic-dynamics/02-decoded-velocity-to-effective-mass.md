# Decoded Velocity to Effective Mass

> **Visual research edition** · DOC-27 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/04-galactic-dynamics/02-decoded-velocity-to-effective-mass.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved unchanged below.

![Decoded Velocity to Effective Mass — explanatory diagram](../diagrams/04-galactic-dynamics/02-decoded-velocity-to-effective-mass.svg)

**In one paragraph.** Dark-matter halos and MOND both need a mass model before a rotation curve yields a mass. GFD does not. Its field equation inverts algebraically, so the observed velocities give the enclosed mass at every radius directly, with no model, no iteration and no optimisation. The decoder is an exact consequence of the field equation. Its scientific content is the comparison with photometry. That comparison measures TetB's strength in the galaxy's interior, so it reads drive, quiet or brake.

## The decoder

At radius $r$ with circular velocity $v$, set $g=v^2/r$. The constitutive law gives $g_{\rm bar}=g^2/(a_0+g)$, so

$$M_{\rm dec}(r)=\frac{r^2g_{\rm bar}}{G}=\frac{rv^4}{G(a_0r+v^2)}.$$

The [quasi-static proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-quasi-static-limit/) derives this from the covariant action. It is exact in spherical symmetry; in a disk it is the effective spherical mass.

## What the comparison measures

$$\frac{M_{\rm dec}}{M_{\rm phot}}=\frac{g+w}{g+a_0}\qquad(\text{tug-of-war proof, Theorem 3}).$$

| Result | TetB strength | Reading |
|---|---|---|
| $M_{\rm dec}=M_{\rm phot}$ | $w=a_0$ | quiet interior |
| $M_{\rm dec}>M_{\rm phot}$ | $w>a_0$ | drive |
| $M_{\rm dec}<M_{\rm phot}$ | $w<a_0$ | brake |

The denominator explains where this is visible. A given change in $w$ shifts the decode by tens of per cent in a galaxy's outskirts, and by parts in $10^7$ where the field is strong. The [decoding letter](../../papers/letter-decoding-mass-from-rotation-curves/) applies it: NGC 3198 tracks its baryons, and CamB brakes by 0.77 dex at 1.79 kpc.

## The pipeline

1. Smooth the observed velocities with a 6.2% Gaussian kernel.
2. Interpolate onto a 500-point grid.
3. Invert $\mu(x)=x/(x+1)$ algebraically.
4. Interpolate the decoded mass back to the observed radii.

The smoothing is a documented processing step. For reproducibility, keep the raw velocities, the exact kernel and its boundary handling, and report how the result changes when the smoother is varied or removed.

## Reading the uncertainties

At fixed $r$,

$$\frac{\partial\ln M_{\rm dec}}{\partial\ln v}=4-\frac{2v^2}{a_0r+v^2}\in[2,4],$$

so velocity errors are amplified two- to fourfold in mass. Propagate the velocity covariance and the distance and inclination errors. Simulate them before reading drive or brake at the extremes, because measurement error enters both sides and can mimic either. Compare against photometry with consistent geometry. The velocity round trip is exact by construction and is not itself evidence.

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [sst quasi static limit](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-quasi-static-limit/) | 26 | The exact spherical field equation, its forward solver and decoder, derived from the action. Also the BTFR, the TetB share, and $\gamma=1$. |
| [constitutive law tug of war](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-tug-of-war/) | 42 + Lean | $M_{\rm dec}/M_{\rm phot}=(g+w)/(g+a_0)$: quiet, drive and brake as TetB's measured strength against $a_0$. |

## Research continuity

Related engine synthesis: **Constitutive law; snapshot accounting**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/04-galactic-dynamics/02-decoded-velocity-to-effective-mass.md) · Git blob `29f5f23c1953838b68516715d9c2073192e37589`.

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
