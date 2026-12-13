# Closure chemistry: an algebraic exploration

*Research note · Gravity Field Dynamics (GFD) · Field Dynamics Research · December 2026*

`exploratory` `atomic-structure` `Hadamard` `AQUAL` `bound-law` `screening` `hybridisation` `shell-closure` `bond` `ring`

**Status: exploratory [E].** This folder asks what a chemistry model built from three existing pieces of GFD would have to contain, and tests the algebra of each candidate link. The pieces are the Hadamard read ([Proof 26](../../proofs/recursive-field-closure-response/), [Proof 31](../../proofs/hadamard-vortex-return/)), the shell reflection obstruction ([Proof 32](../../proofs/shell-reflection-obstruction/)) and the AQUAL energy with its bound branch ([AQUAL consolidation](../aqual/)). The identities below are exact and checked by script. The physical readings are the framework's and are labelled as readings. No energy in electronvolts is derived here, and no Lean formalisation is included.

[Brainstorm and task list](PLAN.md) · Algebra: [sections A–H](explore_closure_chemistry.py) ([75 checks](verify_output.txt)), [sections I–N](explore_race_bond_ring.py) ([51 checks](race_bond_ring_output.txt)), [sections O–R](explore_signed_read.py) ([36 checks](signed_read_output.txt)), [sections S–V](explore_flywheel_bridge.py) ([24 checks](flywheel_bridge_output.txt)) · Data: [depth scan](compare_with_data.py) ([12 checks](compare_output.txt)), [rules with no fitted number](compare_races.py) ([7 checks](compare_races_output.txt)), [resonance rule forward](forward_resonance_test.py) ([6 checks](forward_resonance_output.txt))

---

## The question

The nuclear lab predicts binding energies in MeV. A chemistry model needs more than an energy: it needs states, an occupation law, a clock or energy scale, and a rule for what a closed shell presents to its neighbours. The candidate studied here assigns one existing GFD structure to each.

| Layer | What chemistry needs | Candidate GFD structure | Tested in |
|---|---|---|---|
| READ | orbitals and their labels | the four-point Hadamard read; harmonic polynomials on the frame space $V=\mathbb R^4$; the eight Walsh rows as cubic hybrids; angular momentum about the trigonal axis; the flywheel's current read as $\langle\mathbf L\rangle$ of a $p$ shell | C, D, N, R, S, V |
| SETTLE | fill, screening, shell energy | the constitutive law as an occupation law; the two towers; the pair energy as a race of two clocks | A, B, E, I, J |
| CLOCK | level spacing and return time | closure-cycle time $dt = r\,ds$; the $s$–$p$ splitting, Harrison's metallic energy, as the read clock | D, G, L |
| REGISTER | what a closed shell shows | a completed block is a pointer: inventory kept, contrast gone; a filled ring pair carries no current | B, F, N |
| BOND | how two closures share | the two-level bond in share variables; the sp³ cell split by the read; each Walsh pair as a bond when the chambers differ | L, N, R |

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

