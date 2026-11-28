# The Hubble Constant

> **Visual research edition** · DOC-24 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/03-fundamental-constants/05-h0-prediction.md)
> This page is an expanded editorial reading of the source. The original page, with its full derivations, citations, HTML widgets and figures, is preserved unchanged below under [Original treatment](#original-treatment).

![The Hubble Constant — explanatory diagram](../diagrams/03-fundamental-constants/05-h0-prediction.svg)

## The historical horizon relation

The documented GFD model uses

$$a_0=\frac{cH}{2\pi}\sqrt{K/\pi},\qquad H=\frac{2\pi a_0}{c\sqrt{K/\pi}}.$$

For $K=4$ and the characteristic scale used by the original article, the reported result is 70.21 km/s/Mpc. The unit conversion is essential: evaluate $H$ in inverse seconds and multiply by one megaparsec in kilometres. The geometric correction $\sqrt{K/\pi}$ is a proposed model factor, not fixed by the definition of the Hubble radius alone.

The original table compares Planck (67.4 ± 0.5), SH0ES (73.04 ± 1.04) and GW170817 (70.0 ± 12.0). These are historical source values, not a claim about the latest measurements. A number between the early and late estimates does not resolve the Hubble tension on its own.

## What a resolution must predict

A theory must compute the early-Universe observables and the late-time distance ladder using the same action, then explain the actual likelihood shifts and systematics. Distinguish the horizon relationship, calibration of $a_0$, correction factor and comparison to observations. If $a_0$ is inferred from $H$ and then inverted, the result is a consistency check rather than a prediction. See [Characteristic Scale](../01-foundations/07-characteristic-scale.md) and the [cosmology API](../05-api-reference/03-api-cosmology.md).

## Formal proof foundations — November 2026

The time-leg and khronon proofs establish specified static and slow-motion equations. They do not derive the horizon correction or resolve the observational Hubble tension by themselves. Keep the historical horizon calculation as a conditional relation and distinguish independently calibrated a0 from a0 inferred from H.

| Proof | Recorded checks | Result established |
|---|---:|---|
| [sst covariant time leg](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-covariant-time-leg/) | 16 | Covariant nonnegative y from the time-leg acceleration; static lapse identity; preferred-foliation equations under the stated variation. |
| [sst khronon preferred frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-khronon-preferred-frame/) | 24 + Lean | Time-leg preferred-foliation identification and stability conditions; khronon density equals phantom density in the specified limit. |
| [sst quasi static limit](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-quasi-static-limit/) | 26 | Under the stated SST reading, quasi-static AQUAL, forward and inverse spherical equations, BTFR, TetB share and gamma=1 follow. |

## Research continuity

Related engine synthesis: **Characteristic scale; mass normalization; cosmology API**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/03-fundamental-constants/05-h0-prediction.md) · Git blob `b94e27f2f4db1701dba3f0235d5a0dfc63ccf238`. The original source is preserved; the proof foundations above distinguish established mathematical results, conditional theorems and remaining physical identification questions.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/03-fundamental-constants/05-h0-prediction.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

### The Tension

The expansion rate of the universe should be a single number. Measure it one way, you get one answer. Measure it another way, you get the same answer. That is how constants are supposed to work.

The Hubble constant does not cooperate. The Planck satellite, mapping the cosmic microwave background from the early universe, gives $H_0 = 67.4 \pm 0.5\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$. The SH0ES collaboration, measuring distances to nearby supernovae using the cosmic distance ladder, gives $H_0 = 73.04 \pm 1.04\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$. These two measurements disagree by more than five standard deviations, a gap so large that it is extremely unlikely to be a statistical accident. This is the Hubble tension, and it has persisted for over a decade despite increasingly precise instruments and increasingly careful analyses.

Both measurements assume the same thing: gravity behaves identically at all scales. The same Newton constant, the same inverse square law, the same structureless continuum from the quantum scale to the cosmic horizon. If that assumption is wrong, if gravity has internal structure that modifies its behavior at different acceleration regimes, then both measurements are looking through a lens they do not know is there.

Gravitational Field Dynamics predicts the Hubble constant from topology alone, with zero free parameters. The result is $H_0 = 70.21\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$, sitting between Planck and SH0ES, consistent with the only measurement that makes no assumptions about gravity at all: the gravitational wave standard siren GW170817 ($70.0 \pm 12.0\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$).

