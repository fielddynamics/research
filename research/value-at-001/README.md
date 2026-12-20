# The value at 001: teleparallel torsion as the field, and TetB's share of it

*Exploration note, Field Dynamics Research, 20 December 2026. Status: research, not a paper and not a proof. Verification: `python -m pytest -q` in this folder (31 exact checks in two files, sympy, about 7 seconds).*

`teleparallel` `Weitzenböck` `torsion` `T^0_01` `free fall` `vortex` `BIMOND` `addresses` `Walsh read` `TetA` `TetB` `exploration`

---

## Why look

Chapter 5 of the monograph follows one torsion component, $T^0{}_{01}$, the difference between the readings 5 and 1. It ends by asking what sets that component's value, the number that belongs in the triangle $001$. Chapter 6 asks how TetA and TetB share the response as the field weakens. A single derivation that answered both would join Chapters 2, 5, 7 and 8. Its missing step is to show that one action, keeping both roots, gives the quasi-static equation $\nabla\cdot[\mu\nabla\Phi] = 4\pi G\rho$ with $\mu = x/(1+x)$ as the split between the roots of the torsion that carries the field.

This note explores that step: what value $001$ holds, what TetB's share of it is once the existing proofs are put together, where the field sits on the 64 addresses, what Proof 26's Walsh read makes of it, which tiles a candidate principle would choose, and how TetB's share enters the SST's static field equation. It builds on the November note [Two connections and the dual chamber](../two-connection-dual-chamber/), which already found that the time leg's acceleration is torsion, that the two roots have the same Weitzenböck connection, that the axial torsion switches on with rotation, and that two independent tetrads on opposite roots give BIMOND's composition. Much of what follows is standard: teleparallel kinematics in sections A–C, and Milgrom's bimetric MOND in section F. Each section says which parts are prior work and which are GFD's.

Conventions follow Chapter 5 and Proof 6: $\nabla_\mu e_\nu = \Gamma^\lambda{}_{\mu\nu}e_\lambda$ with $\mu$ the direction of the step, $T^\lambda{}_{\mu\nu} = \Gamma^\lambda{}_{\mu\nu} - \Gamma^\lambda{}_{\nu\mu}$, $\eta = \mathrm{diag}(-1,1,1,1)$, $x^0 = ct$.

## The setting

Take a static frame, with the clock leg $e^0 = N\,dx^0$, lapse $N = e^{\Phi/c^2}$, and spatial legs $e^i = e^{-\Psi/c^2}dx^i$. The *Weitzenböck rule* is the rule that carries every leg of this frame parallel, $\Gamma^\lambda{}_{\mu\nu} = e_a{}^\lambda\,\partial_\mu e^a{}_\nu$. It keeps the metric and has no curvature (checks A1–A3, standard). By Proof 6's Theorem 3 it is therefore the Levi-Civita rule plus the contorsion built from its torsion, and check A7 confirms that for this frame. This is the geometry of teleparallel gravity, which goes back to Einstein's distant parallelism of 1928 and is set out in Aldrovandi and Pereira's *Teleparallel Gravity* (2013).

## What the checks find

**1. The value at 001 is the field along $x$ [T, exact; standard teleparallel kinematics].** In Chapter 5's convention
$$T^0{}_{01} = -\frac{\partial_x\Phi}{c^2} = \frac{g_x}{c^2},$$
exactly, for every $\Phi$ (check A4). It is minus the acceleration of the clock leg (A5), so Proof 14's $y = c^4 a\cdot a/a_0^2$ [D] is the squared boost torsion, $c^4 g^{ij}T^0{}_{0i}T^0{}_{0j}/a_0^2$ (A6). The November note found the same object in another index order. At the ring $x = 1$ the value is $a_0/c^2 \approx 1.3\times10^{-27}\,\mathrm{m^{-1}}$.

**2. Chapter 5's two worked rules are gravity and swirl [T, exact].**
- With flat spatial legs and a field along $x$, the only torsion is $T^0{}_{01} = -T^0{}_{10} = g_x/c^2$ (B1). That is the pattern of Chapter 5's Example 1, the boost, with $k = g_x/c^2$.
- In flat spacetime, rulers turning at angular rate $\Omega$ about $z$ give, at $t = 0$, the rule $\Gamma^1{}_{02} = k$, $\Gamma^2{}_{01} = -k$ and nothing else (B2). That is Chapter 5's Example 2, the rotation, with $k = \Omega/c$.

