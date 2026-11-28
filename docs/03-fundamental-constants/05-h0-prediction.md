# The Hubble Constant

> **Visual research edition** · DOC-24 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/03-fundamental-constants/05-h0-prediction.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved below, with corrections listed in the audit log.

![The Hubble Constant — explanatory diagram](../diagrams/03-fundamental-constants/05-h0-prediction.svg)

**In one paragraph.** The early universe (Planck, $67.4\pm0.5$) and the local distance ladder (SH0ES, $73.04\pm1.04$ km/s/Mpc) disagree on the expansion rate. GFD links the expansion rate to the galactic scale through a horizon relation with a tetrahedral correction:

$$a_0=\frac{cH}{2\pi}\sqrt{\frac K\pi}\quad\Longrightarrow\quad H_0=\frac{2\pi a_0}{c\sqrt{K/\pi}}=70.21\ \text{km/s/Mpc}\ (70.29\text{ with the one-loop factor}).$$

This lies between Planck and SH0ES, and on the GW170817 standard siren ($70.0^{+12}_{-8}$). The same relation predicts that **galaxies rotated faster in the past**, $v(z)/v(0)=[H(z)/H_0]^{0.17}$, and all nine IFU measurements from $z=0$ to $3$ fall within its band, against a flat ΛCDM expectation of 1. The relation is graded *exploratory*. Its ±6.2% band contains all six major measurement methods, so it does not yet choose between Planck and SH0ES.

## The relation

Two steps lead from the galactic scale to the expansion rate.

1. **The horizon.** At the Hubble radius $c/H$ the recession speed reaches $c$. Accelerations below about $cH$ cannot be told apart from horizon curvature. With the Unruh-type $2\pi$, the plain MOND relation is $a_0=cH/2\pi$, but that gives $H=78.9$ km/s/Mpc, which no measurement finds.
2. **The tetrahedral correction.** The field chamber has $K=4$ flat faces, while the horizon is curved and measured in $\pi$. Observables that cross between the two pick up powers of $K/\pi$, here $\sqrt{K/\pi}$. With it, $H_0=70.21$ km/s/Mpc.

| Measurement | $H_0$ (km/s/Mpc) | Method |
|---|---|---|
| Planck (2020) | 67.4 ± 0.5 | CMB + ΛCDM |
| **GFD** | **70.21** (70.29 one-loop) | horizon relation, $K=4$ |
| GW170817 | $70.0^{+12}_{-8}$ | standard siren |
| SH0ES (2022) | 73.04 ± 1.04 | Cepheid distance ladder |
| GFD band, ±6.2% | 66.2–74.7 | $(K/\pi)^{1/4}$ band |

$H_0$ scales linearly with $a_0$. Evaluate $H$ in s⁻¹ and convert with 1 Mpc $=3.0857\times10^{19}$ km.

## The redshift test

If $a_0$ tracks $H$, it was larger in the past, and through $v^4=GMa_0$ galaxies of fixed mass rotated faster. The [Tully–Fisher evolution manuscript](../../papers/tully-fisher-velocity-evolution/) derives the effective exponent from the scalar–tensor action, rather than fitting it:

$$\frac{v(z)}{v(0)}=\left[\frac{H(z)}{H_0}\right]^{0.17}.$$

If $a_0\propto H$ exactly, the exponent would be $1/4$. A second route, from the coupling of densely packed closure boundaries, gives $a_0\propto H^{1-1/\pi}$ and the same 0.17. All nine IFU measurements to $z=3$ lie within the ±6.2% band. ΛCDM, or MOND with a constant $a_0$, predicts $v(z)/v(0)=1$.

## What the tension means here

The original page offers a diagnosis. Planck infers $H$ through ΛCDM, which treats gravity as identical at every scale. SH0ES calibrates in Cepheid host galaxies whose outskirts lie below $a_0$. GFD puts the true value between them. To make that a resolution, both analyses must be redone with the same action: the early-universe observables and the late-time distance ladder, with their actual likelihood shifts and systematics. The CMB power spectrum has not yet been computed.

