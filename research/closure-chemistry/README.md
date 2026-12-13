# Closure chemistry: an algebraic exploration

*Research note · Gravity Field Dynamics (GFD) · Field Dynamics Research · December 2026*

`exploratory` `atomic-structure` `Hadamard` `AQUAL` `bound-law` `screening` `hybridisation` `shell-closure`

**Status: exploratory [E].** This folder asks what a chemistry model built from three existing pieces of GFD would have to contain, and tests the algebra of each candidate link. The pieces are the Hadamard read ([Proof 26](../../proofs/recursive-field-closure-response/), [Proof 31](../../proofs/hadamard-vortex-return/)), the shell reflection obstruction ([Proof 32](../../proofs/shell-reflection-obstruction/)) and the AQUAL energy with its bound branch ([AQUAL consolidation](../aqual/)). The identities below are exact and checked by script. The physical readings are the framework's and are labelled as readings. No energy in electronvolts is derived here, and no Lean formalisation is included.

[Brainstorm and task list](PLAN.md) · [Algebra script](explore_closure_chemistry.py) · [75 checks](verify_output.txt) · [Data comparison](compare_with_data.py) · [12 checks](compare_output.txt)

---

## The question

The nuclear lab predicts binding energies in MeV. A chemistry model needs more than an energy: it needs states, an occupation law, a clock or energy scale, and a rule for what a closed shell presents to its neighbours. The candidate studied here assigns one existing GFD structure to each.

| Layer | What chemistry needs | Candidate GFD structure | Tested in |
|---|---|---|---|
| READ | orbitals and their labels | the four-point Hadamard read; harmonic polynomials on the frame space $V=\mathbb R^4$ | C, D |
| SETTLE | fill, screening, shell energy | the constitutive law as an occupation law; the depth tower of work potentials | A, B, E |
| CLOCK | level spacing and return time | closure-cycle time $dt = r\,ds$; the $s$–$p$ splitting as the read clock | D, G |
| REGISTER | what a closed shell shows | a completed block is a pointer: inventory kept, contrast gone | B, F |

**Premise carried throughout.** An atom is treated as a drainless bound system ([`llms.txt`](../../llms.txt), Rule 16): the field between nucleus and electron is Coulomb's, unmodified. Section H shows why. The constitutive law therefore enters only as an occupation and screening law, never as a change to the nucleus's own field.

---

## What was found

### A. One nesting map generates both laws [T, script]

The repository records the two work potentials separately: $W_0(q) = -q-\ln(1-q)$ for the one-directional law and $W_1(q)=q^2/2+q^3/3$ for the bound law ([algebraic bridges](../unified-closure-action/algebraic-bridges/)). Here $q = x(1-\mu)$ is the TetB pull in units of $a_0$.

$$W_0(q)=\sum_{k\ge 2}\frac{q^k}{k},\qquad W_1(q)=\frac{q^2}{2}+\frac{q^3}{3}.$$

The bound potential is the one-directional potential cut after its cubic term. Cutting after the term of degree $d+2$ gives a law of **depth** $d$:

$$x = q+q^2+\dots+q^{d+1},\qquad \frac{\mu}{1-\mu} = q+q^2+\dots+q^{d}.$$

The odds at depth $d$ are the drive at depth $d-1$. Equivalently the odds are the $d$-th iterate of one affine map,

$$r_d = T_q^{\,d}(0),\qquad T_q(r)=q\,(1+r),\qquad r_\infty=\frac{q}{1-q}.$$

- Depth 1 is the bound law $x(1-\mu)^2=\mu$. The fixed point is the one-directional law $\mu=x/(1+x)$.
- Every depth has $\mu\to x$ in the deep field. In a strong field $1-\mu\sim x^{-d/(d+1)}$ and the TetB pull grows as $x^{1/(d+1)}$. The pull is capped at $a_0$ only at the fixed point.
- Both $\mu$ and the pull increase with $x$ at every depth. Exchange symmetry holds only at the fixed point.
- The clock factor is $w = 1/(1-\mu) = 1+q+\dots+q^{d}$. At depth 2 it has the form of the coupling polynomial, $1+q+q^2=f(q,+1)$. This is an identity of forms, not an identification of $q$ with $K$.

