# The Other Root

> **Visual research edition** · DOC-02 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/00-start-here/01-the-other-root.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page, with its full narrative, citations and further reading, is preserved below, with corrections listed in the audit log.

![The Other Root — explanatory diagram](../diagrams/00-start-here/01-the-other-root.svg)

**In one paragraph.** Galaxies spin too fast for their visible matter, and the discrepancy always appears below the same acceleration, $a_0\approx1.2\times10^{-10}\,\mathrm{m\,s^{-2}}$. GFD's explanation is that general relativity keeps only one of the two roots of the tetrad equation. The second root, TetB, carries a share of the gravitational field. The proofs show that the two roots are exactly two interlocking tetrahedra. Exchange symmetry between them, with an endpoint condition and degree-one coupling, then forces one constitutive law, $\mu(x)=x/(1+x)$. From one measured scale, that law reproduces the radial acceleration relation on 164 SPARC galaxies with nothing fitted per galaxy. It also leaves Newton and general relativity exact inside star systems.

## A galaxy poses a question

Measure the orbital speed of stars and gas at increasing distance from a galaxy's centre. If the visible mass were all there is, the outer speeds would fall as $v\propto r^{-1/2}$, the way Neptune moves more slowly than Mercury. Instead, the outer rotation curves stay flat. The standard explanation adds a halo of dark matter, which has never been detected directly.

Milgrom noticed that the problem always begins at the same acceleration, $a_0$. Above it, Newton's law holds. Below it, stars move faster than the visible mass allows. A missing substance would have to arrange itself in every galaxy so that its effects switch on at this one acceleration. A change in how the field itself responds explains that coincidence naturally. MOND describes this change with an interpolating function $\mu(x)$, $x=g/a_0$, but it leaves the shape of $\mu$ between its two limits to be chosen by hand.

## The other root

The tetrad equation $g_{\mu\nu}=\eta_{ab}\,e^a{}_\mu e^b{}_\nu$ builds the metric from the frame quadratically, so it fixes only $(\det e)^2$. Its solutions split into two sectors, one for each sign of the determinant. The sectors are parity images of each other, and the metric cannot tell them apart. General relativity keeps one by restricting to $SO^+(1,3)$. That restriction is a convention added to the equations; nothing in them forces it. The [tetrad-scheme proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/tetrad-scheme-two-bounded-regions/) establishes this, and it is machine-checked in Lean.

GFD keeps both roots. Drawn in space, the frame's legs are forced to point to the corners of a regular tetrahedron, and the second root points to the opposite corners. Together the two tetrahedra form the stellated octahedron inside a cube. **TetA** is the root general relativity keeps, the observable spacetime sector. **TetB** is the second root. They couple through the **Field Origin**, the octahedral core where the two tetrahedra overlap. TetB is not an extra assumption added to gravity. It is the half of the solution set that general relativity sets aside. It is also not reversed time, and the galactic deep field is not TetB itself.

Dirac's negative-energy solutions are the historical precedent: a second root that was kept rather than discarded, and turned out to be the positron.

## The law the two roots force

Picture the field as a rope with a fixed total length, held by two teams. TetA pulls with the local field $g$ and TetB with the fixed acceleration $a_0$. TetA's share of the rope is

$$\mu=\frac{g}{g+a_0}=\frac{x}{1+x}.$$

Three proofs show that this is a selection, not a convenient story:

- **Exchange symmetry** (the roots are mirror images) requires $\mu(1/x)=1-\mu(x)$. Within the screening family, this reduces every admissible law to odds $\Omega=x^k$.
- **One rung, $k=1$**, satisfies four equivalent conditions. It is the only rung on which both strengths are accelerations, rotation curves are flat, the baryonic Tully–Fisher relation $v^4=GMa_0$ holds, and the coupling has degree one.
- **Each premise is necessary.** Drop any one and an explicit counterexample appears. Without equal capacity powers, for example, the bound-state law gives $\mu(1)=1/\varphi^2$ instead of $\tfrac12$.

The field then splits exactly as $g=\mu g+\mu a_0$. TetB's part, $\mu a_0$, rises towards $a_0$ but can never exceed it, so the extra gravity has a ceiling. In spherical symmetry the visible-matter field and the total field are related by

