# The Characteristic Scale

> **Visual research edition** · DOC-09 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/07-characteristic-scale.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved below, with corrections listed in the audit log.

![The Characteristic Scale — explanatory diagram](../diagrams/01-foundations/07-characteristic-scale.svg)

**In one paragraph.** Every galaxy departs from Newton at the same acceleration, $a_0\approx1.2\times10^{-10}\,\mathrm{m\,s^{-2}}$. In GFD, $a_0$ is **TetB's pull**: TetA pulls with the local field $g$, TetB pulls with $a_0$, and each chamber's share is its pull over the total, so $\mu=g/(g+a_0)=x/(1+x)$. Where $g=a_0$ the two pulls are equal and the chambers balance; $\mu(1)=\tfrac12$ exactly gives $\mu(1)=\tfrac12$ exactly: at $a_0$, TetA and TetB each carry half the field. In the coupling polynomial's state variable this point is $s=0$, the Field Origin. The geometry fixes the *shape* of the transition. One measured number, $a_0$, converts it into physical units: one measurement, not one per galaxy.

## A transition, not a wall

Systems that behave differently in two regimes have a crossover scale. Water has its freezing point; pipe flow has its Reynolds number. Gravity's crossover is extraordinarily low. Earth's surface gravity is about $10^{11}a_0$, and the Sun's pull at Neptune is still more than $10^4a_0$. Only the outskirts of galaxies fall below it. Milgrom found in 1983 that spirals, dwarfs and low-surface-brightness galaxies all depart from Newton near the same $a_0$. That universality is hard for a dark-matter halo, which would have to be tuned galaxy by galaxy to reproduce it.

The constitutive law makes the transition smooth and exact:

| Regime | Response | Spherical behaviour | Who holds the rope |
|---|---|---|---|
| $x\gg1$ (solar system, laboratory) | $\mu\to1$ | $g\simeq g_{\rm bar}$, Newton | TetA |
| $x=1$ (exactly $a_0$) | $\mu=\tfrac12$ | $g_{\rm bar}=a_0/2$ | equal shares: the Field Origin, $s=0$ |
| $x\ll1$ (galactic outskirts) | $\mu\simeq x$ | $g\simeq\sqrt{a_0g_{\rm bar}}$, flat curves, $v^4=GMa_0$ | TetB carries most of the field |

The complement and the inversion are exact identities:

$$1-\mu=\frac{1}{1+x},\qquad \mu(1/x)=1-\mu(x).$$

$x=1$ is the fixed point of the exchange between the chambers. The Möbius map $s=(x-1)/(x+1)$ sends it to $s=0$, and the continuous capacity $f=17+4s=(21x+13)/(x+1)$ passes through the Field Origin's value 17 there. In a drained field the TetB part of the field is $(1-\mu)g=\mu a_0$. It rises towards $a_0$ but never exceeds it. This is a statement about how the field splits, not a literal mass fraction outside spherical symmetry.

## $a_0$ is TetB's pull: quiet, drive and brake

The [tug-of-war proof](../../proofs/constitutive-law-tug-of-war/) [T+L] reads the constitutive law as two pulls on one field:

| Chamber | Pull | Share of the field | What it carries |
|---|---|---|---|
| TetA | $g$, the local field | $\mu=g/(g+a_0)$ | $\mu g=g_{\rm bar}$, the Newtonian part of visible matter |
| TetB | $a_0$ | $1-\mu=a_0/(g+a_0)$ | $\mu a_0$, which rises towards $a_0$ but never exceeds it |

So $g=\mu g+\mu a_0$, and what is called dark matter is TetB's share, read through Newtonian analysis: missing over visible $=a_0/g$.

$a_0$ is TetB's pull in a **quiet** interior. A galaxy's interior can make TetB pull harder or more softly than that. The mass decode measures TetB's actual pull at each radius, $w=g(g-g_{\rm bar})/g_{\rm bar}$, and compares it with $a_0$:

$$\frac{M_{\rm dec}}{M_{\rm phot}}=\frac{g+w}{g+a_0}.$$

| TetB's pull | Decoded vs photometric mass | Interior |
|---|---|---|
| $w=a_0$ | equal | quiet |
| $w>a_0$ | decoded above photometric | drive |
| $w<a_0$ | decoded below photometric | brake |

The difference $(w-a_0)/(g+a_0)$ is large in a galaxy's outskirts and vanishes where $g\gg a_0$, which is why drive and brake never show in the solar system. A galaxy's drive or brake is measured as the area between its decoded and photometric mass curves ([decoding letter](../../papers/letter-decoding-mass-from-rotation-curves/)). The law itself is tested across galaxies, where the stacked median of $w/a_0$ should be flat at 1, never by refitting one galaxy. See [Decoded velocity to effective mass](../04-galactic-dynamics/02-decoded-velocity-to-effective-mass.md).

## Why this law, and why it holds everywhere