## Where the proofs stand

The covariant proofs set the stage. The [time-leg proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-covariant-time-leg/) shows that the cosmological background of the SST is exactly GR: the FLRW time leg is geodesic, so $y=0$. GFD therefore acts on perturbations, not on the background expansion. The khronon and quasi-static proofs fix the slow-motion and static equations. The horizon correction $\sqrt{K/\pi}$ itself is not derived in a proof folder; it is the exploratory step.

**Circularity.** $H_0$ from a galactic $a_0$ is a prediction. $a_0$ inferred from a measured $H$ and then inverted is a consistency check. Paper IV and the bidirectional companion run the chain both ways, $H_0\leftrightarrow m_e$, as a two-sided test. See [Characteristic Scale](../01-foundations/07-characteristic-scale.md) and the [cosmology API](../05-api-reference/03-api-cosmology.md).

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [sst covariant time leg](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-covariant-time-leg/) | 16 | Covariant $y\ge0$. SST = Blanchet–Marsat. The FLRW background is exactly GR, and the SST acts on perturbations. |
| [sst khronon preferred frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-khronon-preferred-frame/) | 24 + Lean | The preferred frame carries the TetB share. Stability at every acceleration. $\alpha_1=\alpha_2=0$ inside star systems. |
| [sst quasi static limit](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-quasi-static-limit/) | 26 | The quasi-static field equation, the spherical relation, and $v^4=GMa_0$, the link that carries $a_0(z)$ into $v(z)$. |

## Research continuity

