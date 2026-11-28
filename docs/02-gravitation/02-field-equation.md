# The Field Equation

> **Visual research edition** · DOC-15 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/02-gravitation/02-field-equation.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved unchanged below.

![The Field Equation — explanatory diagram](../diagrams/02-gravitation/02-field-equation.svg)

**In one paragraph.** The coupling polynomial gives three discrete values, 13, 17 and 21. Real fields take every acceleration in between. Making the polynomial continuous gives the **capacity function**

$$f(x)=\frac{21x+13}{x+1},\qquad x=\frac{g_t}{a_0},$$

and normalizing it gives the constitutive law $\mu=(f-13)/8=x/(1+x)$. The proofs show that this continuation is not a free choice. The exchange theorem forces $\mu$ uniquely under three stated premises. The collective-settlement theorem derives the same capacity, $13+8\mu$, from one shared vacancy across the four faces. The quasi-static limit of the covariant action gives the field equation $\nabla\cdot[\mu\nabla\Phi]=4\pi G\rho$.

## From three states to every acceleration

The state variable must run from $-1$ (TetB, $x\to0$) through $0$ (Field Origin, $x=1$) to $+1$ (TetA, $x\to\infty$). A Möbius map is fixed by three points, so these three conditions determine it uniquely:

$$\sigma(x)=\frac{x-1}{x+1}.$$

Substituting into $f(4,s)=17+4s$:

$$f(x)=17+4\,\frac{x-1}{x+1}=\frac{21x+13}{x+1},\qquad \mu(x)=\frac{f(x)-13}{8}=\frac{x}{1+x}.$$

| Acceleration | $\sigma$ | $f(x)$ | Regime |
|:---:|:---:|:---:|---|
| $x\to\infty$ | $\to+1$ | $\to21$ | Newtonian, TetA share $\mu\to1$ |
| $x=1$ | $0$ | $17$ | equal shares, the Field Origin |
| $x\to0$ | $\to-1$ | $\to13$ | deep field, TetB share $1-\mu\to1$ |

The range $8=2K=2^D$ is the spread between the TetB and TetA values. Inversion $x\mapsto1/x$ sends $\sigma\mapsto-\sigma$, so $f(x)+f(1/x)=34$ and $\mu(1/x)=1-\mu(x)$: exchanging the chambers reflects the dial about 17.

## Why the continuation is forced

A Möbius map is the natural continuation, but why should the odds be a Möbius function at all? Two theorems answer this.

- **Exchange symmetry.** The [exchange proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-exchange-symmetry/) takes three premises: the endpoint $\mu(0)=0$, exchange closure (parity swaps TetA and TetB), and coupling of degree one in each variable. It shows they force $\mu=x/(1+x)$ uniquely. The inversion about $x=1$ is derived, not assumed, and each premise is shown necessary by explicit counterexample. The tug-of-war proof shows that degree one is equivalent to flat rotation curves and to both strengths being accelerations.
- **Collective settlement.** The [collective proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/collective-tetrad-settlement/) works on the four faces directly. One shared vacancy with degree-one settlement gives the settled response $q=z/(1+\lVert z\rVert)$. Its complement flux is $z-q=\mu(\lVert z\rVert)\,z$. The capacity is then $C=17+4\sigma=13+8\mu$, which is the same dial derived from a physical settlement principle.

## Capacity, response and field equation

Three objects are easily confused, so keep them apart:

| Object | What it is | Units |
|---|---|---|
| $f(x)$ | coupling capacity, between 13 and 21 | dimensionless |
| $\mu(x)$ | TetA share, the normalized response, between 0 and 1 | dimensionless |
| $\nabla\cdot[\mu(\lvert \nabla\Phi\rvert /a_0)\nabla\Phi]=4\pi G\rho$ | the quasi-static field equation that uses $\mu$ | acceleration |

The field equation is not assumed. It is the quasi-static weak-field limit of the covariant action (the SST), derived in the [quasi-static proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-quasi-static-limit/). The same proof gives the spherical relation $g_s=g_t^2/(a_0+g_t)$ with its forward solver and decoder, the BTFR $v^4=GMa_0$, the TetB share $a_0\mu<a_0$, and $\gamma=1$. The [AQUAL proof](../../proofs/aqual-energy-functional/) shows that the equation is well posed: its energy is $C^2$ and strictly convex, so solutions are unique for given boundary values.

The derivation chain, from geometry to observation:

stellated octahedron → $f(K,s)=1+sK+K^2$ → Möbius state $\sigma(x)$ → **$f(x)=(21x+13)/(x+1)$** → $\mu(x)$ → $g_s=g_t^2/(a_0+g_t)$ → rotation curves, Tully–Fisher, lensing.