The exchange proof shows that the endpoint $\mu(0)=0$, exchange closure and degree-one coupling force $x/(1+x)$ uniquely, and that each premise is necessary. The [preferred-frame proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-khronon-preferred-frame/) adds a dynamical selection. Flanagan's stability conditions for preferred-frame MOND say that neither $\mu$ nor the TetB share may decrease as the field grows. For $x/(1+x)$, $x(1-\mu)=\mu$, so the two conditions collapse into one, $\mu'>0$, true at every acceleration. In the standard family $x/(1+x^n)^{1/n}$, **only $n=1$ is stable everywhere with a bounded tail**. The "standard" MOND law, $n=2$, fails above $x\approx0.79$.

Large $x$ alone does not make a field Newtonian. The [net-field rule](../../proofs/net-field-rule/) decides where the law acts: drainless fields, such as star systems, are pure TetA with the bare $G$, whatever their $x$.

## Where $a_0$ comes from

The geometry fixes the shape of the transition, and $a_0$ is the one calibration. The framework also ties $a_0$ to two other scales:

- **The electron.** Closure saturation gives $a_0=K^2Gm_e/r_e^2$. Written with $r_e=\alpha\hbar/(m_ec)$, this becomes $m_e^3=a_0\alpha^2\hbar^2/(K^2Gc^2)$. Measured $a_0$, $\alpha$, $\hbar$, $G$ and $c$ then give the electron mass to about 0.1%. Using an $r_e$ computed from the measured $m_e$ would make this circular; the form above avoids that. See [Electron Mass](../03-fundamental-constants/02-electron-mass.md).
- **The Hubble scale.** A horizon relation with a geometric correction connects $a_0$ to $cH_0$; see [The Hubble Constant](../03-fundamental-constants/05-h0-prediction.md). Its ±6% band does not yet discriminate between the Planck and SH0ES values.

The electron relation is graded *derived*, and the Hubble relation *exploratory*. In the galactic results, $a_0$ is the single shared empirical input.

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [constitutive law exchange symmetry](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-exchange-symmetry/) | 36 + Lean | Endpoint, exchange closure and degree-one coupling uniquely force $\mu=x/(1+x)$, with the inversion about $x=1$ derived. Each premise is shown necessary. |
| [constitutive law tug of war](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-tug-of-war/) | 42 + Lean | The share as TetA ($g$) against TetB ($a_0$). Odds $x^k$ under exchange, with $k=1$ equivalent to flat curves and degree one. The capped TetB share $\mu a_0$. Quiet/drive/brake. |
| [sst khronon preferred frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-khronon-preferred-frame/) | 24 + Lean | The SST as Blanchet–Marsat with $\beta=\lambda=0$. The khronon density is the phantom density. Flanagan stability reduces to $\mu'>0$, true everywhere. Only $n=1$ is stable everywhere with a bounded tail. $\alpha_1=\alpha_2=0$ inside star systems. |

## Research continuity

Related engine synthesis: **Constitutive law; electron scale; Hubble prediction**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/07-characteristic-scale.md) · Git blob `a357f6c5bb74ead6cca9222748f712b67429b6ae`.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text, except corrections listed in the [audit log](../edition-notes/AUDIT_2026-11-28.md#corrections-to-preserved-originals) ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/07-characteristic-scale.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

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
When x is much less than 1, weak field, well below a₀, the constitutive law gives μ ≈ x. The Newtonian source accounts for only a small fraction of the total gravitational effect. The rest is TetB's share, 1 − μ, which reaches the exterior through the galaxy's drain. This is the deep field, at the outer edges of galaxies, where rotation curves flatten and the need for dark matter was first inferred. The deep field is not TetB: the stars there orbit in TetA, the exterior, while TetB remains the throat interior beyond the Field Origin. The field is not weaker here. It is differently shared: TetB's share carries most of it.
At x = 1, exactly at a₀, the constitutive law gives μ(1) = 1/2. This is the transition point, and it has a precise geometric meaning. The conformal map that relates the observable ratio x to the internal state parameter s gives s(1) = 0: the Field Origin, the exact centre of the stellated octahedron where the two tetrahedral chambers meet. At the characteristic scale, the two chambers contribute equally. Half the gravitational effect comes from the primary spacetime chamber, half from the dual. The transition is not approximate. It is the midpoint of the topology.
### Why This Matters

The characteristic scale a₀ is where field closure reveals its internal structure. Above a₀, the field looks smooth and Newtonian, the internal topology is invisible, the way the molecular structure of water is invisible when you watch an ocean wave. Below a₀, the topology becomes apparent. The coupling channels of the stellated octahedron begin to matter individually, and the gravitational field behaves in ways that Newton's theory cannot account for.

The framework does not fit a₀ to rotation curves. The constitutive law μ(x) = x/(x+1) is derived from the closure topology, from the requirement that the field be lossless, local, and complete, and its transition point is fixed at μ(1) = 1/2 by the geometry of the stellated octahedron. The scale a₀ converts this dimensionless transition into physical units. It is the one measurement needed to calibrate the framework to the universe.

One measurement. Not one per galaxy. One.