So the boost carries a field and the rotation carries a turning frame.

**3. This value does not record the root [T, exact].** A static field has no axial torsion on either root (B3). The Weitzenböck rule has a zero spin connection, and by Proof 6's Proposition 2(c) handing over zero gives the same rule, so both roots carry the same $T^0{}_{01}$ (B5). Only the turning frame has an axial torsion, and it reverses with the root (B4), as in Chapter 5's Proposition 3. **So a single frame supplies the value at 001 but none of the split between TetA and TetB.** That agrees with the November note's first result. The split enters with a second frame on the other root, in section F.

**4. The law of motion decides whether the value is felt [T, exact; standard].** A body at rest does not fall along the Weitzenböck rule's straightest paths: the rule's $\Gamma^i{}_{00}$ is zero (C1). Along the metric's geodesics it falls towards lower $\Phi$, with $d^2x^i/d\tau^2 = -e^{2\Psi/c^2}\partial_i\Phi/c^2$ (C2). For a body at rest the contorsion cancels the Levi-Civita term exactly (C3). Teleparallel gravity uses the metric's geodesics, its "force equation", not the rule's straightest paths. This is Chapter 5's second missing law, made concrete: the same value at $001$ moves a body under one law and not under the other.

**5. A vortex picture [the picture is a reading; the kinematics is exact].** In a Rankine vortex a fluid element spins at half the vorticity: at $\Omega$ in the core and not at all outside (D1). A frame whose rulers turn with the fluid elements, its clock held at rest in the lab, therefore has rotation torsion $k = \Omega/c$ in the core and zero outside (D2). A frame whose clock also moved with the fluid would tilt its time leg as well; that case is not computed here. The galaxy-as-vortex picture of the framework has both kinds of torsion side by side: the boost kind carries the field towards the drain, the rotation kind carries the spin of the core. Nothing here derives that picture; it only shows that each kind of torsion has a vortex counterpart.

## TetB's value at 001, assembled from the proofs

**Most of this section is Milgrom's bimetric MOND.** In BIMOND (M. Milgrom, *Bimetric MOND gravity*, Phys. Rev. D 80, 123536, 2009, arXiv:0912.0790; and *Matter and twin matter in bimetric MOND*, arXiv:1001.4444, 2010) gravity has two metrics, ordinary matter feels one of them, and the difference between their connections, $C = \Gamma - \hat\Gamma$, acts like a gravitational acceleration. At low speeds there are two potentials, $\phi$ felt by matter and $\hat\phi$. Milgrom singles out couplings with $\alpha + \beta = 0$ because they make the equations simple: the weak field becomes his quasilinear MOND (QUMOND; *Quasi-linear formulation of MOND*, MNRAS 403, 886, 2010), in which $\phi - \hat\phi$ is an ordinary Newtonian potential. Proof 9's Theorem 1 adds that this happens only when $\alpha + \beta = 0$. He leaves the interaction function $\mathcal M$ unspecified apart from its two limits. The cap on the second field, $(1-\mu)g = \mu a_0 < a_0$, is the elementary algebra of the simple interpolating function, the form Famaey and Binney (2005) preferred on rotation-curve data.

**What GFD's proofs add** to that dynamics:

| Piece | Source |
|---|---|
| The couplings must be opposite: a second metric carried by a frame on the negative root, $\det\hat e < 0$, with the same coupling enters with the opposite sign, because the tetrad Einstein–Hilbert density is $\det(e)\,R$. | Proof 9, Lemma 1 [T+L] |
| Milgrom's free function in closed form: requiring BIMOND to realise $\mu(x) = x/(x+1)$ fixes $\mathcal M = 2x - 1 + 2b - b^2 + 2\ln b$, $b = 1/(1+x)$, the Legendre dual of AQUAL's $F$. | Proof 9, Theorems 2–3 [T+L, with Gauss's law in spherical symmetry cited rather than formalised] |
| The law itself, $\mu(x) = x/(x+1)$, under stated premises, and the reading $g = \mu g + \mu a_0$: TetA carries $\mu g$, TetB carries $\mu a_0$. | Proofs 7 and 18, exchange symmetry and the tug of war [T+L within their premise classes] |
| The second metric read as TetB, the parity root that the tetrad scheme proves exists. | GFD's reading |
| The split acts only on a drained field; inside a drainless system TetB's share is zero. | The net-field rule [T+L algebra, premises stated] |

Section A adds that a frame's boost torsion is its own field over $c^2$, which is standard teleparallel kinematics. Putting these together:

| Check | What it shows |
|---|---|
| F1 | Each frame carries its own values on all four faces. With lapses $e^{\phi/c^2}$, $e^{\hat\phi/c^2}$ and spatial legs $e^{-\psi/c^2}$, $e^{-\hat\psi/c^2}$: the clock face holds $-\partial_k\phi/c^2$ on the first root and $-\partial_k\hat\phi/c^2$ on the second, and each spatial face $i$ holds $\partial_k\psi/c^2$ and $\partial_k\hat\psi/c^2$ for the two directions $k \neq i$. |
| F2 | The second frame lies on the negative root, $\det\hat e = -\sqrt{-\det\hat g}$, which is what gives it the opposite coupling (Proof 9, Lemma 1). |
| F3 | The difference of the two values is the field of $\phi - \hat\phi$, Milgrom's connection difference read at $001$. |
| F4 | Realising $\mu$ splits the total $x$ into the Newtonian part $\mu x$ and the second frame's $\mu = (1-\mu)x$, in units of $a_0$. |
| F5 | The one-potential and two-potential energies are Legendre duals, $F(x^2) + y^2 + \mathcal M = 2xy$ (Proof 9, Theorem 3). |
| F6 | **TetB's value at $001$ is $\mu a_0/c^2 = (1-\mu)g/c^2$, below $a_0/c^2$ and tending to it.** Matter's frame holds the total $g/c^2$, and the difference, $\mu g/c^2$, is the Newtonian share. Newtonian to TetB stands at $x$, and on the ring each holds $a_0/(2c^2) \approx 6.7\times10^{-28}\,\mathrm{m^{-1}}$. |

So the triangle $001$ holds a definite number on each frame, and so does every triangle the field fills on the other three faces (next section). In matter's frame it reads the total field, $g/c^2$. In TetB's frame it reads TetB's share, $\mu a_0/c^2$, the quantity the tug of war calls TetB's pull. TetA's share, the Newtonian part $\mu g/c^2$, is the difference between the two frames' values. In the decoding-mass letter's terms this is the quiet case, $w = a_0$.

## Where the field sits on the 64 addresses

Proof 23's Theorem 5 gives an explicit dictionary from the 64 paired addresses $(i, j, k)$ to the 64 connection slots. The face digit $i$ is the upper index, so face 0 holds the clock leg's components and faces 1, 2, 3 hold the spatial legs'. The 40 with-pointing addresses go to the symmetric slots and the 24 against-pointing addresses to the torsion slots, and the map commutes with the even permutations of the four labels ($A_4$). The checks use the proof's own function, copied from its verifier (G1). BIMOND has no counterpart to this structure.

**Under that dictionary a static field fills all four faces [T, exact, conditional on the dictionary] (G2).** The check uses the computed Weitzenböck rule of a static frame with $\Psi = \Phi$, which is $\gamma = 1$, as in general relativity and in the SST at leading order. Its torsion sits as follows:

| Face | Leg | Torsion addresses | Value |
|---|---|---|---|
| 0 | clock | $001$, $002$, $003$ | $T^0{}_{0k} = g_k/c^2$, all three components |
| 1 | $x$ | $112$, $113$ | $T^1{}_{1k} = -g_k/c^2$ for $k = y, z$ |
| 2 | $y$ | $221$, $223$ | $T^2{}_{2k} = -g_k/c^2$ for $k = x, z$ |
| 3 | $z$ | $331$, $332$ | $T^3{}_{3k} = -g_k/c^2$ for $k = x, y$ |

So the field appears on every face. The clock face holds all three components. Each spatial face holds the two components that do not run along its own leg, with the opposite sign: the clock leg stretches as $e^{\Phi/c^2}$ and the spatial legs as $e^{-\Phi/c^2}$. Twelve symmetric entries fill with-pointing addresses alongside them. With flat spatial legs, as in Chapter 5's Example 1, only face 0 fills.

On face 0 the torsion fills three of the four sub-triangles of the central child, the triangle Proof 23 calls the first-level intersection with the other chamber. On each spatial face it fills two of them.

**Which face is forced; the triangle within a face is not (G3).** Proof 23 says that covariance does not select a unique dictionary. A second $A_4$-equivariant, face-preserving, graded dictionary, which exchanges the two against-pointing families, puts the torsion at $(i, k, i)$ instead of $(i, i, k)$: $010$, $020$, $030$ on face 0, and the centres of two corner children on each spatial face. The faces and the count per face (3, 2, 2, 2) are the same under both, and the symmetric entries do not move.

## What Proof 26's Walsh read makes of it (exploration)

Proof 26 reads the 64 addresses with three commuting radix-4 Walsh sweeps and keeps the directions left fixed by its order-3 rotation of the labels, $0 \mapsto 0$, $1 \mapsto 2 \mapsto 3 \mapsto 1$: the common record and 21 invariant contrasts, 22 directions in all (its Theorem 5).

**The invariant read sees only one component of the field [T, exact, for both dictionaries] (H1).**
- The rotation Proof 26 uses is exactly the part of the dictionary's $A_4$ that fixes label 0. Reading label 0 as the time leg, it is the group of even permutations of the three spatial legs: the rotation of space by a third of a turn about the direction $(1,1,1)$, which in Letter 1's construction is the normal $v_1$ of the face with uniform signs.
- Because the dictionary commutes with that rotation, the 22 invariant directions register the whole four-face field $\mathbf E$ only through $E_1 + E_2 + E_3$, its component along $(1,1,1)$. A field perpendicular to $(1,1,1)$ has zero overlap with all 22.
- Quantitatively, the field's address vector has the same length in every direction, and the fraction of it in the invariant directions is $\cos^2\theta$, with $\theta$ the angle between the field and $(1,1,1)$. The rest lies in the other 42 directions. Since the Walsh read is orthogonal and commutes with the rotation, the fraction is the same before and after the read.

This is a consequence of symmetry, not of dynamics. What it tells us is negative but useful: the 21 invariant contrasts, which carry the exponent of G's form in Proof 26, are not a read of a field's direction. The direction lives in the non-invariant part of the complete read.

Giving the read's grades different gains, as Proof 26's Theorem 8 does for its three detail grades, makes its response to the field depend on the field's direction unless the gains satisfy conditions. In a first pass on the face-0 part of the field, those conditions changed from one dictionary to another, so no result is drawn from them here.

## Which tiles: a candidate principle (exploration)

Section G left two families for the field's torsion: the corners of each face's central child, $(i, i, k)$, or the centres of its corner children, $(i, k, i)$. The checks in `test_which_tiles.py` gather what would be needed to choose. The choice is global: one relabelling of the legs carries face 0 onto every other face, so a table uses corners on every face or centres on every face.

**I1. The two families lie in different places [T, exact].** Proof 23 subdivides the faces of one solid, $\mathrm{conv}(S)$; the other is $\mathrm{conv}(-S)$. Every tile whose child digit equals its face digit, which includes the corner family $(i, i, k)$, lies in the other solid as well: it is on the central octahedron, where the two chambers overlap. Every other tile, including the centre family $(i, k, i)$, has its centroid outside the other solid, on an exposed spike. Spatial parity, $x \to -x$, keeps the overlap and carries each solid's spikes onto the other's. This is Proof 23's own description of the central child, as the first-level intersection with the other chamber, checked tile by tile; it holds whichever solid is called TetA.

**I2. The two families of torsion components behave differently under the roots [T, exact].** Proof 5 splits the 24 torsion components into 12 *incident* ones, $T^l{}_{mn}$ with $l \in \{m, n\}$, and 12 *non-incident* ones. The check confirms:
- every static field's torsion is incident, and so is the whole vector torsion $v_k = T^l{}_{lk}$, which is read without an orientation and is the same on both roots;
- the turning rulers' torsion is non-incident, and so is the whole axial vector, which is read with $\varepsilon$ and reverses with the root (B4).

The vector, axial and tensor parts are the standard decomposition of torsion (Hayashi and Shirafuji, Phys. Rev. D 19, 3524, 1979). Proof 5 places them in the two families, given the magnitude reading $|\eta| = I$.

**I3. One matching principle selects the corners [T for the selection; the principle is a reading].** Suppose that what the two roots read alike sits where the two chambers overlap, and what they read oppositely sits where they are apart. Every equivariant, face-preserving, graded dictionary is fixed on the incident family by the face-0 tile it gives to $T^0{}_{01}$. Of the six possible tiles, exactly three, $001$, $002$ and $003$, put every incident component on the overlap. Those choices also put every non-incident component on the spikes. Proof 23's table is one of them; the alternative is not. On face 0 all three choices fill $001$, $002$, $003$; on each spatial face they fill two of the three corners, and which two is still a free choice.

So the corners have a geometric argument behind them, if the principle is accepted. Under it, the field's torsion, root-blind, sits on the overlap of the chambers, and the swirl's chirality, which tells the roots apart, sits on the spikes. The principle agrees with the framework's reading that TetB is reached through the Field Origin, but it is not derived from any action.

## Where TetB's share enters the SST (exploration)

**J1. TetB's share enters the static field equation only through the clock face [D, under Proof 13's premise; the algebra is exact].** Proof 13 writes the SST's static Lagrangian as a curvature part plus the added function $H = F - y$, with $p = \nabla\Phi$ and $q = \nabla\Psi$:
$$\mathcal L = \frac{1}{8\pi G}\Big[|q|^2 - 2\,p\cdot q - a_0^2\,H(y)\Big] - \rho\Phi, \qquad y = \frac{|p|^2}{a_0^2}.$$
In torsion, the clock face carries $A = -p/c^2$ and the spatial faces carry $b = q/c^2$. The curvature part is $c^4(|b|^2 + 2A\cdot b)$: the clock face never appears squared, which is the November note's finding that the teleparallel torsion scalar has no $|\nabla\Phi|^2$ term. The added term reads the clock face alone.