Related engine synthesis: **Characteristic scale; mass normalization; cosmology API**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/03-fundamental-constants/05-h0-prediction.md) · Git blob `b94e27f2f4db1701dba3f0235d5a0dfc63ccf238`.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text, except corrections listed in the [audit log](../edition-notes/AUDIT_2026-11-28.md#corrections-to-preserved-originals) ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/03-fundamental-constants/05-h0-prediction.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

### The Tension

The expansion rate of the universe should be a single number. Measure it one way, you get one answer. Measure it another way, you get the same answer. That is how constants are supposed to work.

The Hubble constant does not cooperate. The Planck satellite, mapping the cosmic microwave background from the early universe, gives $H_0 = 67.4 \pm 0.5\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$. The SH0ES collaboration, measuring distances to nearby supernovae using the cosmic distance ladder, gives $H_0 = 73.04 \pm 1.04\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$. These two measurements disagree by more than five standard deviations, a gap so large that it is extremely unlikely to be a statistical accident. This is the Hubble tension, and it has persisted for over a decade despite increasingly precise instruments and increasingly careful analyses.

Both measurements assume the same thing: gravity behaves identically at all scales. The same Newton constant, the same inverse square law, the same structureless continuum from the quantum scale to the cosmic horizon. If that assumption is wrong, if gravity has internal structure that modifies its behavior at different acceleration regimes, then both measurements are looking through a lens they do not know is there.

Gravitational Field Dynamics relates the Hubble constant to its one galactic scale, $a_0$, through a horizon relation with a tetrahedral correction. The relation is exploratory [E], a structural reading rather than a derivation, and nothing in it is fitted to the Hubble data. With the measured $a_0$ it gives $H_0 = 70.21\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$, sitting between Planck and SH0ES, consistent with the only measurement that makes no assumptions about gravity at all: the gravitational wave standard siren GW170817 ($70.0 \pm 12.0\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$).

### The Relation Chain

The relation follows a chain that begins with $D=3$ and ends with $H$. The geometric links are exact; the horizon step and the tetrahedral correction are the exploratory links, and $a_0$ enters at its measured value. None is fitted to the Hubble data.

The characteristic acceleration $a_0 = 1.2 \times 10^{-10}\ \mathrm{m\ s^{-2}}$ emerged in the Characteristic Scale page as the transition point where the two tetrahedral chambers contribute equally to the gravitational field ($\mu = 1/2$). This scale connects to Hubble expansion through the Hubble horizon.

At the Hubble radius $R_H = c/H$, the recession velocity of the expanding universe equals the speed of light. This defines a minimum resolvable acceleration. Any acceleration smaller than $cH$ is indistinguishable from horizon curvature itself. The connection between $a_0$ and $H$ follows from horizon thermodynamics, the same framework that produces the Unruh and Gibbons Hawking effects:

$$
a_0 = \left(\frac{cH}{2\pi}\right)\sqrt{\frac{K}{\pi}}
$$

The factor $2\pi$ converts between geometric acceleration and the physical threshold, exactly as in the Unruh relation. The factor $\sqrt{K/\pi}$ is the geometric correction, and it is the heart of the story.

### The Geometric Correction

Why $\sqrt{K/\pi}$? Because we measure through a discrete structure to a continuous boundary.

The gravitational field has tetrahedral packing, $K=4$ faces per chamber, discrete, angular, flat faced. The Hubble horizon is spherical, continuous, curved, characterized by $\pi$. When you observe universe expansion, you are looking through flat faces of the local field structure out to the curved boundary of the cosmos. The ratio between these two geometries is $\sqrt{K/\pi} = \sqrt{4/\pi} \approx 1.128$.

It is not fitted to the Hubble data. It is the same kind of correction that appears whenever you convert between a discrete lattice and a continuous boundary. The ratio of a square area to an inscribed circle area involves the same $\pi$. The gravitational field tetrahedral packing introduces a geometric mismatch with the spherical horizon, and $\sqrt{K/\pi}$ is the correction the relation proposes for it.

Without this correction, the MOND relation $a_0 = cH/(2\pi)$ gives $H = 78.90\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$, a value no observation has measured. With the correction:

$$
H = \frac{2\pi a_0}{c\sqrt{K/\pi}} = 70.21\ \mathrm{km\ s^{-1}\ Mpc^{-1}}
$$

| Measurement | H₀ (km/s/Mpc) | Method |
|---|---|---|
| Planck (2020) | 67.4 ± 0.5 | CMB + ΛCDM model |
| GFD relation (exploratory) | **70.21** | Horizon relation, $K=4$, measured $a_0$ |
| GW170817 | 70.0 ± 12.0 | Gravitational wave standard siren |
| SH0ES (2022) | 73.04 ± 1.04 | Distance ladder + Cepheids |

### What the Tension Actually Means

The Hubble tension is usually framed as a mystery: why do two careful measurements disagree? In GFD's exploratory reading it becomes a diagnosis.

The Planck analysis infers $H$ by fitting the cosmic microwave background through the $\Lambda$CDM model, which assumes gravity is scale invariant. Below the acceleration scale $a_0$, the dual tetrahedral structure enhances gravitational coupling, an effect $\Lambda$CDM does not account for. This pulls the Planck estimate low.

The SH0ES analysis calibrates distances using Newtonian gravity, which assumes inverse square holds exactly at all accelerations. In regions where accelerations fall below $a_0$, including outskirts of the Cepheid calibration galaxies, the constitutive law $\mu(x) = x/(x+1)$ modifies effective gravitational coupling. This pushes the SH0ES estimate high.

The GFD value of $70.21\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$ is not a split the difference compromise: it comes from the horizon relation, not from the two measurements. The tension between 67.4 and 73.04 may not reflect a problem with either measurement. It may reflect a shared assumption, that gravity has no internal structure, on which both teams unknowingly rely.

### The Full Circle

If the horizon relation holds, the Hubble constant and the electron mass are not independent quantities, but two outputs of the same closure system. Closure saturation (derived) and the Hubble horizon connection (exploratory) together tie the electron mass to $H$. Change one, and the other must change with it.

On that reading, an astronomer telescope and a particle physicist spectrometer, instruments separated by centuries of development and forty orders of magnitude in scale, are measuring the same topology. The Hubble constant is the cosmological echo of the stellated octahedron closure requirement, projected through $\sqrt{K/\pi}$ from discrete to continuous, from tile to horizon, from $K=4$ to the expanding universe.