- $\mu = x\,\frac{d}{dx}\ln(1+x)$: the share is the mean occupation of one two-state mode at fugacity $x$. (The [lattice study](../diamond-tetrad-lattice/self-consistent/RESULTS.md), S3, already reads $\ln(1+x)$ as that mode's log partition function.) Repeating $x\,d/dx$ gives the Bernoulli cumulants $\kappa_1=\mu$, $\kappa_2=\mu(1-\mu)$, $\kappa_3=\mu(1-\mu)(1-2\mu)$.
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

- **Hybridisation.** The rows of $H_4/2$ are the four $sp^3$ hybrids, meeting at $\cos\theta=-1/3$. This is result 8 of the [diamond-lattice study](../diamond-tetrad-lattice/), restated.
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

**Rules with no fitted number** ([`compare_races.py`](compare_races.py), post hoc). Section I gives screening rules that contain no integer to choose.

| Rule | $Z=1$–20 | $Z=21$–36 |
|---|---:|---:|
| One tick each, in exponents: $s=\nu$ | 16.9% | 44.9% |
| Nodeless race: $s=I_\nu(2n_j+1,2n_i)$ | 24.3% | 65.4% |
| Hydrogenic functional, direct terms only | 10.0% | 20.6% |
| Second tower (Section J), $m=3$ | 17.9% | 53.9% |

- Helium is exact under both race rules: $Z_{\rm eff}=27/16$ against the tabulated 1.688.
- Where the outer orbital has no node (He, and B to Ne) the hydrogenic functional is within 1.4% of the table, mean 0.66%, over seven elements.
- **Negative results.** The nodeless race over-screens every valence shell (lithium 1.015 against 1.279). The hydrogenic functional fails where nodes and exchange matter (Li, Na, Al, the $3d$ row). The second tower gets worse with every step away from the one-directional rule. The one-tick law does better in radii than in exponents, and no reason is given.
- The functional of the third row is the screened hydrogenic model (Layzer 1959). It is standard quantum mechanics written in share variables, not a GFD derivation.

Taken with Section I, this weakens the depth lead: the band of good depths is probably imitating penetration by orbitals with nodes, which the race describes directly.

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

### I. A pair's Coulomb energy is a race between two clocks [T, script]

Take two electrons in Slater shells of the same $n$ with exponents $a$ and $b$. Write $\mu=a/(a+b)$ for the share of the first and $\kappa=\mu(1-\mu)$ for the share variance of Section B. The direct Coulomb energy $J=\langle 1/r_>\rangle$ is

$$\frac{n\,J}{a+b}=\sum_{k=0}^{2n-1}C_k\,\kappa^{k+1},\qquad C_k=1,1,2,5,14,42,\dots\ \text{(Catalan numbers)}.$$

- **Two $1s$ electrons:** $J=(a+b)(\kappa+\kappa^2)$.
- **The race.** A Slater shell's radius is the waiting time for $2n+1$ ticks of a clock of rate $2\zeta$. Which electron is outside is decided by which clock finishes last, so $J$ is a sum of two binomial tail probabilities over $4n$ ticks. The identity holds for every number of ticks (checked to 24).
- **Limit.** The full series is the minority share, $\sum_k C_k\kappa^{k+1}=\min(\mu,1-\mu)$. For large $n$ the energy tends to $\min(a,b)/n$: the outer electron sees the inner one as a point.
- **Screening is a race probability.** The screening of electron $i$ by electron $j$ is $s_{ij}=n\,\partial J/\partial a=I_\nu(2n+1,2n)$, with $\nu=b/(a+b)$ the share of the screening electron. It is the probability that at least $2n+1$ of $4n$ ticks belong to $j$. For $n=1$, $s=\nu^3(4-3\nu)$.
- **Helium.** At $\nu=\tfrac12$ this is $5/16$: five of the sixteen outcomes of four fair ticks have a majority of at least three. This is the standard variational result, $Z_{\rm eff}=Z-5/16$, read as a count.
- **Mutual deficit.** $s_{ij}+s_{ji}=1-\binom{4n}{2n}\kappa^{2n}$. Two electrons of one shell screen each other by less than one unit in total, and the shortfall is the probability of a tied race. Same-shell values are $5/16$, $93/256$, $793/2048$ for $n=1,2,3$. Slater's empirical constants are 0.30 and 0.35 [O].
- **One tick each is the tug of war.** With one tick per clock the winner's probability is its own rate over the total, $\mu=x/(1+x)$. With $m$ ticks each the law is still exchange-symmetric, with deep-field odds $\propto x^m$. This is an explicit family for the [tug-of-war proof](../../proofs/constitutive-law-tug-of-war/)'s statement that exchange alone does not fix $\mu$.
- **Unlike shells** have the same race form with $2n_1+2n_2$ ticks, and carry a part odd under $\mu\leftrightarrow1-\mu$. Like shells do not. This is Section B's split into reflection-even and reflection-odd parts.
- **Orbitals with nodes** are signed mixtures of races. The textbook hydrogenic values $5/8$, $17/81$, $77/512$, $93/512$, $59/243$, $83/512$ are reproduced exactly.
- The exact same-shell law lies outside the depth tower of Section A: it gives $5/16$ where every depth gives at least $0.382$, and its deep field is cubic.

*Reading [E].* The constitutive law is the one-tick race, and the direct energy of two electrons is a race of $4n$ ticks. For the direct term the question "what sets the depth" (Section E) has a definite answer, the tick counts $2n$ and $2n+1$, supplied by standard quantum mechanics. The integrals are standard and the Catalan form is elementary; no novelty is claimed.

### J. The bound law is the continued fraction of the one-directional law [T, script]

Write $t=1-\mu$ for the TetB share. The bound law $x(1-\mu)^2=\mu$ is the fixed point of

$$t\ \mapsto\ \frac{1}{1+x\,t}.$$

- Starting from $t=1$, the first iterate is the one-directional law, $1-t_1=x/(1+x)$. The limit is the bound law.
- At $x=1$ the iterates are ratios of Fibonacci numbers, $\mu_m(1)=F_m/F_{m+2}\to1/\varphi^2$.
- $1-\mu_b(x)=\sum_k(-1)^kC_kx^k$: the Catalan generating function at $-x$. The same function at $+\kappa$ gives the minority share of Section I.
- The iterates alternate about the bound law and close on it. Odd iterates reach $\mu\to1$ in a strong field. The even iterate $2j$ saturates at $\mu\to j/(j+1)$.
- $t_{m-1}$ is the end-site resolvent of a chain of $m$ sites. The bound law is the half-infinite chain.
- This tower is dual to Section A's. There the bound law is depth 1 and the one-directional law the limit. Here the one-directional law is depth 1 and the bound law the limit.

*Reading [E].* The framework says that in the one-directional law the field does not source itself, and that in the bound law each partner is both source and response. The map above is that statement as an iteration: one step, or the regress closed. The continued fraction of the Catalan function is standard.

### K. Proof 26's invariant grades are $1$, $V$ and $V\otimes V$ [T, script]

This settles task N4 of the first plan.

- The mean-zero functions of the last digit carry the regular representation of the three-turn. By Frobenius reciprocity the invariant part of grade $j$ is in linear bijection with the functions of the first $j-1$ digits. The invariant ranks are therefore $1$, $K$, $K^2$, in radix 3 and 5 as well as 4.
- Under Proof 23's dictionary, grade 3 is $V\otimes V=(1,1)\oplus(1,0)\oplus(0,1)\oplus(0,0)$ with dimensions $9+3+3+1$. It contains no 16-dimensional irreducible part. The Coulomb shell $n=4$, $(\tfrac32,\tfrac32)$, first occurs in $V\otimes V\otimes V$. The match $16=4^2$ is a count and is dropped.

The bijection depends on the choice of turn and is not equivariant for the tetrahedral group. It gives the dimensions $1+K+K^2$ a reason. It does not identify the invariant contrasts with the coupling polynomial's three sectors.

### L. The bond in share variables [T, script]

This builds on result 9 and test T13 of the [diamond-lattice study](../diamond-tetrad-lattice/), which showed that Harrison's bond-orbital model has share $\mu$ on the TetA end.

- Polarity is $2\mu-1$ and covalency squared is $4\kappa_2$ (that study's result, rederived). The minority share is $\sum_kC_k(\text{covalency}^2/4)^{k+1}$, the series of Sections I and J.
- Two orthogonal hybrids on one atom with $s$-characters $s_i,s_j$ couple by $\sqrt{s_is_j}\,(\varepsilon_s-\varepsilon_p)$. For $sp^3$ this is $(\varepsilon_s-\varepsilon_p)/4$, Harrison's metallic energy $V_1$ up to sign. It is the link of Section D's clock, so the read time is $\pi\hbar/(4V_1)$.
- At the zone centre, applying $H_4/2$ on each of the two atoms splits the 64-entry $sp^3$ cell exactly into four two-level bonds with one common share.

*Reading [E].* The lattice study's test T09 found that coupling between bonds on one atom moves the share by order $(V_1/V_2)^2$. In present terms that ratio compares the read clock with the bond.

### M. Proof 32's direction test, applied to the third cumulant [T, script]

This settles task N5. Proof 32, Section 6, gives a test for any further term: take its three pair differences $v$ and form $w\cdot v$.

- The script reproduces Proof 32's direction $w$ and its floor of 0.558491 MeV.
- The term $\kappa_3(i)\kappa_2(j)+\kappa_2(i)\kappa_3(j)$ is odd under shell reflection and has $w\cdot v\neq0$. So does the signed load of Section B.
- With either term the six targets are fitted exactly, with coefficients $26.06$, $-36.52$ and $-357.24$ MeV. Six targets are then described by six free numbers.

As Proof 32 states, a nonzero result permits interpolation only. The size of the third coefficient is a further warning. No evidence for the term follows.

### N. Projected cube pairs and the signed read [T, script; E readings]

Source: the geometric study *Two sixfold patterns and a signed Hadamard read* (13 December 2026), supplied by the author and not yet in this repository. The script rebuilds its exact part from the definitions and agrees with it: 19 positions with multiplicities 10, 6, 2, 1; the tensor $T_{ijk}=\det(s_i,s_j,s_k)/8$ with 24 entries $\pm\tfrac12$; the cancellation by displacement; the alternating $\pm1$ on the six sites at radius $\sqrt3$; and $K=\tfrac18DXNX^TD$ with rank two and $K^3=-3K$.

What this note adds:

- **The pair map is a Patterson function.** Its transform is the squared structure factor of the cube, $64\prod_i\cos^2(k_i/2)$ (Patterson 1934). On the 64-address register the same statement is Section B's contrast power: $64\times$(self-pairs) minus (all ordered pairs).
- **Pair types.** A displacement with $k$ zero components occurs $2^k$ times. By corners moved the 64 pairs are 8, 24, 24, 8: on-site, cube edge, same chamber, antipodal. In the $sp^3$ cell of Section L these are the on-site energies, the non-bonded cross terms, the metallic couplings and the bonds.
- **$K$ as a ring operator.** On the six outer corners $K=\tfrac12[(C-C^{-1})-(C^2-C^{-2})]$, with $C$ the ring shift: first-neighbour circulation minus second-neighbour circulation. It is blind to the ring harmonics $m=0,\pm1,3$ and reads $m=\pm2$.
- **$K$ on the cube.** It commutes with the cube's nearest-neighbour coupling and acts only on the bivector Walsh triple $(yz,xz,xy)$, as the turn generator $(1,1,1)\times$. The vector triple carries ring harmonics $\pm1$ and 3; the bivector triple carries 0 and $\pm2$.
- **Cubic hybrids.** The eight Walsh rows, read as angular functions of $s$, $p$, $d$ $(yz,xz,xy)$ and $f$ $(xyz)$ type, are eight orthonormal hybrids, each pointing at its own cube corner. $H_8/\sqrt8$ is a hybrid matrix in the same sense as $H_4/2$. On one chamber the vector and bivector rows coincide, so $sp^3$ and $sd^3$ hybrids are the same four rows (Paper C's restricted kernel).
- **Rings close like shells.** On a ring a filled $\pm m$ pair has uniform density and no current, and a single state of a pair cannot have both. The closed counts are $4n+2$ (Hückel). This is the ring's form of Section F.

*Reading [E].* If the six-ring is read as a Hückel ring, $m=0,\pm1$ are the three filled orbitals of a six-electron ring and $m=\pm2$ the lowest empty pair, so $K$ reads only the empty pair. The study's own caution stands: these labels describe an operator on a ring and do not identify an atomic orbital.

**On the follow-on summary sheet of the same date.** Four of its statements were tested.
- *Confirmed:* the complex coordinate $z=d_x+d_y\omega+d_z\omega^2$ with $|z|^2=u^2-uv+v^2$; the $6\times6$ matrix for $K$ and its spectrum $\{0,0,0,0,\pm i\sqrt3\}$.
- *Not a grading:* "$64=10\oplus36\oplus12\oplus6$" lists multiplicities. Radius 0 mixes self-pairs with axial pairs, and radius 1 mixes cube edges with same-chamber pairs. The 64 pairs do carry a binomial grading $1,6,15,20,15,6,1$, but by height along the viewing axis, which the projection discards. The inner site drawn with multiplicity 8 should read 6.
- *Sign of the evolution:* on the 19-site disc (19 vertices, 42 edges, 24 triangles) $D=d+\delta$ is symmetric with one zero mode. $d\Psi/dt=D\Psi$ therefore grows without bound. A wave needs $i\,d\Psi/dt=D\Psi$. Nothing yet ties $K$, which lives on the cube's corners, to this complex.
- *Not supported:* that the two photographed arrangements are dual eigenmodes of one tensor. The lattice has no site at radius 2 between the six rays, so it gives arrangement B only. The study itself states that the photographs do not determine a source, a mechanism or a signed current.

### O. The follow-on note's operator claims, tested [T, script]

Source: a second note of 13 December 2026 on the operator $K_{ab}$ of Section N, supplied by the author and not in this repository. Its displayed equations did not survive transmission, so each claim was rebuilt from the definitions and tested.

Notation. $X$ holds the three vector Walsh columns $x,y,z$ on the eight corners. $D$ is chamber parity, multiplication by $xyz$. $Y=DX$ holds the bivector columns $yz,zx,xy$. $N v=(1,1,1)\times v$. $\tilde K=DKD$ is the note's Hodge dual, and $\mathcal I$ is the antipode.

**Confirmed.**
- $K=\tfrac18YNY^T$ acts on the bivector triple and $\tilde K=\tfrac18XNX^T$ on the vector triple. Multiplying by $D$ sends Walsh grade $k$ to grade $3-k$.
- $K$ is even and $\tilde K$ odd under the antipode, and $K\tilde K=0$. In chamber order $K=\Pi_+\otimes N$ and $\tilde K=\Pi_-\otimes N$.
- $K+\tilde K$ joins corners of one chamber, at projected radius $\sqrt3$ only. $K-\tilde K$ joins the two chambers, at radius 1 only. On the six-ring, $K-\tilde K=-(C-C^{-1})$ and $K+\tilde K=C^2-C^{-2}$.
- The four generators $Z,T_1,T_2,T_3$ close as $\mathfrak u(2)$, with $Z$ central.
- The linear and quadratic sums by displacement are as the note's table states.
- Both flows close in Rodrigues form and commute.

**Corrected.**
- *$T_3$ is not confined to radius 2.* One third of its squared weight lies on radius 1. The generators do not map one to one onto the three shells.
- *$\tfrac12(K^2+\tilde K^2)$ is not a radial Laplacian on the 19 sites.* $(K\pm\tilde K)^2=K^2+\tilde K^2$ is the six-ring's second difference at double step. The table is the displacement profile of an angular operator on six corners.
- *The flow of $K-\tilde K$ does not swap the chambers' corners.* At a quarter turn it fixes the four turn-invariant functions and acts as a swap times a quarter turn on the rest. It is never a permutation of corners.
- *The angle of the three-turn.* $\exp[\tfrac{2\pi}{3\sqrt3}(K+\tilde K)]$ is the three-turn of the cube, so $K+\tilde K=\tfrac{3\sqrt3}{2\pi}\log(\text{three-turn})$. The note's $2\pi/3$ is this angle in the $Z$ normalisation.

**Scope.** The $\mathfrak u(2)$ is the algebra that any pair of planes carries: the chamber pair times the transverse plane read as a complex line. It needs $D$ and $\mathcal I$ as well as $K$. Section Q shows that $K$ alone defines no complex structure.

### P. The note's invariants, and its question about the constitutive law [T, script]

**Confirmed, and standard.**
- The $L^p$ norm of the circulation $N\mathbf r$, pinned at 2 on the main rays, has $r_{\rm mid}(p)=2\sqrt3/(1+2^{p-1})^{1/p}$: a circle at $p=2$ and $p=4$, $1.934$ at $p=6$, and $\sqrt3$ as $p\to\infty$.
- On $x+y+z=0$: $\sum x^4=\tfrac12(\sum x^2)^2$, and $(x-y)^2(y-z)^2(z-x)^2+27(xyz)^2=\tfrac12r^6$.
- These are Newton's identities and the discriminant of the depressed cubic. The Molien series of the hexagon's symmetry group is $1/[(1-t^2)(1-t^6)]$, so no sixfold anisotropy exists below degree six.

**Added.** The family is not monotone. $p=1$ also gives the flat hexagon, and $p=3$ pushes the intermediate rays outward to $2.0258$.

**Corrected.** The curve $r^6+\tfrac{74}{27}\tilde I_3^{\,2}=64$ meets the hexagon at its twelve marked points and nowhere else. Between them it bulges outside the straight side by up to 3.48%, at 7.74° from a main ray. It is not the flat hexagon.

**The question asked: does the constitutive law give this deformation?** No.
- The SST's $F$ depends on $|\nabla\Phi|$ alone. The action is isotropic, and it has no term of any degree that could carry a lattice anisotropy. Calling the sextic a "GFD potential" has no support in the action.
- A further test, which the SST does not license: apply $F$ to each of the three circulation channels separately. The intermediate rays then move outward, by 1.29% in the deep field, by at most 1.70%, and by nothing in a strong field. They never move inward. The flat hexagon needs $-13.4\%$.

**What the selection rule is in chemistry [standard].** In crystal-field theory a sixfold in-plane term acts only on shells with $l\ge3$, and the cubic quartic term only on $l\ge2$. The cubic invariant $xyz$ joins $p$ to $d$ and has no matrix elements within $p$ or within $d$. [Proof 29](../../proofs/aqual-angular-geometry/) already identifies $xyz$ as the first invariant of one tetrahedron.

### Q. What the tensor is on the 64-address register [T, script]

- **A closed form.** $T_{ijk}=\tfrac12\sum_l\varepsilon_{ijkl}$. It is nonzero exactly on the 24 addresses whose three labels are distinct.
- **The sign vector.** Under $S_4$ acting on all three labels at once (Proof 23's action), the sign representation occurs exactly once on the 64 addresses. $T$ spans it. It is the one function on the register that changes sign under every transposition of labels.
- **A witness for Proof 23's obstruction.** $T$'s support has pointing parity $+1$, so the sign vector lies in Proof 23's pointing-positive 40. On the connection side the sign representation lies in the torsion 24 and not in the Christoffel 40. The multiplicities are $(1,0)$ against $(0,1)$. No $S_4$-equivariant graded map can exist, which is Proof 23's Theorem 5, here with an explicit vector.
- **As a connection slot.** Read directly as $(i;jk)$, $T$ is totally antisymmetric: the vector $\sum_d\varepsilon_{abcd}$ that spans the sign part of torsion in the [torsion proof](../../proofs/torsion-regular-representation/), Theorem 2. This direct labelling is not Proof 23's dictionary.
- **In Proof 26's read.** $T$ is invariant under Proof 26's label rotation and sums to zero over every digit. It therefore lies wholly in the top invariant grade, of dimension 16. Its three-sweep Walsh read is the Levi-Civita symbol on the three non-constant frequencies: six coefficients $\pm1$.
- **On corner pairs.** Proof 26's rotation acts on a pair of cube corners as $(a,b)\mapsto(a\oplus b,\,a)$, and $K_{ab}=K_{a\oplus b,\,a}$. So $K$ is a function on the 21 orbits, the points of $PG(2,4)$. It is nonzero on eight of them: the four lines of the Fano plane that miss the axis point $111$, each in both orientations.
- **Field arithmetic.** In a normal basis of $\mathbb F_8$ the cube's three-turn is the Frobenius map and chamber parity is the field trace. The two chamber triangles are the roots of $x^3+x^2+1$ and $x^3+x+1$. The pair register is $\mathbb F_8^{\,2}$ and the digit register $\mathbb F_4^{\,3}$: the same six bits read by rows or by columns.
- **Type.** As a 3-form on the six ring corners $K$ has positive Hitchin invariant. Its stabiliser is $SL(3,\mathbb R)\times SL(3,\mathbb R)$ and its product structure is the antipode. It is the split type, not the complex type.

*Cautions.* Three different sets of 24 appear: $T$'s 24 addresses with distinct labels, Proof 23's 24 pointing-negative addresses, and torsion's 24 slots. The third bullet is the statement that the sign vector lies in the first and the third and not in the second. The 21 here are orbit points; $T$ is one vector in the 21-dimensional space of invariant contrasts. The study's assignment of one digit to each Cartesian axis remains an added step.

### R. What the operators are in chemistry [T, script; E readings]

- **Angular momentum.** On functions of the cube's corners, orbital angular momentum about the body diagonal is $\mathbf L\cdot(1,1,1)=-i\,(K-\tilde K)$. The corners hold eight functions of $s$, $p$, $d\,(yz,zx,xy)$ and $f\,(xyz)$ type. The $e_g$ pair of $d$ functions vanishes on the corners identically.
- **The T–P equivalence.** Projected on the $d$ triple, $\mathbf L$ is minus its value on the $p$ triple under $x\leftrightarrow yz$. This is the standard equivalence of crystal-field theory (Griffith; Abragam and Bleaney). In the full $d$ shell the state that turns like $m=+1$ has $\langle L\rangle=-1$ and $\langle L^2\rangle=3$: two thirds $m=-2$ and one third $m=+1$. The sign is the conjugation by $D$ that takes $K$ to $\tilde K$.
- **Two generators.** $K-\tilde K=iL$ is the nearest-neighbour circulation of the six-ring, the ring-current operator of Hückel theory. $K+\tilde K$ is proportional to the logarithm of the three-turn, a second-neighbour circulation. Ring harmonics $m=1$ and $m=2$ carry the same current: $m=2$ turns like $m=-1$ and circulates like $m=+1$. This answers task R4: the study's $K$ is half the sum of the two generators, and its dual half their difference.
- **The pairing theorem.** For the cube's nearest-neighbour coupling $A$, $DAD=-A$. Walsh grade $k$ has energy $3-2k$, and $D$ pairs grade $k$ with $3-k$. This is the pairing theorem for alternant systems (Coulson and Rushbrooke 1940), with the two chambers as the starred and unstarred atoms. $D$ anticommutes with $K-\tilde K$ and commutes with $K+\tilde K$.
- **Hopping squared is the Gram matrix.** Writing $A$ in chamber blocks with off-diagonal block $B$: $BB^T=9I-2G$, with $G=4I-J$ the common Gram matrix of Proofs 24 and 25.
- **$p$–$d$ mixing is a chamber share.** The state $\cos t\,|x\rangle+\sin t\,|yz\rangle$ has share $(1+\sin2t)/2$ on one chamber. $D\mathcal I$ generates the mixing, and at a quarter turn the state lives on one chamber. This is the $sp^3=sd^3$ coincidence of Section N.
- **Each Walsh pair is a bond.** Split the chambers by $\pm\epsilon$. The pair $(k,3-k)$ becomes a two-level bond with levels $\pm\sqrt{\lambda^2+\epsilon^2}$, $\lambda=3-2k$, and share $\tfrac12(1+\epsilon/\sqrt{\lambda^2+\epsilon^2})$. This is Section L's bond with $V_2=\lambda$ and $V_3=\epsilon$, and it is the mixing of $1\leftrightarrow xyz$ and $x\leftrightarrow yz$ in the [Walsh proof](../../proofs/walsh-eigenmodes-of-the-cube/) when the chambers differ.
- **A third closure without contrast.** At $\epsilon=0$ and half filling every corner holds exactly $\tfrac12$. With the filled shell (Section F) and the filled ring pair (Section N) this is a third case of a closed system that shows a count and no contrast.

*Reading [E].* The READ layer gains an angular-momentum operator, and it is a current between the two chambers along cube edges. A site without inversion symmetry is one whose chambers differ, and its $p$–$d$ mixing is a share of the same form as the bond's. The identification of TetA and TetB with the two sublattices of a bipartite graph is formal: the cube's corners are the frame's legs and their parity images. It does not make an alternant molecule a dual tetrad.

*On the note's closing question.* A graded first-order structure of the kind sought on the 19-site complex is already present on the cube: $A$ is odd under $D$, and $A^2$ within a chamber is $9I-2G$. No map from $K$ to the 19-site complex was found, and none is needed for these results.

### S. The flywheel's reads are a $p$ shell's angular momentum [T, script; E readings]

The [Hadamard flywheel](../hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md) (Stage VII), [Proof 24](../../proofs/flywheel-tetrad-geometry/), [Proof 25](../../proofs/tetrad-flywheel-convergence/), the [collective engine](../vortex-induced-triforce-refinement/collective-engine/) and the [mobile-shell study](../hadamard-null-cone-vortex-flywheel/closure-audit/mobile-shells/) were read for this round. Their objects are rebuilt here from the published definitions; none of those files is changed.

- **The signed read is the flywheel's cycle frame.** On the six unordered label pairs, $2T_{ijm}=\varepsilon_{ijml}$. This matrix has $(2T)^{\mathsf T}(2T)=G=4I-J$ and $B(2T)=0$, and it equals, entry for entry, the oriented triangle boundaries $d_m$ of the [geometry bridge](../vortex-induced-triforce-refinement/collective-engine/geometry-bridge/). On the twelve ordered core bonds it is the collective engine's edge matrix, $(Dj)_{ij}=\varepsilon_{ij}(j_k-j_l)=2\sum_m T_{ijm}\,j_m$. The tensor of the 13 December sixfold study and the boundary frame of Proofs 24 and 25 are the same object.
- **The core current law is a contraction with $T$.** $(s_i\times s_j)\cdot C=2\sum_m T_{ijm}\,(s_m\cdot C)$. The twelve core currents are $T$ applied to the four leg reads, which is the collective engine's $A_0I=B_0Dj$.
- **The chirality is $\langle\mathbf L\rangle$.** Stage VII's chirality vector $C=-i\,\bar z\times z$ is the orbital angular momentum of the $p$ state $\sum_a z_a\,p_a$, since $(L_k)_{ab}=-i\varepsilon_{kab}$ on real $p$ orbitals. A real $z$ is a real $p$ orbital and carries no current, the vortex proof's standing wave. The mobile-shell phasor $(0,1,\omega,\bar\omega)$ gives $\langle\mathbf L\cdot\hat s_0\rangle=+1$ and its conjugate $-1$: the silent leg is the axis of an $m=\pm1$ state.
- **Ring currents are a $p$ pattern on the corners.** The eight mean ring currents $j_s\propto s\cdot C$ form a pure grade-1 Walsh function, and TetB's rings carry the opposite current. With $C$ along $(1,1,1)$ the values $s\cdot(1,1,1)=3-2k$ are the cube's Hückel spectrum (Section R), indexed by the dual corner.
- **What the reads see.** Take a $p$ shell's density matrix $\rho$, nine real parameters. The four leg intensities $|s_i\cdot z|^2$ and the current vector $C$ fix seven of them: the trace, the $t_2$-type quadrupole and $\langle\mathbf L\rangle$. The kernel is the traceless diagonal quadrupole, of $E$ ($e_g$) type. Real $p_x$, $p_y$ and $p_z$ give unit intensity on every leg and no current, so these reads cannot tell them apart. This is the same blind spot as Section R's: $e_g$ functions vanish on the corners. Adding the intensities along the six vertex directions $\pm e_a$ of the Field Origin's octahedron, the six $F$ sites of Proof 31's graph, supplies exactly the missing part: the three reads together fix all nine parameters.

*Reading [E].* In its collective sector the flywheel is a read of one $p$ shell: the outer rings report $\langle\mathbf L\rangle$ along the eight stellation axes, the core bonds report it through $T$, and the leg intensities report the shell's alignment except its $e_g$ part, which the octahedral directions supply. Stage VII's chirality is an input; in this reading it is the choice of $m_l$, which time reversal leaves open, as the [vortex proof](../../proofs/vortices-of-the-stellated-octahedron/) states.

### T. Polar and axial frames [T, script; E reading]

- **Signs.** Label permutations act on the legs as $T_d$, with $\det O=\operatorname{sgn}p$: the odd permutations are the improper elements. $T$ is a pseudo-tensor, $T_{p(i)p(j)p(k)}=\operatorname{sgn}(p)\,T_{ijk}$. So the cut frame $M$ transforms as $T_2$ (polar, like $x,y,z$ or a dipole) and the cycle frame $2T$ as $T_1$ (axial, like a rotation or $\mathbf L$).
- **Equivariance.** There is no nonzero $T_d$-equivariant map from the polar to the axial triple, and a one-dimensional family of maps equivariant under the rotation group $T\cong A_4$. Proof 24's $L=DM^{\mathsf T}/4$ is that map carried to the edge space: $LM=D$, $L^{\mathsf T}L=I_3$. This restates Proof 24's sign twist under odd permutations.

*Reading [E].* In molecular optics, an electric dipole (polar) and a magnetic dipole (axial) can share a transition only when the point group has no improper element. That is the group condition for optical rotation (Rosenfeld; Condon). The flywheel's map from geometry to current exists equivariantly under exactly that condition. The flywheel is chiral in this precise sense, and its chirality is still an input.

### U. Transfer to the antipode, and what a chamber split does [T, script; E reading]

- **Perfect transfer.** On the cube's edges $e^{-i\pi A/2}=i\,\mathcal I$: every corner goes to its antipode, so every TetA corner goes to the opposite TetB corner. This is the hypercube's perfect state transfer (Christandl, Datta, Ekert and Landahl 2004).
- **A chamber split blocks it.** With on-site energies $\pm\epsilon$ on the two chambers, $H^2=A^2+\epsilon^2$, and the antipode amplitude is exactly $-\tfrac{3i}{4}\left[\sin(\Omega_3t)/\Omega_3-\sin(\Omega_1t)/\Omega_1\right]$ with $\Omega_3=\sqrt{9+\epsilon^2}$, $\Omega_1=\sqrt{1+\epsilon^2}$. At $\epsilon=0$ it is $i\sin^3t$. The transfer probability never exceeds $\left[\tfrac34(1/\Omega_3+1/\Omega_1)\right]^2$, which is 1 only at $\epsilon=0$ (0.589 at $\epsilon=1$).

*Reading [E].* This sits beside [Proof 31](../../proofs/hadamard-vortex-return/) and the [core-exchange study](../hadamard-null-cone-vortex-flywheel/closure-audit/core-exchange/), with the opposite sign of result. On cube edges, identical chambers transfer completely and a split forbids it. In Proof 31's graph, where TetB is reached only through the Field Origin, identical chambers cannot give the exact return. The cube's edges are not part of GFD's chamber graphs, so U is a control, not a GFD mechanism. In chemistry it is the difference between an alternant cage and one with two kinds of atom.

### V. Spin–orbit coupling on the corner register (task S1) [T, script; E reading]

- **The restricted $\mathbf L$.** Restricting functions to the corners ($x^2=y^2=z^2=1$) gives an $\mathbf L$ that keeps each Walsh grade. It is zero on the $s$ and $f\,(xyz)$ functions, the true $l=1$ on $p$, and minus that on $t_2\,(yz,zx,xy)$. On $t_2$ it obeys $[L_x,L_y]=-iL_z$, so it is not an angular momentum on the whole register. Its component along $(1,1,1)$ is $-i(K-\tilde K)$, as in Section R.
- **The splitting.** With spin added, $\xi\,\mathbf L\cdot\mathbf S$ splits $p$ into $+\tfrac12$ (four states) and $-1$ (two), and $t_2$ into $-\tfrac12$ (four) and $+1$ (two). The $s$ and $f$ states stay at zero. The $t_2$ order is inverted, as for an effective $l=1$ with orbital reduction $k=-1$ (Abragam and Bleaney 1970).

*Reading [E].* The register carries the standard spin–orbit pattern and supplies the model's first operator involving spin. It gives no value of $\xi$: that needs the radial average of $(1/r)\,dV/dr$, and the register has no radial coordinate. The radius belongs to the race and clock layers (Sections G and I).

### W. The electron-configuration resonance rule, tested forward [O, post hoc]

The repository's [electron-configuration script](../matter/research/gfd_electron_config.py) fills shells in Madelung order, which matches 70 of 83 elements. It then applies a three-tier resonance rule to the 13 known exceptions, with each observed configuration supplied, and reaches 80 of 83. [`forward_resonance_test.py`](forward_resonance_test.py) applies the same rule, imported unchanged, to every transition metal of the 3d, 4d and 5d rows, so that it can also be wrong where Madelung is right. On a tie of tiers the Madelung filling is kept, as the script does for ruthenium. Observed configurations are NIST's.

| Rule | Correct of 29 | Errors |
|---|---|---|
| Madelung alone | 19 | the ten exceptions |
| Resonance rule, one electron promoted | 21 | moves V, Co, Ta, W and Ir, which follow Madelung; misses Ru, Pd and Pt |
| Resonance rule, one or two electrons promoted | 15 | fixes Pd, but moves Ti, Fe, Ni, Zr, Hf, Os and others |

The rule fixes Cr, Cu, Nb, Mo, Rh, Ag and Au. Applied forward it also moves five elements that need no correction. The script's 80 of 83 counts only the exceptions. Its companion note's "100% accuracy" refers to period and block, which the Madelung order already gives. This is a check of one rule, not of the walk or of the nuclear programme (Papers XI and XIII, Proofs 28 and 32, Test 86).

---

## Premises

- **Drainless atom.** Coulomb's law is taken unmodified inside an atom (Rule 16). Its origin in the SST's fourth term is the subject of the [Maxwell note](../em/maxwell-from-the-sst-action/) and is not rederived.
- **Magnitude reading.** Sections C and G use the Euclidean frame space, premise (M), $|\eta|=I$. Fock's $SO(4)$ belongs to bound states. Scattering states carry $SO(3,1)$.
- **Fill as share.** Reading the fill fraction as $\mu$ and shell reflection as exchange is an analogy of form.
- **Standard quantum mechanics** supplies the hybrid-basis Hamiltonian in D and the radial equation in G. GFD has not derived either.
- **Proof 23's dictionary** from addresses to connection slots is $A_4$-equivariant only. The $SO(4)$ statements in C and K concern the tensor spaces, not the Triforce addresses.
- **Slater orbitals and direct terms.** Section I uses Slater and hydrogenic orbitals and the direct Coulomb term only. Exchange and orthogonality between shells are left out.
- **The flywheel's collective sector.** Section S uses Stage VII's inversion-even ansatz and its bond-current laws as published. It says nothing about states outside that sector.
- **The added assignment.** Sections N to R use the study's assignment of one ordered bit pair per Cartesian axis. As the study says, this is added: the repository's face, child and grandchild labels have a different geometric meaning.

## What this does not establish

- No ionisation energy, bond energy or bond length is predicted.
- No depth is selected. Section I suggests that no depth should be: the exact direct term is a race, not a member of either tower.
- The race form is standard quantum mechanics rewritten. That the one-tick race is the constitutive law is an identity of form; it does not derive Coulomb screening from GFD.
- No bond energy, bond length or bond angle is computed. Section L restates a model whose energies are inputs.
- Nothing about photographs. Sections N to Q concern the exact construction only. The two outer shapes are the $L^2$ and $L^\infty$ balls of one vector; that describes a circle and a hexagon and explains neither.
- No anisotropic term in the action. The SST is isotropic (P6), so the sextic invariant of Section P is not a GFD potential.
- No new chemical prediction from Sections O to R. The T–P equivalence, the ring current, the pairing theorem and the crystal-field selection rules are standard. What is recorded is that one operator of the study, with its dual, expresses them on the cube's corners.
- No physical torsion. Section Q's identification of $T$ with a torsion component is an identity of index patterns under a direct labelling.
- The read clock $t=\pi\hbar/|\varepsilon_s-\varepsilon_p|$ takes the splitting as an input.
- The identities in C, D, F and G are results of Fock, Coulson, Grover, Hurwitz, Unsöld, Sundman, and Kustaanheimo and Stiefel. Those in I, L and N rest on Slater, Layzer, Harrison, Patterson, Hückel and Kimball, those in P and R on Molien, Hitchin, Griffith, Abragam and Bleaney, and Coulson and Rushbrooke, and those in S to V on Rosenfeld, Condon and Christandl and co-workers. No novelty is claimed for them. The algebra particular to this note is in A, B, J, K, Q and S, and in the Catalan and race forms of I.
- No new chemical prediction from Sections S to V. That $-i\bar z\times z$ is $\langle\mathbf L\rangle$, the optical-rotation condition, hypercube transfer and the $t_2$ spin–orbit order are standard. What is recorded is that the flywheel's objects are these, and that the sixfold study's tensor is the flywheel's cycle frame.
- No dynamics. Section S identifies what the flywheel's reads measure; it does not show that a field prepares a $p$ shell or chooses its $m_l$.
- Nothing here bears on $G$, $a_0$, or the galactic tests.
- The coincidence that the invariant grades 1, 4, 16 equal $n^2$ at $n=1,2,4$ is a count. Section K shows the grades are $1$, $V$, $V\otimes V$, which is not the Coulomb shell.

## Reproduce

From this folder, with Python 3.10 or later, NumPy, SciPy and SymPy:

```sh
python3 -B explore_closure_chemistry.py     # 75 checks, sections A-D and F-H
python3 -B explore_race_bond_ring.py        # 51 checks, sections I-N
python3 -B explore_signed_read.py           # 36 checks, sections O-R
python3 -B explore_flywheel_bridge.py       # 24 checks, sections S-V
python3 -B compare_with_data.py             # 12 checks, section E (depth scan)
python3 -B compare_races.py                 #  7 checks, section E (rules with no fitted number; about 40 s)
python3 -B forward_resonance_test.py        #  6 checks, section W
```

The two comparison scripts import the harness and data of [`research/atomic-properties/`](../atomic-properties/); the forward test imports [`research/matter/research/gfd_electron_config.py`](../matter/research/gfd_electron_config.py). The seven check counts are separate suites and are not to be added to the proof totals.

## Sources

Fock (1935) on the hydrogen atom's $SO(4)$; Madelung (1936) and Janet (1929) on $n+l$ filling; Unsöld (1927); Slater (1930); Coulson (*Valence*, 1952) on hybrid directions; Clementi and Raimondi (1963) for effective charges; Kustaanheimo and Stiefel (1965); Sundman (1912); Grover (1996); Hurwitz (1919) on integral quaternions; Bekenstein and Milgrom (1984) for AQUAL; Famaey and Binney (2005) for the simple function; Clementi, Raimondi and Reinhardt (1967); Layzer (1959) for the screened hydrogenic model; Harrison (1980) for the bond-orbital model; Patterson (1934); Hückel (1931); Kimball (1940) on directed valence; Coulson and Rushbrooke (1940) for the pairing theorem; Griffith (1961) and Abragam and Bleaney (1970) for the T–P equivalence; Hitchin (2000) for 3-forms in six dimensions; Rosenfeld (1928) and Condon (1937) on optical rotation; Christandl, Datta, Ekert and Landahl (2004) on perfect state transfer. Repository sources are linked in the text.