$$g_{\rm bar}=\frac{g^2}{a_0+g},\qquad g=\frac{g_{\rm bar}+\sqrt{g_{\rm bar}^2+4a_0g_{\rm bar}}}{2},$$

where the positive root is the physical acceleration. (The "other root" of this page's title is the tetrad's second root, not the negative root of this quadratic.)

## Where the law acts

The constitutive law is not applied to every body. **A drain belongs to a field, not to a body.** A galaxy's field has an open drain into TetB, and its NET Field follows $\mu$. A star system has none. It is pure TetA, so Newton and general relativity hold there exactly with the bare $G$, and each body's own TetB is already counted in its $GM$. The galaxy acts inside the solar system only through free fall and its tide, about $10^{-18}\,\mathrm{m\,s^{-2}}$ at Saturn.

This is where GFD and MOND part ways. The [net-field rule](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/net-field-rule/) proves that applying any exchange-symmetric law with flat curves to a star's own field must fail. Cassini excludes the result, and globular clusters require the bare $G$ at more than $8\sigma$. The [mountain-scale](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-mountain-scale/) and [closure-surface](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/closure-surface/) proofs derive where each system's boundary sits: its Jacobi stagnation surface.

## Quiet, drive and brake

A rotation curve can be inverted into a decoded mass, $M_{\rm dec}=rv^4/[G(a_0r+v^2)]$, and compared with the mass counted from starlight and gas. The tug-of-war proof shows that the ratio is exactly

$$\frac{M_{\rm dec}}{M_{\rm phot}}=\frac{g+w}{g+a_0},$$

where $w$ is TetB's measured strength. Equal masses mean TetB pulls with exactly $a_0$, a quiet interior. A larger decoded mass means drive, and a smaller one means brake. The Milky Way and NGC 3198 come out close to quiet, M33 shows drive, and CamB brakes by 0.77 dex at 1.79 kpc. The same denominator explains why drive and brake are invisible in strong fields: there they shift the decode by only parts in ten million.

## How GFD differs from MOND

GFD is not MOND. It derives its law from the tetrad's two roots and takes its field equation from a covariant action. MOND chose its interpolating function to fit the data. The theories differ in what the law is: a partition of the field between TetA and TetB, with TetB's pull capped at $a_0$. They differ in where it acts: drained fields only, by the net-field rule. And they differ in what they predict outside a single rotation curve. On rotation curves themselves, GFD's derived law gives the same algebraic curve as MOND's empirically chosen "simple" function, so the radial acceleration relation alone cannot tell them apart. These tests can:

- **Stacked residuals.** If the law were wrong, every galaxy would show the same apparent drive or brake at the same acceleration. Genuine drive and brake vary from galaxy to galaxy. So stack many galaxies and check that the mean TetB strength is flat at $a_0$. The simple law stays within ±0.05 dex across the binned SPARC data. The standard MOND function and the bound law leave distinct residual shapes.
- **Drainless systems.** The solar system, globular clusters and bound wide binaries should be Newtonian with the bare $G$. Wide binaries should be Newtonian to within $(s/r_J)^3$, with a speed edge set before any velocity is inspected.
- **Lensing.** The covariant action gives $\gamma=1$, so lensing mass equals dynamical mass.

