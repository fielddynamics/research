# The Other Root

> **Visual research edition** · DOC-02 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/00-start-here/01-the-other-root.md)
> This page is an expanded editorial reading of the source. The original page, with its full derivations, citations, HTML widgets and figures, is preserved unchanged below under [Original treatment](#original-treatment).

![The Other Root — explanatory diagram](../diagrams/00-start-here/01-the-other-root.svg)

## A galaxy poses a question

Imagine measuring the speed of stars as you move outward across a galaxy. A simple spherical model with most of its mass inside your orbit predicts a falling speed, $v\propto r^{-1/2}$. Observed outer rotation curves often stay approximately flat. This is the missing-mass problem. The standard cosmological explanation uses dark matter; GFD explores a different possibility: a nonlinear response of the gravitational field itself.

Milgrom’s acceleration scale $a_0\sim1.2\times10^{-10}\,\mathrm{m\,s^{-2}}$ identifies the regime where the discrepancy becomes prominent. Define $x=g/a_0$ and the GFD response $\mu=x/(1+x)$. The spherical relation becomes

$$g_{\rm bar}=\frac{g^2}{a_0+g},\qquad g=\frac{g_{\rm bar}+\sqrt{g_{\rm bar}^2+4a_0g_{\rm bar}}}{2}.$$

The other quadratic root is negative when $g_{\rm bar}>0$ and is not a positive acceleration magnitude. The narrative's “other root” motivates a second sector; it should not be confused with proof that the negative root is a physically realized gravitational chamber.

## The proposed mechanism

GFD describes the field through TetA, the observable exterior, and TetB, a proposed interior sector coupled through the Field Origin. A galaxy is a bound field object in the current framework even when its exterior response is drained. The two-chamber picture is a hypothesis about the origin of the nonlinear law, whereas the spherical equation is a calculable prediction once the law is adopted.

## A fair test

Use the same photometric mass, distance, inclination and stellar mass-to-light conventions in every forward comparison. Use independently measured baryonic mass for the inverse comparison. Rotation curves alone cannot distinguish a microscopic GFD interpretation from the identical simple MOND interpolation. Lensing, external-field behaviour and cosmology provide separate tests. See [the constitutive law](../02-gravitation/03-constitutive-law-mu-x.md) and [rotation curves](../04-galactic-dynamics/01-rotation-curves.md).

## Formal proof foundations — November 2026

The missing-mass narrative now has a theorem-backed response: endpoint, exchange closure and degree-one coupling uniquely select the simple law within that class. The tug-of-war proof supplies the quiet/drive/brake diagnostic, while the NET Field and mountain proofs locate where the law acts. A galaxy is a bound field object that can possess a drain; an unbound tile is a different object. These results support a precise alternative to a phenomenological interpolation, without claiming that all cosmological evidence has been resolved.

| Proof | Recorded checks | Result established |
|---|---:|---|
| [constitutive law exchange symmetry](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-exchange-symmetry/) | 36 + Lean | Endpoint, exchange closure and degree-one coupling uniquely force mu=x/(1+x), including reciprocal inversion; premise counterexamples are supplied. |
| [constitutive law tug of war](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-tug-of-war/) | 42 + Lean | Scalar share and exchange law, degree-one equivalence, quiet/drive/brake diagnostic, bound-law counterexample. |
| [net field rule](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/net-field-rule/) | 122 + Lean | Drainless/ drained law separation, equivalence of four no-drain conditions, host/free-fall split, shell and wide-binary predictions. |
| [sst mountain scale](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-mountain-scale/) | 34 + Lean | Ownership split from action, harmonic least-energy sweep, overlapping envelopes, telescoping, four leading ports, anisotropic shell result and field kink. |
| [closure surface](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/closure-surface/) | 16 + Lean | Jacobi stagnation saddles define the energy barrier; below-critical matter remains in its connected cell, and the boundary is anisotropic. |

## Research continuity

Related engine synthesis: **Field equation; radial acceleration relation; bound/unbound states**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/00-start-here/01-the-other-root.md) · Git blob `bf87c14de917bdfb3a5181ed214e4e37c4715962`. The original source is preserved; the proof foundations above distinguish established mathematical results, conditional theorems and remaining physical identification questions.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/00-start-here/01-the-other-root.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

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

The physics rests on a small number of clearly stated premises. That the second root is physically real is the central one. That TetB's strength is a fixed acceleration, $a_0$, is another, and its numerical value is measured, not derived. That galaxies are vortices with a TetB drain is the framework's picture, consistent with the equations but not yet derived from them. These are claims to be tested, and the stacked-galaxy test above is one way to test them.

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