In the field equation $\nabla\cdot[q - (1-\mu)p] = 4\pi G\rho$, the curvature part supplies $q$ and the clock-face term supplies $-(1-\mu)p$, whose size is $(1-\mu)g = \mu a_0$. With $\Psi = \Phi$ the flux is the Newtonian $\mu p$. So TetB's share enters through the clock face only, and its size there is $c^2$ times TetB's value at $001$ from section F. The single-metric SST and the two-frame reading give the same number at the same place.

Put together with I3, and only under that principle: TetB's share is read on the clock face's corner tiles $001$, $002$, $003$, which lie in both chambers.

## Premises, stated so that they can be tested

- *The second frame is TetB's.* The two-potential proof works with BIMOND's second potential on a frame of the negative root. Reading that frame as TetB is the framework's reading of the second root, which the tetrad scheme proves exists.
- *The law is imported.* The two-potential proof requires BIMOND to reproduce $\mu(x) = x/(x+1)$; it fixes Milgrom's free function from that requirement. The law itself comes from the tug-of-war and exchange proofs, under their stated premises.
- *Matter's frame reads the total.* Matter couples to the first potential, so the value it meets at $001$ is $g/c^2$; TetB's share appears as the second frame's value and as the gap between the total and the Newtonian part.
- *The weak field.* BIMOND's two metrics have the potentials $\phi$ and $\hat\phi$ at leading order in the weak field, so reading them as the two frames' lapses is a leading-order identification; F1–F3 are exact for those lapses.
- *A drained field.* By the net-field rule the split applies to a galaxy's net field. Inside a drainless system, such as the solar system, TetB's share is zero and the value at $001$ is the Newtonian field.
- *$\gamma = 1$.* Sections G and H use a static frame with $\Psi = \Phi$. For matter's frame this is general relativity's weak field and the SST's at leading order in the quasi-static weak field (Proof 13, [D]). For TetB's frame, reading its four faces as $\pm\mu a_0/c^2$ assumes $\hat\psi = \hat\phi$ as well; that is not shown here.
- *The matching principle.* I3's rule, that root-blind content sits on the overlap and root-resolving content on the spikes, is proposed here as a reading. It is not derived.
- *Proof 13's added function.* J1 uses Proof 13's split of the static Lagrangian into a curvature part and $H = F - y$; the choice of $H$ is that proof's premise.
- *The dictionary.* Sections G and H use Proof 23's dictionary, which is pre-metric and one of several equivariant choices. Its face-to-label identification is the proof's; reading label 0 as the time leg is this note's.