Use the same photometric masses, distances, inclinations and mass-to-light conventions in every comparison. Simulate measurement errors before reading drive or brake at the extremes. Because $a_0$ is itself measured from galaxies, the shape of the residuals is the evidence, not their overall level. See [the constitutive law](../02-gravitation/03-constitutive-law-mu-x.md) and [rotation curves](../04-galactic-dynamics/01-rotation-curves.md).

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [tetrad scheme, two bounded regions](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/tetrad-scheme-two-bounded-regions/) | 39 + Lean | The tetrad equation has exactly two root components, exchanged by spatial parity and indistinguishable to the metric. Keeping one is a convention. |
| [forced tetrahedral frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/forced-tetrahedral-frame/) | 36 + Lean | The frame's legs are forced to a regular tetrahedron in three dimensions; parity completion gives the stellated octahedron. |
| [constitutive law exchange symmetry](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-exchange-symmetry/) | 36 + Lean | Endpoint, exchange closure and degree-one coupling uniquely force $\mu=x/(1+x)$, including the inversion $x\to1/x$. Each premise is shown necessary. |
| [constitutive law tug of war](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-tug-of-war/) | 42 + Lean | The cube's share is two numbers, one per chamber. The exchange reduces screening laws to odds $x^k$. Four equivalent conditions select $k=1$. Gives the quiet/drive/brake ratio and the bound-law counterexample. |
| [net field rule](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/net-field-rule/) | 122 + Lean | $\mu$ acts only on drained fields. Four no-drain conditions are equivalent. Applying $\mu$ to a star's own field is excluded by Cassini. Globular clusters need the bare $G$ (>8σ). Gives the wide-binary prediction. |
| [sst mountain scale](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-mountain-scale/) | 34 + Lean | Derives the net-field rule from the action: an exact ownership split, least-energy (harmonic) registration, nested envelopes that telescope, four leading ports, and no anomalous Cassini quadrupole. |
| [closure surface](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/closure-surface/) | 16 + Lean | Two stagnation saddles at $\pm r_J$ define the closure surface from the field alone. Matter below the critical energy cannot leave its cell. The surface is anisotropic. |

**Premises still stated as premises.** The proofs establish the mathematics: the two roots, the forced geometry, the selected law, and where it acts. Three things remain physical premises tested against data. First, that TetB participates physically in the field. Second, the value of $a_0$: the galactic test takes its measured value, and closure saturation computes it from the electron as $K^2Gm_e/r_e^2=1.225\times10^{-10}$ m/s² [D], see [constants](../03-fundamental-constants/06-capstone-constants-suite.md). Third, that registration happens at the field's stagnation surface. A full CMB spectrum and relativistic composition of drained fields are open.

## Research continuity