*Reading [E].* A drain is a closure of unbounded depth. A nucleus is the first iterate. Which depth, if any, describes electrons in an atom is open (Section E).

### B. The constitutive law is two-state statistics, and Proof 32's loads are its second cumulant [T, script]

- $\mu = x\,\frac{d}{dx}\ln(1+x)$: the share is the mean occupation of one two-state mode at fugacity $x$. Repeating $x\,d/dx$ gives the Bernoulli cumulants $\kappa_1=\mu$, $\kappa_2=\mu(1-\mu)$, $\kappa_3=\mu(1-\mu)(1-2\mu)$.
- Exchange $x\to1/x$ sends $\kappa_1\to1-\kappa_1$ and $\kappa_n\to(-1)^n\kappa_n$.
- $\tfrac12F(x^2) = \tfrac12x^2-[x-\ln(1+x)]$. The bracket is the difference between the Boltzmann and Fermi grand potentials of that mode.
- AQUAL's response eigenvalues are $\kappa_1$ across the field and $\kappa_1+\kappa_2$ along it.
- For any occupancy of $A$ of the 64 addresses, the Walsh contrasts satisfy $c_0=A$ and $\sum_{a\ne0}c_a^2=A(64-A)=64^2\kappa_2$, with $x=A/(64-A)$ the number of particles per hole. Particle–hole conjugation reverses every contrast and sends $x\to1/x$.
- For sequential filling the three detail grades split that total into three nested loads with closed forms. A completed block carries no contrast below its own level ([Proof 26](../../proofs/recursive-field-closure-response/), Theorem 6).
- Proof 32's pair load $U(k)=k(L-k)/L$ is $L\kappa_2$. Its theorem, that functions of the loads agree at reflected steps, is the statement that $\kappa_2$ is exchange-even. The asymmetry between entering and leaving a shell comes only from the reflection-odd part of a correction. The lowest such term is a signed load $\sigma(i)U(j)+U(i)\sigma(j)$, with $\sigma=2\mu-1$.

*Reading [E].* Shell fill plays the role of the share, and shell reflection plays the role of the TetA–TetB exchange. The variable is particles per hole, not $g/a_0$, so this is the same function in a different setting, not the same physical quantity.

### C. Shell counts are polynomial spaces on the frame space [T counts; E reading]

