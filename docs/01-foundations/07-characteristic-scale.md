# The Characteristic Scale

> **Visual research edition** · DOC-09 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/07-characteristic-scale.md)
> This page is an expanded editorial reading of the source. The original page, with its full derivations, citations, HTML widgets and figures, is preserved unchanged below under [Original treatment](#original-treatment).

![The Characteristic Scale — explanatory diagram](../diagrams/01-foundations/07-characteristic-scale.svg)

## The transition is a response, not a discontinuity

The characteristic acceleration $a_0$ is used to normalize the magnitude of the gravitational acceleration, $x=|\nabla\Phi|/a_0$. The simple response $\mu=x/(1+x)$ has three useful limits:

| Regime | Response | Spherical behaviour |
|---|---|---|
| $x\ll1$ | $\mu\simeq x$ | $g\simeq\sqrt{a_0g_{\rm bar}}$ |
| $x=1$ | $\mu=1/2$ | $g_{\rm bar}=a_0/2$ |
| $x\gg1$ | $\mu\to1$ | $g\simeq g_{\rm bar}$ |

The complement $1-\mu=1/(1+x)$ and the identity $\mu(1/x)=1-\mu(x)$ are exact. GFD interprets these as the partition between exterior response and the additional sector. That interpretation should be distinguished from the algebra and from a literal mass fraction outside spherical symmetry.

## Origin of the scale

The historical documentation connects $a_0$ to the electron scale through $K^2Gm_e/r_e^2$ and to the Hubble scale through a horizon relation with a geometric correction. These are consistency relations whose independence depends on the inputs: if $r_e$ is calculated using the measured electron mass and $a_0$ is then inferred, using that value to “predict” the mass is circular. Keep the empirical scale and each proposed derivation separately labeled.

See [Electron Mass](../03-fundamental-constants/02-electron-mass.md) and [The Hubble Constant](../03-fundamental-constants/05-h0-prediction.md).

## Formal proof foundations — November 2026

The exchange theorem proves the inversion about $x=1$ and the unique degree-one response. The tug-of-war proof shows that the bounded TetB share is $a_0\mu$, and the khronon proof establishes the associated stability inequalities in the stated slow-motion model. The numerical origin of $a_0$ is a separate normalization question; a drainless field is selected by the NET Field rule, not by taking $x$ merely large.

| Proof | Recorded checks | Result established |
|---|---:|---|
| [constitutive law exchange symmetry](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-exchange-symmetry/) | 36 + Lean | Endpoint, exchange closure and degree-one coupling uniquely force mu=x/(1+x), including reciprocal inversion; premise counterexamples are supplied. |
| [constitutive law tug of war](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-tug-of-war/) | 42 + Lean | Scalar share and exchange law, degree-one equivalence, quiet/drive/brake diagnostic, bound-law counterexample. |
| [sst khronon preferred frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-khronon-preferred-frame/) | 24 + Lean | Time-leg preferred-foliation identification and stability conditions; khronon density equals phantom density in the specified limit. |

## Research continuity

Related engine synthesis: **Constitutive law; electron scale; Hubble prediction**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/07-characteristic-scale.md) · Git blob `a357f6c5bb74ead6cca9222748f712b67429b6ae`. The original source is preserved; the proof foundations above distinguish established mathematical results, conditional theorems and remaining physical identification questions.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/07-characteristic-scale.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

### Why a Transition Scale Must Exist

Every physical system that behaves differently in two regimes has a characteristic scale where it crosses from one to the other.

Water is liquid above zero degrees and solid below it. The transition is not gradual in some vague sense, there is a specific temperature, a precise boundary, where the behaviour changes. An elastic band stretches proportionally to the force you apply, until it reaches its yield point, and then it deforms permanently. A pipe carries smooth laminar flow at low speeds and turbulent flow at high speeds, with the Reynolds number marking the crossover. In each case, the characteristic scale is not a free parameter that someone chose. It is determined by the internal structure of the system: the molecular bonds of water, the crystal lattice of the metal, the viscosity and geometry of the fluid.

The gravitational field is no different. If field closure produces a topology with internal structure, two tetrahedral chambers coupled at four faces, then that structure must define a characteristic scale. Above that scale, the field behaves one way. Below it, the field behaves another way. The scale itself is set by the geometry, not by observation.

### What the Scale Is

The characteristic acceleration scale of gravity is denoted a₀. Its measured value is approximately 1.2 × 10⁻¹⁰ m/s². This is extraordinarily small. For comparison, the gravitational acceleration at Earth's surface is about 10 m/s², roughly a hundred billion times larger. The acceleration at the orbit of Neptune is still a thousand times larger than a₀. To reach the regime where a₀ matters, you must go to the outermost edges of galaxies, where the gravitational field is weaker than almost anywhere in the solar system.
Milgrom identified this scale empirically in 1983. He noticed that the rotation curves of galaxies, the measured velocities of stars and gas at different distances from the galactic centre, all deviate from Newtonian predictions at the same acceleration, regardless of the galaxy's size, mass, or type. Spiral galaxies, dwarf galaxies, low surface brightness galaxies: they all transition near a₀. This universality is difficult to explain with dark matter, which would need to be fine tuned galaxy by galaxy. But it is natural if a₀ is a property of the gravitational field itself.
### Where It Appears in the Framework

In field closure, the observable acceleration ratio x = a/a₀ measures where you are relative to the transition. The constitutive law μ(x) = x/(x+1) interpolates smoothly between two regimes:

When x is much greater than 1, strong field, well above a₀, the constitutive law gives μ ≈ 1. Gravity behaves as Newton described. The field closure topology is fully engaged, all coupling channels are active, and the Newtonian inverse square law holds to extraordinary precision. This is the regime of the solar system, of laboratory gravity, of everything humans directly experience.
When x is much less than 1, weak field, well below a₀, the constitutive law gives μ ≈ x. The Newtonian source accounts for only a small fraction of the total gravitational effect. The dual chamber, TetB, contributes the rest. This is the regime of the outer edges of galaxies, where rotation curves flatten and the need for dark matter was first inferred. The field is not weaker here. It is differently structured: the topology's second chamber is doing most of the work.
At x = 1, exactly at a₀, the constitutive law gives μ(1) = 1/2. This is the transition point, and it has a precise geometric meaning. The conformal map that relates the observable ratio x to the internal state parameter s gives s(1) = 0: the Field Origin, the exact centre of the stellated octahedron where the two tetrahedral chambers meet. At the characteristic scale, the two chambers contribute equally. Half the gravitational effect comes from the primary spacetime chamber, half from the dual. The transition is not approximate. It is the midpoint of the topology.
### Why This Matters

The characteristic scale a₀ is where field closure reveals its internal structure. Above a₀, the field looks smooth and Newtonian, the internal topology is invisible, the way the molecular structure of water is invisible when you watch an ocean wave. Below a₀, the topology becomes apparent. The coupling channels of the stellated octahedron begin to matter individually, and the gravitational field behaves in ways that Newton's theory cannot account for.

The framework does not fit a₀ to rotation curves. The constitutive law μ(x) = x/(x+1) is derived from the closure topology, from the requirement that the field be lossless, local, and complete, and its transition point is fixed at μ(1) = 1/2 by the geometry of the stellated octahedron. The scale a₀ converts this dimensionless transition into physical units. It is the one measurement needed to calibrate the framework to the universe.

One measurement. Not one per galaxy. One.