Related engine synthesis: **Field equation; radial acceleration relation; bound/unbound states**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/00-start-here/01-the-other-root.md) · Git blob `bf87c14de917bdfb3a5181ed214e4e37c4715962`.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text, except corrections listed in the [audit log](../edition-notes/AUDIT_2026-11-28.md#corrections-to-preserved-originals) ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/00-start-here/01-the-other-root.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

*For ninety years astronomers have searched for the matter that holds galaxies together. A new reading of Einstein's equations suggests it was never missing. It was set aside.*

**Stephen Nelson** · Field Dynamics Research

---

On a clear autumn night, far from city lights, you can see the Andromeda galaxy with your own eyes: a faint smudge in the constellation that bears its name, light that left its stars two and a half million years ago. It looks still. It is not. Andromeda turns, like a slow pinwheel, its stars circling the centre at hundreds of kilometres every second.

In the late 1960s and 1970s the astronomer Vera Rubin and her colleague Kent Ford set out to measure exactly how fast. They expected the answer every physics student would have predicted. Near the centre, where most of the stars are packed, the orbits should be fast. Farther out, where the stars thin out, the pull of gravity should weaken and the orbits should slow down, just as Neptune creeps around the Sun far more slowly than Mercury does.

That is not what they found. Out at the edge, where the light fades almost to nothing, the stars and the gas between them were still moving as fast as the stars closer in. Galaxy after galaxy showed the same thing. Their rotation curves, the plots of orbital speed against distance from the centre, did not fall. They went flat.

It was as if the galaxies were holding on to their outer stars with far more gravity than the visible matter could supply. Something was missing, and the search for it became one of the great detective stories of modern science.

### The case of the missing mass

Rubin was not the first to notice. In 1933 the Swiss astronomer Fritz Zwicky measured how fast galaxies were moving within the Coma cluster, a swarm of more than a thousand galaxies, and concluded that the cluster should have flown apart long ago unless it contained far more mass than it showed. He called the unseen material *dunkle Materie*: dark matter.

For decades his suggestion sat at the edge of astronomy. Rubin's rotation curves moved it to the centre. If galaxies spin too fast for their visible matter, the reasoning went, then each one must be wrapped in an invisible halo of something else, something that pulls like ordinary matter but neither shines nor absorbs light. The standard model of cosmology now holds that this invisible substance outweighs ordinary matter by about five to one.

The idea has real successes, especially on the largest scales of the universe. But one thing about it has never changed: no one has ever caught a particle of it. Physicists have built extraordinarily sensitive detectors, deep underground, to catch the rare collision of a dark matter particle with an atomic nucleus. The most sensitive of them, the LUX-ZEPLIN experiment in a former gold mine in South Dakota, reported in December 2025 the largest dataset ever collected by such a detector, and once again found no sign of the particles it was built to find.

Absence of evidence is not evidence of absence. But after ninety years it is fair to ask whether we have been looking for the right thing.

### Milgrom's clue

In 1983 the Israeli physicist Mordehai Milgrom noticed something about the galaxy data that a missing substance does not easily explain. The trouble always begins at the same *acceleration*.

Acceleration is how quickly a velocity changes, and gravity is an acceleration: it is the rate at which a falling object picks up speed. At Earth's surface that rate is 9.8 metres per second, every second. Milgrom found that the stars in every galaxy, large or small, bright or faint, obey Newton's law as long as their acceleration stays above a certain tiny value. Below that value, they move faster than Newton allows. The threshold is always the same:

$$a_0 \approx 1.2 \times 10^{-10} \text{ metres per second per second.}$$

That number is almost unimaginably small. Push a toy car with a force that gives it an acceleration of $a_0$, and after an entire year of pushing it would be moving at about four millimetres per second, slower than a snail. It is a whisper of a pull.

To see where it matters, compare it with the actual pull of gravity in different places:

| Where | Pull of gravity | Compared with $a_0$ |
|---|---|---|
| Standing on Earth | 9.8 m/s² | about 80 billion times larger |
| The Sun's pull on Earth | 0.006 m/s² | about 50 million times larger |
| The Sun's pull on Neptune | 0.0000066 m/s² | about 55,000 times larger |
| The Milky Way's pull on the Sun | about 0.0000000002 m/s² | about twice as large |
| The outskirts of a galaxy | below $a_0$ | smaller |
| Andromeda's pull on the Milky Way | about 0.0000000000003 m/s² | about 300 times smaller |

Everything in our solar system sits far above the line, which is why Newton and Einstein work there with breathtaking precision. Our Sun, orbiting the centre of the Milky Way, sits almost exactly on it. The outer reaches of galaxies, and the space between them, lie far below. That is exactly where the mass goes "missing".

A missing substance would have to arrange itself, galaxy by galaxy, so that its effects always switched on at the same acceleration. That is a strange coincidence to ask of a cloud of particles. Milgrom proposed instead that gravity itself changes its behaviour below $a_0$.

### The dial

Milgrom's idea, made into a proper field theory with Jacob Bekenstein in 1984, is now called MOND, for Modified Newtonian Dynamics. Its heart is a single function, written $\mu$ and pronounced "mew", that acts like a dial.

You feed the dial one number, the ratio of the local gravitational pull $g$ to the threshold $a_0$:

$$x = \frac{g}{a_0}.$$

The dial returns a number between 0 and 1. When $x$ is large, as in the solar system, the dial reads almost exactly 1 and gravity behaves as Newton said. When $x$ is small, in the outskirts of a galaxy, the dial reads about $x$, and that small change has a large consequence: orbital speeds stop falling with distance, rotation curves go flat, and a galaxy's mass becomes tied to the fourth power of its rotation speed. That last relation, discovered by Brent Tully and Richard Fisher in 1977, is one of the tightest patterns in astronomy, and MOND predicts it rather than fitting it.

MOND works remarkably well for individual galaxies. In 2016 Stacy McGaugh, Federico Lelli and James Schombert showed that across 153 galaxies the observed gravitational pull follows the pull of the visible matter along one single curve, with almost no scatter, exactly as MOND expects. Dark matter halos can be tuned to reproduce that curve, but they do not explain why nature chose it.

MOND has a gap of its own, though. It tells you what the dial must do at the two extremes, but not what it does in between. Infinitely many functions behave correctly at both ends, and for forty years the choice between them was made by hand. A theory that leaves a whole function free has, in effect, a free function in it.

### The second root

To see where Gravity Field Dynamics, or GFD, enters the story, start with an equation every schoolchild meets:

$$x^2 = 4.$$

It has two answers, $x = 2$ and $x = -2$, and the equation does not prefer either. Its solution is the pair. Writing "$x = 2$" on its own is not a simpler version of the answer; it is a wrong answer, because it leaves out a number that satisfies the equation just as well. The only way to keep one root legitimately is to add a second condition that $x^2 = 4$ does not contain. If you are measuring the side of a square, you have one: lengths are positive. That condition comes from outside the equation, and the answer is only correct once it has been stated.

Einstein's general relativity contains an equation of exactly this kind. In its modern form, gravity is described by a *tetrad*, a set of four arrows at every point of spacetime, one pointing along time and three along space. The geometry of spacetime is built from the tetrad by multiplying it by itself, so the relation between them is quadratic, and like $x^2 = 4$ it has two roots. The two roots are mirror images of each other: one is the other reflected through a point, its arrows reversed.

General relativity keeps one of them. Physicists add a condition, that the tetrad must have the "proper" orientation, and the mirror-image root is discarded. In GFD's reading, 24 of the 64 numbers that describe how the arrows turn from place to place, the ones general relativity sets to zero, go with it.

Here the comparison with the square breaks down, and this is the heart of the story. For the square, the condition that removes $-2$ comes from the problem itself. For the tetrad, nothing in the equations supplies one: a proof in the GFD archive shows that the geometry of spacetime cannot even tell the two roots apart. The condition is added by hand. Algebraically, keeping one root of a quadratic without a reason contained in the equations is not solving the equation; it is solving a different, smaller one, and discarding half of the answer. In the solar system the missing half costs nothing measurable, which is why the choice went unquestioned for a century. Whether it costs something on the scale of a galaxy is exactly the question.

Physics has been here before. In 1928 Paul Dirac wrote down an equation for the electron that had solutions with negative energy. The natural move was to discard them as unphysical. Dirac did not. He took the second root seriously, and in 1932 Carl Anderson found the particle it predicted: the positron, the first antimatter.

GFD asks the same question of Einstein's tetrad. What if the second root is not spare, but real?

### Two tetrahedra in a cube

When you draw the four arrows of a tetrad in space, with the pattern its built-in geometry gives them, every pair of arrows alike and every arrow the same length, they are forced into a perfect shape: they point from the centre of a regular tetrahedron to its four corners. The mirror-image root points to the opposite four corners. Together the two tetrahedra interlock to form an eight-pointed star, the stellated octahedron, which fits exactly inside a cube, each tetrahedron taking alternate corners.

GFD calls the two tetrahedra TetA and TetB. TetA is the root general relativity keeps, the one we experience as ordinary space and time. TetB is its mirror image. The point where they meet, the centre of the cube, is called the Field Origin.

The claim is that gravity's field is shared between these two chambers, and that the dial $\mu$ measures the share carried by TetA. When $\mu = 1$, TetA carries everything, and gravity is exactly Einstein's. When $\mu$ is small, most of the field sits in TetB. What astronomers have been calling dark matter is, in this picture, TetB's share of the field: real gravity, from the root that was set aside.

### A tug of war

Here is the simplest way to see what the dial does. Picture a rope with a flag tied at its middle, and two teams pulling on it from opposite ends. However hard they pull, the rope never gets longer; all that changes is how much of it each team holds.

TetA pulls with the local gravitational field, $g$. TetB pulls with the fixed strength $a_0$. Each team's share of the rope is its own strength divided by the two together:

$$\mu = \frac{g}{g + a_0} = \frac{x}{x + 1}.$$

That is the whole constitutive law of GFD. In the solar system, TetA pulls billions of times harder than TetB, holds almost all of the rope, and gravity looks exactly as Newton and Einstein describe. When the local pull weakens to $a_0$, the two teams pull equally and the flag sits at the middle: each chamber carries half the field. In the outskirts of a galaxy, TetA's pull has faded far below $a_0$ and TetB holds most of the rope.

Of all the functions MOND allows, why this one? The archive's proofs, checked line by line by a computer proof assistant, give a precise answer. Swapping the two chambers is a symmetry, because TetA and TetB are mirror images. Applied to the kind of balance a capacity shared between two chambers obeys, that symmetry forces the odds between the teams to be a simple power of $x$. Only one power makes rotation curves flat, and it is the same power for which both teams' strengths are genuine accelerations, adding up to the field. That power gives $x/(x + 1)$. It is the curve astronomers call MOND's "simple" function, the one the data had already been quietly preferring.

There is a striking consequence. Each team carries its share of its own strength, so the field splits as

$$g = \mu\,g + \mu\,a_0.$$

TetA carries the familiar Newtonian part, $\mu g$. TetB carries $\mu a_0$, which can grow towards $a_0$ but can never exceed it, however much mass is present. The extra gravity has a ceiling, and the ceiling is $a_0$.

### The vortex

Watch water drain from a bathtub. It rarely goes straight down. Any slight swirl in the water is concentrated as it moves inward, and the column of water is stretched as it falls through the drain, which spins it faster still. A small leaf floating on the surface rides the flow and traces its shape, but the leaf does not set the strength of the vortex. The drain does. Close the drain, and the swirl slowly spreads and dies.

GFD reads a galaxy the same way. The stars and gas we see are the leaves: they ride the flow and trace it. TetA is the surface we can see. TetB lies beyond the throat of the vortex, past the Field Origin, where we cannot look directly. We know it only by its pull on what we can see, the way you would know a drain was open by watching the leaves.

Fluid physics even supplies an exact picture of a steady drain. In 1948 the Dutch physicist Jan Burgers found the precise solution for a vortex in which the drain's inward pull, the stretching of the column, and the spreading caused by the water's viscosity all balance. A stronger drain tightens the vortex's core and spins it up; a weaker one lets it spread; and far from the core, the swirl settles into a gentle flow that no longer depends on the drain's strength at all. The drain's influence is written in the core.

If galaxies are vortices with a TetB drain, why does the solar system show no trace of it? Two reasons. First, every object's own TetB stays inside it, and from outside, gravity reports only the total; the Sun's share is simply part of the Sun's measured pull. Second, the whole solar system rides inside the galaxy's vortex like a pebble in a stream. Zoom in on the pebble and the water around it looks level, because everything nearby is carried along together. Zoom out to the whole galaxy and you can see the stream running downhill. The galaxy's TetB is real, but across something as small as the solar system it is perfectly flat.

### Quiet, drive and brake

The tug of war gives a new way to read a galaxy. If you know how fast its stars move, you can work out the total gravitational pull at each distance from its centre. If you know how much starlight and gas it holds, you can work out the pull of its visible matter. A companion paper in the archive turns the observed speeds into a "decoded" mass using the dial, and compares it with the mass counted from the light.

The tug-of-war picture says exactly what that comparison measures. At each radius, it measures how hard TetB is actually pulling, set against its standard strength $a_0$. When the two masses agree, TetB is pulling with exactly $a_0$, and the galaxy's interior is quiet. When the decoded mass is larger, TetB is pulling harder than $a_0$: the drain is driving the rotation. When it is smaller, TetB is pulling more softly, and the drain is braking. The Milky Way and the galaxy NGC 3198 come out close to quiet, the galaxy M33 shows drive, and the small galaxy CamB shows brake.

The same arithmetic explains why we only see this in galaxies. A given change in TetB's pull shifts the decoded mass by tens of per cent in a galaxy's faint outskirts, but by parts in ten million where gravity is strong. Drive and brake are invisible in the solar system for the same reason TetB is.

### How to test it fairly

Any new idea about gravity has to be testable, and this one has a subtlety worth spelling out. Because the observed speed of a star already includes TetB's share, any law of gravity at all, looked at one galaxy at a time, can be made to look like GFD with some amount of drive or brake. Fitting rotation curves galaxy by galaxy cannot tell the difference.

What can tell the difference is the pattern across many galaxies. If GFD's law were wrong, the error would show up as the same apparent "drive" or "brake" in every galaxy at the same acceleration, because a law depends only on $x$. Genuine drive and brake belong to each galaxy's own drain and should vary from galaxy to galaxy with no common pattern. So the fair test is to stack hundreds of galaxies and ask whether the average TetB strength, measured at each acceleration, comes out flat at $a_0$. Another law leaves its fingerprint: the "bound" law GFD uses inside atomic nuclei, for instance, would show up in galaxies as an apparent drive that climbs with acceleration and reaches exactly the golden ratio, 1.618, at the point where the two chambers share the field equally.

The test has pitfalls of its own. Measurement errors in a star's speed enter both sides of the comparison and can masquerade as drive or brake at the extremes, so any honest analysis must simulate those errors first. And because $a_0$ was itself measured from galaxies, only the shape of the result counts as evidence, not its overall level. But the test is clear, and the data to run it already exist.

### What is proven, and what is not

It is worth being precise about what this story rests on, because the difference between mathematics and physics matters here.

The mathematics is solid. That the tetrad equation has two roots, that they are mirror images, that their arrows form the stellated octahedron inside a cube, that swapping the chambers forces the odds into a power law, that only one power gives flat rotation curves, and that the decoded mass measures TetB's pull against $a_0$: each of these has been proved and then checked by a computer proof assistant, Lean, which verifies every logical step.

The physics rests on a small number of clearly stated premises. That the second root is physically real is the central one. That TetB's strength is a fixed acceleration, $a_0$, is another; the galactic test takes its measured value, and the electron's closure relation computes it as $K^2Gm_e/r_e^2=1.225\times10^{-10}$ m/s². That a galaxy is a vortex whose drain is TetB is the framework's reading: the vortex equations and the decode identity are exact, and the reading identifies TetB with the drain. These are claims to be tested, and the stacked-galaxy test above is one way to test them.

### The root that was set aside

There is something quietly satisfying in the shape of this story. For ninety years astronomers have looked for the missing mass in the sky and in detectors deep underground. GFD suggests looking somewhere else: in the algebra of an equation we have been using for a century, at the root we chose not to keep.

Einstein's equations are not wrong in this picture. They are exactly right for TetA, the root they describe, and that is why they work so perfectly in the solar system, where TetA holds almost all of the rope. They only fall short at the scale of whole galaxies, where the faint pull of $a_0$ is no longer drowned out and the other team's hand on the rope becomes visible. If that turns out to be true, the missing mass was never missing. It was on the other side of the drain all along.

---

#### Further reading

- V. C. Rubin and W. K. Ford, *Rotation of the Andromeda Nebula from a Spectroscopic Survey of Emission Regions*, Astrophysical Journal 159, 379 (1970).
- F. Zwicky, *Die Rotverschiebung von extragalaktischen Nebeln*, Helvetica Physica Acta 6, 110 (1933).
- M. Milgrom, *A modification of the Newtonian dynamics as a possible alternative to the hidden mass hypothesis*, Astrophysical Journal 270, 365 (1983).
- J. Bekenstein and M. Milgrom, *Does the missing mass problem signal the breakdown of Newtonian gravity?*, Astrophysical Journal 286, 7 (1984).
- R. B. Tully and J. R. Fisher, *A new method of determining distances to galaxies*, Astronomy and Astrophysics 54, 661 (1977).
- S. S. McGaugh, F. Lelli and J. M. Schombert, *Radial Acceleration Relation in Rotationally Supported Galaxies*, Physical Review Letters 117, 201101 (2016).
- P. A. M. Dirac, *Quantised singularities in the electromagnetic field*, Proceedings of the Royal Society A 133, 60 (1931); C. D. Anderson, *The positive electron*, Physical Review 43, 491 (1933).
- J. M. Burgers, *A mathematical model illustrating the theory of turbulence*, Advances in Applied Mechanics 1, 171 (1948).
- LZ Collaboration, *LZ sets a world's best in the hunt for galactic dark matter*, Lawrence Berkeley National Laboratory (8 December 2025), [newscenter.lbl.gov](https://newscenter.lbl.gov/2025/12/08/lz-sets-a-worlds-best-in-the-hunt-for-galactic-dark-matter/).
- The GFD archive: [the tug-of-war proof](https://github.com/fielddynamics/research/tree/main/proofs/constitutive-law-tug-of-war), [Einstein's equation as the TetA partition](https://github.com/fielddynamics/research/blob/main/EINSTEIN_TETA_PARTITION.md), and [the decoding-mass letter](https://github.com/fielddynamics/research/tree/main/papers/letter-decoding-mass-from-rotation-curves).
