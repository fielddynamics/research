# Radial Acceleration Relation

> **Visual research edition** · DOC-28 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/04-galactic-dynamics/03-radial-acceleration-relation.md)
> This page is an expanded editorial reading of the source. The original page, with its full derivations, citations, HTML widgets and figures, is preserved unchanged below under [Original treatment](#original-treatment).

![Radial Acceleration Relation — explanatory diagram](../diagrams/04-galactic-dynamics/03-radial-acceleration-relation.svg)

## The RAR in dimensionless variables

At each measured radius, use $g_{\rm obs}=v_{\rm obs}^2/r$ and the Newtonian baryonic acceleration $g_{\rm bar}$ inferred from photometry. Introduce $u=g_{\rm bar}/a_0$ and $w=g_{\rm obs}/a_0$. Under the simple spherical response,

$$u=\frac{w^2}{1+w},\qquad w=\frac{u+\sqrt{u^2+4u}}2.$$

The logarithmic slope tends to 1/2 for $u\ll1$ and to 1 for $u\gg1$. The plotted analytic GFD curve is the same as simple MOND when the same algebraic assumptions and value of $a_0$ are used. Show the overlap rather than imply two separate predictions.

## Reproducible residuals

The source describes roughly 2,700 radii from the full 175-galaxy SPARC sample. These are historical approximate counts; the actual analysis must record filtering and sample version. Compute residuals in log acceleration, propagate observational and baryonic-model uncertainties, and avoid treating points within the same galaxy as independent measurements when estimating significance. Compare residuals by radius, galaxy and acceleration regime. An observed RAR does not by itself validate the microscopic GFD geometry.

## Formal proof foundations — November 2026

The fixed simple-law RAR follows from the proven conditional constitutive law. The NET Field proof also gives the exact logarithmic slope $1/(2-\mu)$ on the spherical algebraic branch, which is independent of the numerical value of $a_0$ when expressed in terms of $\mu$. That provides a shape test in addition to curve normalization.

| Proof | Recorded checks | Result established |
|---|---:|---|
| [constitutive law exchange symmetry](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-exchange-symmetry/) | 36 + Lean | Endpoint, exchange closure and degree-one coupling uniquely force mu=x/(1+x), including reciprocal inversion; premise counterexamples are supplied. |
| [constitutive law tug of war](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-tug-of-war/) | 42 + Lean | Scalar share and exchange law, degree-one equivalence, quiet/drive/brake diagnostic, bound-law counterexample. |
| [net field rule](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/net-field-rule/) | 122 + Lean | Drainless/ drained law separation, equivalence of four no-drain conditions, host/free-fall split, shell and wide-binary predictions. |

## Research continuity

Related engine synthesis: **Constitutive law; forward comparisons**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/04-galactic-dynamics/03-radial-acceleration-relation.md) · Git blob `8d53cfa52c23d18f1392d2ebb57884ea3f8bbe32`. The original source is preserved; the proof foundations above distinguish established mathematical results, conditional theorems and remaining physical identification questions.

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