- $\dim \mathrm{Sym}^k(V)$ is the tetrahedral number $T(k+1)$, the number Paper XI starts from. Twice it gives the oscillator closures 2, 8, 20, 40, 70, 112.
- Harmonic polynomials of degree $k$ on $V$ have dimension $(k+1)^2$, the Coulomb shell $n=k+1$ (Fock 1935).
- Filling by $n+l$ (Madelung; Janet's left-step table) closes at 2, 4, 12, 20, 38, 56, 88, 120 $=T(m)+[m\ \mathrm{odd}](m+1)/2$. Every second closure is one odd level, $T(2j)=\dim\mathrm{Sym}^{2j-1}(V)=4\sum_{i\le j}i^2$.
- Paper XI's gated count is $M(n)=n(n^2+5)/3$ for $n\ge4$.
- Under $SO(4)$ the Christoffel sector $V\otimes\mathrm{Sym}^2V$ (40) contains the Coulomb $n=4$ multiplet $(\tfrac32,\tfrac32)$ exactly once, and the torsion sector $V\otimes\Lambda^2V$ (24) does not contain it. Under the diagonal rotations that multiplet is $l=0,1,2,3$, the $1+3+5+7=16$ of the [face-pair study](../electron-configurations/resonant-face-pairs/).

These are standard counts. The tetrahedral reading of Janet's closures is known in the periodic-table literature. What is recorded here is that one four-dimensional space carries the nuclear ladder, the Coulomb ladder and the $n+l$ ladder.

### D. The four-point read is three textbook objects [T, script]

Proof 31's return is $R=2P-I$, with $-JRJ=H_4/2$.

- **Hybridisation.** The rows of $H_4/2$ are the four $sp^3$ hybrids, meeting at $\cos\theta=-1/3$.
- **Coulson's relation.** Orthogonal hybrids with $s$-characters $s_i,s_j$ meet at $\cos\theta_{ij}=-\sqrt{x_ix_j}$, where $x=s/(1-s)$. For equivalent hybrids the $s$-character is $\mu(x)$ at $x=-\cos\theta$: $sp^3$ gives $\tfrac14$, $sp^2$ gives $\tfrac13$, $sp$ gives $\tfrac12$. For $K=D+1$ equivalent hybrids the odds are $1/D$, the forced frame's angle. Water's measured angle of 104.5° gives bond $s$-character 0.200 and places the lone pairs near 115°.
- **Grover's diffusion.** $R$ is the diffusion operator of Grover's search. One oracle-and-diffusion step finds a marked corner with certainty only for four items. Proof 31's return is that step run backwards.
- **A physical clock.** A tetrahedron with equal links performs $R$ at one fixed time. An atom's one-electron Hamiltonian in the hybrid basis is exactly that tetrahedron, with links $(\varepsilon_s-\varepsilon_p)/4$, so the read occurs at $t=\pi\hbar/|\varepsilon_s-\varepsilon_p|$. With degenerate $s$ and $p$ levels, as in pure Coulomb, the hybrids are stationary and no read occurs.
- **A Hurwitz unit.** Of the 24 Hurwitz quaternion units, 8 act by left multiplication as signed permutations and 16 as half a Hadamard matrix. $H_4/2$ is left multiplication by $\omega=(1+i+j+k)/2$ followed by a signed relabelling of the ports. As a read $\omega$ has order 6, with $\omega^3=-1$. By conjugation it is the order-3 turn $i\to j\to k$, and that turn is a product of two commuting reads. Modulo sign the units form the rotation group $A_4$.
- **Hopf images.** The map $u\mapsto u\,i\,u^{-1}$ sends the 24 units onto the 6 octahedron vertices, four to each. With the body diagonal as axis they give the four corners of one tetrahedron.

*Reading [E].* Proof 31 notes that its link ratios and clock are designed. The hybrid-basis result offers an independent candidate for the clock: the $s$–$p$ splitting, which is the measure of how far screening breaks the Coulomb degeneracy.

### E. Screening by the depth tower [O, post hoc]

The harness of the two [pre-registered screening tests](../atomic-properties/) is used unchanged, with $\mu_d(r_i/r_j)$ as the screening share. Mean error of the outermost effective charge against Clementi and Raimondi's values:

| Rule, no fitted constant | $Z=1$–20 | $Z=21$–36 |
|---|---:|---:|
| Slater's rules | 7.1% | 27.0% |
| One-directional law, $d=\infty$ (pre-registration 1) | 10.5% | 9.4% |
| Bound law, $d=1$ (pre-registration 2) | 37.9% | 100.0% |
| Depth 5 | 6.3% | 7.7% |
| Depth 6 | 6.8% | 5.5% |
| Depth 7 | 7.4% | 4.9% |
| Hybrid: bound within a group, one-directional between groups | 6.4% | 13.1% |

- Depths 5 to 12 beat the one-directional rule on both sets. Depths 4 to 6 beat Slater's rules on both.
- The depth chosen on one set alone still beats the one-directional rule on the other (7.7% against 9.4%, and 7.4% against 10.5%).
- The hybrid rule has no integer to choose. It beats both pre-registered rules on the first set and loses to the one-directional rule on the second.
- **Negative results.** For two $1s$ electrons the tower gives a screening of at least $1/\varphi^2=0.382$ at every depth. The variational value is $5/16$, so no depth reaches it. Hardness does not follow the load $\kappa_2$. The bare odds do not track electronegativity, which is linear in the share difference $\sigma$ ($R^2>0.98$ in periods 2 and 3, two fitted constants).

**The depth is a chosen integer.** This scan was designed after the pre-registered results were known. It is a lead for a pre-registered test on new elements, not evidence for a depth.

### F. A completed block is spherical [T, script]

Unsöld's theorem: the squares of a complete set of $p$, $d$ or $f$ harmonics sum to a function of $r$ alone. The address analogue is Proof 26's Theorem 6: a completed block has contrasts only at its own level and above. In both cases a closed shell presents a count and no shape.

### G. In closure-cycle time the Coulomb problem is an oscillator on $V$ [T, script; E reading]

- With $r=\rho^2$ the Coulomb radial equation becomes the radial equation of a four-dimensional oscillator with $L=2l$, $\omega^2=-8E$ and energy $4Z$ (Kustaanheimo and Stiefel 1965). Levels $N=2(n-1)$ give $E_n=-Z^2/2n^2$.
- With $dt=r\,ds$ (Sundman's time) a Kepler orbit obeys $r''=2Er+Z$, harmonic in $s$.
- The Kustaanheimo–Stiefel matrix is quaternion multiplication. At the uniform point $u=(1,1,1,1)$ it is a Hadamard matrix.
- A quarter period of an oscillator is a Fourier transform. Coulomb shell $n$ returns with sign $(-1)^{n-1}$.

*Reading [E].* Paper VII, as restated in the Coles Notes, gives the closure rate at radius $r$ as $c/r$. Counting time in closure cycles is then $ds\propto dt/r$, the transformation above. Under that reading the regularised atom lives on the frame space, where reads are available. This is a correspondence, not a derivation of quantisation.

### H. The pointwise law inside an atom breaks the Rydberg scaling [T, script]

Applying the spherical field equation to the nucleus's own field, with the atomic transition acceleration of the [vortex-horizon synthesis](../atom-vortex-horizon/), and quantising $vr=n$ gives $v^4=Z(v^3/n+1)$. Orbital speed then has a floor at $Z^{1/4}$ and orbital frequency falls as $n^{-1}$. The Rydberg series requires $n^{-3}$. This is the atomic form of the per-mass tail that the [net-field proof](../../proofs/net-field-rule/) excludes for stars, and it is why the atom is treated as drainless here. The March 2026 synthesis predates the net-field rule. Reconciling it is the author's decision and no file there is changed.

---

## Premises

- **Drainless atom.** Coulomb's law is taken unmodified inside an atom (Rule 16). Its origin in the SST's fourth term is the subject of the [Maxwell note](../em/maxwell-from-the-sst-action/) and is not rederived.
- **Magnitude reading.** Sections C and G use the Euclidean frame space, premise (M), $|\eta|=I$. Fock's $SO(4)$ belongs to bound states. Scattering states carry $SO(3,1)$.
- **Fill as share.** Reading the fill fraction as $\mu$ and shell reflection as exchange is an analogy of form.
- **Standard quantum mechanics** supplies the hybrid-basis Hamiltonian in D and the radial equation in G. GFD has not derived either.
- **Proof 23's dictionary** from addresses to connection slots is $A_4$-equivariant only. The $SO(4)$ statement in C concerns the tensor spaces, not the Triforce addresses.

## What this does not establish

- No ionisation energy, bond energy or bond length is predicted.
- No depth is selected, and no reason is given why electrons should follow a finite depth.
- The read clock $t=\pi\hbar/|\varepsilon_s-\varepsilon_p|$ takes the splitting as an input.
- The identities in C, D, F and G are results of Fock, Coulson, Grover, Hurwitz, Unsöld, Sundman, and Kustaanheimo and Stiefel. No novelty is claimed for them. The new algebra is in A and B.
- Nothing here bears on $G$, $a_0$, or the galactic tests.
- The coincidence that the invariant grades 1, 4, 16 equal $n^2$ at $n=1,2,4$ is a count. No representation-theoretic match has been shown (see the task list).

## Reproduce

From this folder, with Python 3.10 or later, NumPy, SciPy and SymPy:

```sh
python3 -B explore_closure_chemistry.py     # 75 checks, sections A-D and F-H
python3 -B compare_with_data.py             # 12 checks, section E
```

The second script imports the harness and data of [`research/atomic-properties/`](../atomic-properties/). The two check counts are separate suites and are not to be added to the proof totals.

## Sources

Fock (1935) on the hydrogen atom's $SO(4)$; Madelung (1936) and Janet (1929) on $n+l$ filling; Unsöld (1927); Slater (1930); Coulson (*Valence*, 1952) on hybrid directions; Clementi and Raimondi (1963) for effective charges; Kustaanheimo and Stiefel (1965); Sundman (1912); Grover (1996); Hurwitz (1919) on integral quaternions; Bekenstein and Milgrom (1984) for AQUAL; Famaey and Binney (2005) for the simple function. Repository sources are linked in the text.