### The Derivation Chain

The prediction follows a chain that begins with $D=3$ and ends with $H$. Every link is derived, none is fitted.

The characteristic acceleration $a_0 = 1.2 \times 10^{-10}\ \mathrm{m\ s^{-2}}$ emerged in the Characteristic Scale page as the transition point where the two tetrahedral chambers contribute equally to the gravitational field ($\mu = 1/2$). This scale connects to Hubble expansion through the Hubble horizon.

At the Hubble radius $R_H = c/H$, the recession velocity of the expanding universe equals the speed of light. This defines a minimum resolvable acceleration. Any acceleration smaller than $cH$ is indistinguishable from horizon curvature itself. The connection between $a_0$ and $H$ follows from horizon thermodynamics, the same framework that produces the Unruh and Gibbons Hawking effects:

$$
a_0 = \left(\frac{cH}{2\pi}\right)\sqrt{\frac{K}{\pi}}
$$

The factor $2\pi$ converts between geometric acceleration and the physical threshold, exactly as in the Unruh relation. The factor $\sqrt{K/\pi}$ is the geometric correction, and it is the heart of the story.

### The Geometric Correction

Why $\sqrt{K/\pi}$? Because we measure through a discrete structure to a continuous boundary.

The gravitational field has tetrahedral packing, $K=4$ faces per chamber, discrete, angular, flat faced. The Hubble horizon is spherical, continuous, curved, characterized by $\pi$. When you observe universe expansion, you are looking through flat faces of the local field structure out to the curved boundary of the cosmos. The ratio between these two geometries is $\sqrt{K/\pi} = \sqrt{4/\pi} \approx 1.128$.

This is not a fudge factor. It is the same kind of correction that appears whenever you convert between a discrete lattice and a continuous boundary. The ratio of a square area to an inscribed circle area involves the same $\pi$. The gravitational field tetrahedral packing introduces a geometric mismatch with the spherical horizon, and $\sqrt{K/\pi}$ is the exact correction.

Without this correction, the MOND relation $a_0 = cH/(2\pi)$ gives $H = 78.90\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$, a value no observation has measured. With the correction:

$$
H = \frac{2\pi a_0}{c\sqrt{K/\pi}} = 70.21\ \mathrm{km\ s^{-1}\ Mpc^{-1}}
$$

| Measurement | H₀ (km/s/Mpc) | Method |
|---|---|---|
| Planck (2020) | 67.4 ± 0.5 | CMB + ΛCDM model |
| GFD prediction | **70.21** | Topology, zero parameters |
| GW170817 | 70.0 ± 12.0 | Gravitational wave standard siren |
| SH0ES (2022) | 73.04 ± 1.04 | Distance ladder + Cepheids |

### What the Tension Actually Means

The Hubble tension is usually framed as a mystery: why do two careful measurements disagree? Gravitational Field Dynamics reframes it as a diagnosis.

The Planck analysis infers $H$ by fitting the cosmic microwave background through the $\Lambda$CDM model, which assumes gravity is scale invariant. Below the acceleration scale $a_0$, the dual tetrahedral structure enhances gravitational coupling, an effect $\Lambda$CDM does not account for. This pulls the Planck estimate low.

The SH0ES analysis calibrates distances using Newtonian gravity, which assumes inverse square holds exactly at all accelerations. In regions where accelerations fall below $a_0$, including outskirts of the Cepheid calibration galaxies, the constitutive law $\mu(x) = x/(x+1)$ modifies effective gravitational coupling. This pushes the SH0ES estimate high.

The GFD prediction of $70.21\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$ is not a split the difference compromise. It is the value topology requires. The tension between 67.4 and 73.04 may not reflect a problem with either measurement. It may reflect a shared assumption, that gravity has no internal structure, on which both teams unknowingly rely.

### The Full Circle

The Hubble constant and electron mass are not independent quantities. They are two outputs of the same closure system. The same two equations, gravitational closure saturation and the Hubble horizon connection, that determine electron mass also determine $H$. Change one, and the other must change with it.

An astronomer telescope and a particle physicist spectrometer, instruments separated by centuries of development and forty orders of magnitude in scale, are measuring the same topology. The Hubble constant is the cosmological echo of the stellated octahedron closure requirement, projected through $\sqrt{K/\pi}$ from discrete to continuous, from tile to horizon, from $K=4$ to the expanding universe.