## What this note does not show

- **No law from the frames alone.** $\mu(x)$ enters through the two-potential proof's requirement, not from a variation of the two frames themselves. Deriving it there is still open.
- **No root signal in a single static frame.** One frame's value at $001$ is the same on both roots (B3, B5); the root enters through the second frame's orientation (F2) and its opposite coupling.
- **No unique address from the rules alone.** The face of each component is fixed by the dictionary's rules, but its triangle within the face is not: the clock face's torsion sits at $001$–$003$ under Proof 23's dictionary and at $010$–$030$ under another (G3). The matching principle of I3 selects the corners, but it is a proposed reading, and it still leaves a three-fold choice of corners on each spatial face. The dictionary also gives no derivative law (Proof 23).
- **No meaning in the count.** The $\gamma = 1$ field fills 21 of the 64 addresses, 9 with torsion and 12 with symmetric entries. That is the number of nonzero connection components of this frame. It is not Proof 26's 21 invariant directions, which are combinations of addresses, and not the coupling polynomial's $f(4, 1) = 21$.
- **No prediction beyond BIMOND here.** Sections F–H add a derived sign, a closed-form interaction function, a reading of the second metric and an address, but no observable that BIMOND with Proof 9's $\mathcal M$ would not also give. The one physical difference in play is the net-field rule's restriction to drained fields, which has its own tests (the Cassini quadrupole, Palomar 14 and Palomar 4, wide binaries) and is not tested here.
- **No choice of law of motion.** Section C shows the choice matters; it does not make it.
- **No choice between the two reversals.** Which of spatial parity and total inversion takes TetA to TetB physically is open, as in Chapter 4. The two-potential proof uses spatial parity.
- **Known issues with torsion-based actions.** Writing the SST's $F(y)$ as a function of the boost torsion puts it in the family of theories built from functions of torsion, often called $f(T)$ gravity. The family grew from Ferraro and Fiorini's Born–Infeld deformation of teleparallel gravity (Phys. Rev. D 75, 084031, 2007) and Bengochea and Ferraro's $f(T)$ cosmology (Phys. Rev. D 79, 124019, 2009). Li, Sotiriou and Barrow (Phys. Rev. D 83, 064035, 2011) showed that the action and field equations of such theories are not invariant under local Lorentz transformations; replacing partial derivatives by Lorentz-covariant ones restores the invariance but generally changes the dynamics. The SST's $y$ is not the teleparallel torsion scalar (November note, result 2), so whether those issues carry over has to be checked, not assumed.

## How it fits the monograph

The checks answer Chapter 5's closing question under the premises above: the triangle $001$ holds the field, and on TetB's frame it holds TetB's share, $\mu a_0/c^2$. Under Proof 23's dictionary, $001$ is exactly where the boost torsion $T^0{}_{01}$ of that field sits, and the same field also fills two triangles on each of the other three faces. They also answer Chapter 6's question in the same terms, since TetA's share and TetB's value at $001$ stand at odds $x$. They do not change any chapter yet. What remains is to obtain $\mu$ from a variation of the two frames rather than importing it.

## How to run

```
python -m pytest -q test_value_at_001.py test_which_tiles.py
```

Every check is exact. The two decimals in the text, $a_0/c^2 \approx 1.3\times10^{-27}\,\mathrm{m^{-1}}$ and $a_0/(2c^2) \approx 6.7\times10^{-28}\,\mathrm{m^{-1}}$ at the ring, use $a_0 = 1.2\times10^{-10}\,\mathrm{m\,s^{-2}}$ (measured) and $c = 299\,792\,458\,\mathrm{m\,s^{-1}}$.
