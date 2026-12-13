# Radial Acceleration Relation

> **Visual research edition** · DOC-28 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/04-galactic-dynamics/03-radial-acceleration-relation.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved unchanged below.

![Radial Acceleration Relation — explanatory diagram](../diagrams/04-galactic-dynamics/03-radial-acceleration-relation.svg)

**In one paragraph.** Across rotationally supported galaxies, the observed acceleration follows the baryonic acceleration along one tight curve, the RAR (McGaugh, Lelli & Schombert 2016). GFD predicts that curve from one shared scale, $a_0$, with **nothing fitted per galaxy**:

| Relation | Galaxies | Points | Mean residual | Scatter |
|---|---:|---:|---:|---:|
| **GFD** | 164 | 3,284 | −0.027 dex | **0.181 dex** |
| McGaugh et al. empirical fit | 164 | 3,284 | −0.022 dex | 0.182 dex |

The table compares GFD's derived field equation with McGaugh et al.'s empirical fit, a different equation, and GFD matches its scatter (0.181 vs 0.182 dex) with no fitted function and nothing fitted per galaxy. Among MOND's interpolating functions, GFD's law coincides with the "simple" form, which MOND chose empirically and GFD derives.

A second test, which needs no value of $a_0$ at all, checks the law's *shape*. GFD's predicted slope misses the measured one by 0.053, against 0.102 for the standard MOND law, and GFD wins in every one of 200 resamplings. The test compares laws, so MOND's simple function, which shares GFD's curve, would score the same as GFD.

## The relation

At each radius, $g_{\rm obs}=v_{\rm obs}^2/r$, and $g_{\rm bar}$ is the Newtonian acceleration of the photometric mass. In units of $a_0$, $u=g_{\rm bar}/a_0$ and $w=g_{\rm obs}/a_0$:

$$u=\frac{w^2}{1+w},\qquad w=\frac{u+\sqrt{u^2+4u}}{2}.$$

The logarithmic slope runs from $\tfrac12$ (deep field, $u\ll1$) to 1 (Newtonian, $u\gg1$). GFD derives this curve, from exchange symmetry and degree one, and takes its field equation from the covariant action. MOND's empirically chosen "simple" function, with the same $a_0$, happens to give the same algebraic curve, so the RAR curve by itself cannot separate the two theories. The slope test below confirms GFD's law over MOND's standard function. What separates GFD from simple-function MOND are the net-field predictions, drive and brake, and Tully–Fisher evolution.

## Two tests on SPARC

**1. The curve.** The [SPARC letter](../../papers/letter-radial-acceleration-relation-sparc/) uses galaxies with quality flag Q ≤ 2. It fixes stellar mass-to-light ratios at 0.5 (disk) and 0.7 (bulge) at 3.6 μm, and $a_0\approx1.2\times10^{-10}$ m/s². The GFD scatter, 0.181 dex, matches the best empirical fit. In stacked residuals the simple law stays within ±0.05 dex over every bin. The standard MOND function and the bound law leave distinct residual shapes. Because $a_0$ is empirical, the shape of the residuals is the evidence, not their level. Reproduce it with `python sparc_rar.py --from-csv supplementary/sparc_rar.csv`.

**2. The shape, without $a_0$.** The [net-field rule](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/net-field-rule/) shows that the local RAR slope must equal

$$\frac{d\ln g_{\rm obs}}{d\ln g_{\rm bar}}=\frac{1}{2-\mu}.$$

Both sides are measured, so the test needs no value of $a_0$. On 163 SPARC galaxies, GFD's shape misses the measured slope by 0.053 and the standard law's by 0.102. GFD wins in all 200 resamplings of the galaxies.

## Doing it reproducibly

- Record the sample version, the quality cuts and the filtering. The original's "175 galaxies, about 2,700 points" is a historical approximate count; the current test uses 164 galaxies and 3,284 points.
- Compute residuals in $\log g$. Propagate the observational and baryonic-model uncertainties. Points within one galaxy are not independent when estimating significance.
- Compare residuals by radius, by galaxy and by acceleration regime.
- The spherical relation applied to disk components is the approximation used; a full 3D solve is a refinement.

The RAR curve fixes the law's shape, which GFD shares with MOND's simple function. What separates GFD from MOND is where $\mu$ acts (solar system, globular clusters, wide binaries), the drive/brake map across morphologies, and Tully–Fisher evolution with redshift.

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [constitutive law exchange symmetry](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-exchange-symmetry/) | 36 + Lean | Endpoint, exchange and degree one force $\mu=x/(1+x)$, the curve plotted here. Each premise is necessary. |
| [constitutive law tug of war](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-tug-of-war/) | 42 + Lean | $k=1$ is equivalent to flat curves and the BTFR. The bound law gives $\mu(1)=1/\varphi^2$, the 11.8% test. |
| [net field rule](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/net-field-rule/) | 122 + Lean | The slope $1/(2-\mu)$ needs no $a_0$, and GFD beats the standard law (0.053 against 0.102, 200/200 resamplings). The self-inverse flux exponent. Drained-only action. |

## Research continuity

Related engine synthesis: **Constitutive law; forward comparisons**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/04-galactic-dynamics/03-radial-acceleration-relation.md) · Git blob `8d53cfa52c23d18f1392d2ebb57884ea3f8bbe32`.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/04-galactic-dynamics/03-radial-acceleration-relation.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

The Radial Acceleration Relation (RAR) plots observed gravitational acceleration against baryonic gravitational acceleration for all measured radii across the SPARC galaxy sample.

### The relation

At each radius in each galaxy, two accelerations are computed:

- **g_bar**: the gravitational acceleration predicted from observed baryonic matter alone (Newtonian gravity applied to the photometric mass distribution)
- **g_obs**: the gravitational acceleration measured from the observed circular velocity (g_obs = v_obs^2 / r)

When plotted for all 175 SPARC galaxies (approximately 2,700 data points), these accelerations fall on a tight empirical relation rather than scattering randomly.

### Theoretical predictions

The GFD interpolating function mu(x) = x/(x+1) predicts a specific curve through the RAR plane. This can be compared against:

- The MOND simple interpolating function
- The Newtonian 1:1 line (g_obs = g_bar)
- The observed scatter

### Features

- All 175 SPARC galaxies plotted simultaneously
- Individual galaxy highlighting
- GFD, MOND, and Newtonian prediction curves
- Logarithmic axes with the characteristic acceleration scale a_0 marked