Where the equation acts is a separate question, answered by the [net-field rule](../../proofs/net-field-rule/): drained fields (galaxies) only. A drainless field is pure TetA with the bare $G$. See [Constitutive Law](03-constitutive-law-mu-x.md).

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [constitutive law exchange symmetry](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-exchange-symmetry/) | 36 + Lean | Endpoint, exchange closure and degree-one coupling uniquely force $\mu=x/(1+x)$, with the inversion derived. Each premise is necessary. |
| [sst quasi static limit](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-quasi-static-limit/) | 26 | From the covariant action: $\nabla\cdot[\mu\nabla\Phi]=4\pi G\rho$ (equivalently the capacity form), the exact spherical equation and decoder, the BTFR, the TetB share, the phantom density, well-posedness, and $\gamma=1$. |
| [collective tetrad settlement](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/collective-tetrad-settlement/) | 90 | The shared-vacancy response $q=z/(1+\lVert z\rVert)$, capacity $13+8\mu$, AQUAL elimination, the rank-3 cross-face susceptibility, and the independent-face obstruction. |

## Research continuity

Related engine synthesis: **Coupling hierarchy; constitutive law**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/02-gravitation/02-field-equation.md) · Git blob `b2836e2fb8f6887b88e400ed88614c9a87529a22`.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/02-gravitation/02-field-equation.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

### Overview

#### Why do we need this equation?

The coupling polynomial gives us three numbers: 21, 17, and 13. These are the channel counts of the stellated octahedron at its three structural states. At full TetA coupling, the polynomial evaluates to 21. At the field origin, it evaluates to 17. At full TetB coupling, it evaluates to 13.

These three numbers are exact, and they encode the topology of the gravitational field perfectly. But they describe three extreme configurations. They tell you what gravity looks like when the field is entirely Newtonian, entirely in the deep-field regime, or exactly at the transition between the two.

Real gravitational fields do not live at extremes. A galaxy has a center where accelerations are strong and an outer disk where accelerations are weak, with every value in between. A star on the outskirts of the Milky Way does not experience "state +1" or "state -1." It experiences some continuous intermediate state that depends on the local acceleration. The coupling polynomial, evaluated at only three points, cannot describe that star.

So we face a concrete problem: how do you take a polynomial that is defined at three discrete states and extend it to every possible acceleration?

This is not a matter of curve fitting or interpolation. The three structural states are topological. They arise from the geometry of the stellated octahedron and nowhere else. Any continuous extension must preserve their values exactly, must respect the bounded structure of the state coordinate $s \in [-1, +1]$, and must introduce no free parameters. The extension has to be forced by the mathematics, not chosen from a menu of options.

It turns out there is exactly one way to do this. And the result is the single governing equation of the entire framework.

---

#### Making the polynomial continuous

The coupling polynomial is

$$f(K, s) = 1 + sK + K^2$$

where $K = 4$ and $s$ takes the values $+1$, $0$, or $-1$. To make this continuous, we need a function $s(x)$ that maps the dimensionless acceleration ratio $x = g_t / a_0$ onto the state interval $[-1, +1]$ with the correct behavior at the endpoints:

When $x \to \infty$ (strong field, Newtonian regime), the state should approach $s = +1$.

When $x = 1$ (the transition acceleration), the state should equal $s = 0$.

When $x \to 0$ (weak field, deep-field regime), the state should approach $s = -1$.

The unique Mobius transformation that satisfies all three conditions is

$$s(x) = \frac{x - 1}{x + 1}$$

This is not a choice. It is the only conformal map from the positive real line onto the interval $[-1, +1]$ that sends $x = 1$ to zero. The requirement that the transition acceleration correspond to the field origin forces the map uniquely.

Now substitute $s(x)$ into the coupling polynomial evaluated at $K = 4$:

$$f(x) = 17 + 4 \cdot \frac{x - 1}{x + 1}$$

Combine the terms over a common denominator:

$$f(x) = \frac{17(x + 1) + 4(x - 1)}{x + 1} = \frac{21x + 13}{x + 1}$$

This is the field equation.

---

#### The field equation

$$\boxed{f(x) = \frac{21x + 13}{x + 1}}$$

This single expression is the stellated octahedron coupling polynomial made continuous. It inherits the three structural states exactly:

| Acceleration | State | $f(x)$ | Regime |
|:---:|:---:|:---:|---|
| $x \to \infty$ | $s \to +1$ | $f \to 21$ | Newtonian (TetA share $\mu \to 1$) |
| $x = 1$ | $s = 0$ | $f = 17$ | Transition (equal shares) |
| $x \to 0$ | $s \to -1$ | $f \to 13$ | Deep field (TetB share $1 - \mu \to 1$) |

Between these states, $f(x)$ varies smoothly and monotonically. At any acceleration, the field equation tells you the effective coupling capacity of the stellated octahedron at that point in space. Strong fields activate more coupling channels, pushing $f$ toward its ceiling of 21. Weak fields activate fewer, and $f$ settles toward its floor of 13. At the transition $x = 1$ the two tetrahedral chambers contribute equally and $f$ sits at its geometric midpoint of 17.

Every number in this equation is topological. The 21 comes from $f(4, +1) = 1 + 4 + 16$. The 13 comes from $f(4, -1) = 1 - 4 + 16$. The denominator $x + 1$ comes from the Mobius map. No constants have been chosen or fitted. The equation is the output of the geometry.

---

#### How it fits into the framework

The field equation is the central object of Gravity Field Dynamics. It sits between the topology and the physics: below it is the stellated octahedron and the coupling polynomial; above it is everything observable.

The constitutive law $\mu(x) = x/(x+1)$, which appears on its own page elsewhere in these docs, is not an independent equation. It is $f(x)$ normalized. Subtract the floor and divide by the range:

$$\mu(x) = \frac{f(x) - 13}{8} = \frac{x}{x + 1}$$

The constitutive law measures where the coupling currently sits as a fraction of its total range, from 0 (fully TetB) to 1 (fully TetA). It is a convenient rescaling of $f(x)$ for use in the modified Poisson equation, but it is not the source. The field equation is the source.

The spherical-static quadratic $g_s = g_t^2 / (a_0 + g_t)$, the relation used to predict galaxy rotation curves, is also derived from $f(x)$. It follows from substituting $\mu = g_s / g_t$ and $x = g_t / a_0$ into the constitutive law and solving. The forward quadratic solver that takes baryonic acceleration in and total acceleration out is the algebraic inverse of this relation. Both are consequences of the field equation, not independent postulates.

The Hassan-Rosen bimetric parameters $\beta = \{1, 0, 16, 0, 1\}$ are yet another reading of the same object. They arise from expressing $f(x)$ in the language of bimetric gravity, where the interaction potential between the two spin-2 fields is constructed from the same topological integers. The GFD covariant description and the bimetric description are two projections of the field equation, taken at different levels of a screening hierarchy. Both are exact. Both are derived. Neither requires the other as input.

The derivation chain, from deepest to most observable, runs:

Stellated octahedron $\to$ coupling polynomial $f(K, s) = 1 + sK + K^2$ $\to$ Mobius state map $s(x)$ $\to$ **the field equation** $f(x) = (21x + 13)/(x + 1)$ $\to$ constitutive law $\mu(x)$ $\to$ spherical-static quadratic $g_s = g_t^2/(a_0 + g_t)$ $\to$ rotation curves, Tully-Fisher, lensing, PPN parameters

Everything above the field equation in this chain is derivable from it. Everything below it is what produces it. The field equation is where the topology of the stellated octahedron meets the physics of the gravitational field. It is, in a precise sense, the single equation of the theory.

---

#### Reading the equation

There is a simple way to think about what $f(x) = (21x + 13)/(x+1)$ is doing physically.

Imagine a dial that runs from 13 to 21. At 13, the gravitational field is in its weakest coupling configuration. Only the structural floor of the stellated octahedron is active. At 21, the field is at full capacity. Every coupling channel is open and the field responds with its maximum strength.

The acceleration ratio $x$ determines where the dial points. In the inner regions of a galaxy, where matter is dense and accelerations are high, $x$ is large and $f$ is close to 21. The field behaves nearly as Newton described. In the outer regions, where matter thins out and accelerations drop below $a_0$, $x$ falls below 1, $f$ drops toward 13, and the field enters a regime where the response per unit source mass is amplified. Stars orbit faster than the baryonic mass alone would predict under Newtonian gravity, because the coupling capacity has not dropped as far as the mass has.

This is the physical origin of flat rotation curves. The field equation does not add invisible mass. It describes a gravitational coupling that varies with acceleration according to the geometry of the stellated octahedron. In weak fields, fewer coupling channels are active, but each remaining channel carries more of the field response. The result is a rotation curve that stays elevated far beyond where Newtonian gravity would predict a decline.

The equation $f(x) = (21x + 13)/(x + 1)$ contains the entire mechanism in one line.
