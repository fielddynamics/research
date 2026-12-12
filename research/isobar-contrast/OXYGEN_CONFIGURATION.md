# Oxygen-16 as a present configuration

**Question.** Once four alpha clusters overlap, what can distinguish arrangements of the same eight protons and eight neutrons without assigning an arrival order to them?

**[T] Conditional shape theorem.** Take four distinct, centered, equidistant-from-origin Gaussian cluster centers, each occupied by all four nucleon spin and isospin states. Antisymmetrize the 16 nucleons. At every fixed nonzero center radius and fixed common Gaussian width, the **regular tetrahedron uniquely maximizes the squared intrinsic overlap with the same-width filled $0s^4 0p^{12}$ oscillator shell**, up to rotations and relabeling. This is a wavefunction statement. It does not determine the binding energy or equilibrium size.

![Equal-radius shape comparison and compact limit](oxygen-configuration.png)

[Python verifier](verify_oxygen_configuration.py) · [Numerical results](oxygen-configuration.json) · [Earlier chamber calculation](CHAMBER_REDUCTION.md) · [GFD nuclear context](../../GFD_COLES_NOTES.md) · [Nuclear lattice study](https://doi.org/10.1103/PhysRevLett.112.102501)

## 1. What survives formation?

The chamber's evolution $i\dot z=K(z)z$ already depends only on the current complex state. Two histories can reach equal counts with different phase relations and therefore different responses. The [earlier sequence score](CHAMBER_REDUCTION.md) sums intermediate responses to an external drive. It does not rank stationary oxygen states. The isolated conservative model has no general mechanism that forces different histories to relax into one minimum.

A nucleus in a specified nondegenerate ground state has no observable label for which alpha arrived first. Different formation processes can populate different excited states. The complete current quantum state includes spin, phases and correlations. A ground-state calculation needs an energy functional on normalized antisymmetric states at fixed $N=Z=8$, with the center of mass removed. In a model of formation, energy and angular momentum can also leave through radiation or other outgoing channels.

**[O] Mass check.** The [checked AME2020 entries](ALPHA_ISOBARS.md#reproduction-and-data) give the following decompositions into differences of total binding energy in MeV, in the neutral atomic-mass convention.

| Accounting path to oxygen-16 | First difference | Second difference | Sum |
|---|---:|---:|---:|
| Four alphas via carbon-12 plus one alpha | +7.274748 | +7.161918 | +14.436666 |
| Four alphas via two beryllium-8 resonances | −0.183681 | +14.620346 | +14.436666 |

The sums agree by telescoping. They make no claim that the two routes occur at the same rate. In stars, helium burning produces carbon through the triple-alpha process and oxygen through carbon capture of another alpha. Four helium-4 nuclei supply the required constituents. Ordinary gravity provides stellar confinement. Nuclear binding is governed predominantly by the strong interaction. A common gravitational field alone does not imply fusion.

## 2. From four localized orbitals to one occupied subspace

Use dimensionless centers $v_i=R_i/b$, where $b$ is the common oscillator width and $\sum_i v_i=0$. A normalized displaced orbital has spatial dependence $\exp[-|\mathbf r/b-v_i|^2/2]$. For each internal species form the Slater determinant of the four orbitals. Let

$$
S_{ij}=e^{-|v_i-v_j|^2/4},\qquad
M_{i,:}=e^{-|v_i|^2/4}\,[1,v_{ix}/\sqrt2,v_{iy}/\sqrt2,v_{iz}/\sqrt2].
$$

$S$ is the Gram matrix and $M$ contains overlaps with $0s,0p_x,0p_y,0p_z$. The normalized squared overlap of all four species with a closed shell is

$$
\mathcal F=\left(\frac{|\det M|^2}{\det S}\right)^4.
$$

Any invertible recombination of the four occupied orbitals takes $M\mapsto UM$ and $S\mapsto USU^\dagger$. The determinant factors cancel. Even the distinction between localized orbitals and their collective Walsh combinations is a choice of basis for the same occupied subspace. This does not remove physical correlations among the nucleons. The verifier checks all 24 permutations with and without a normalized $H_4$ transformation.

The numerator contains the squared volume of the simplex spanned by the four centers. A planar set has zero overlap with this particular reference shell, even if it contains exactly 16 nucleons. It can overlap other nuclear states.

## 3. Proof of the shape theorem

The four sign triples are $(+++),(+--),(-+-),(--+)$. Appending a leading 1 gives a Hadamard matrix $H$ with $H^\top H=4I$. Thus any centered four points can be written $v_i=\sigma_{i1}a+\sigma_{i2}b'+\sigma_{i3}c$ for three vectors $a,b',c$. Equality of the four squared lengths forces the three cross dot products to vanish by orthogonality of the sign columns. Up to orientation the coordinates are therefore

$$
v_i=(\sigma_{i1}\sqrt{x},\sigma_{i2}\sqrt{y},\sigma_{i3}\sqrt{z}),\qquad
x+y+z=t=(R/b)^2.
$$

Here $R$ is the center radius. Fixing it does not fix the final nuclear rms charge radius. Panel A uses barycentric coordinates $(x,y,z)/t$. Its center is regular, its open edges are planar and its vertices have coincident centers, excluded from the trial domain.

Write $p=e^{-x},q=e^{-y},r=e^{-z}$. The same $H$ diagonalizes $S$, and

$$
|\det M|^2=32xyz\,e^{-2t},\qquad
\det S=[(1+pq)^2-r^2(p+q)^2][(1-pq)^2-r^2(p-q)^2].
$$

**Step 1. Equalize the two smallest coordinates.** Relabel so $x\le y\le z$ and put $s=(x+y)/2$, $d=(y-x)/2$. For a nonplanar shape $0\le d<s\le z$. Compared with the equalized point $(s,s,z)$, the determinant ratio is

$$
\frac{\det S(x,y,z)}{\det S(s,s,z)}
=(1-A\sinh^2 d)(1-B\sinh^2 d),\quad
A=\frac1{e^{2z}\cosh^2s-1},\quad B=\frac{e^{-2z}}{\sinh^2s}.
$$

Since $z\ge s$,

$$
(A+B)\sinh^2s\le\frac{\sinh^2s}{e^{2s}-1}+e^{-2s}
=\frac{1-e^{-2s}}4+e^{-2s}<1.
$$

Convexity gives $\sinh d\le(d/s)\sinh s$. Hence for $d>0$ the determinant ratio exceeds $1-d^2/s^2$, the numerator ratio. Equalizing strictly increases $\mathcal F$.

**Step 2. Equalize the remaining coordinate.** At $(s,s,z)$ the inverse single-species squared overlap is

$$
J=\mathcal F^{-1/4}=
\left(\frac{\sinh s}{s}\right)^2\frac{e^{2z}\cosh^2s-1}{2z}.
$$

At fixed $2s+z=t$ the half-logarithmic derivative with respect to $s$ is

$$
L=\tfrac12(\partial_s-2\partial_z)\log J
=\coth s-\frac1s+\frac1z-\frac{2-\tanh s}{1-u},\qquad
u=e^{-2z}/\cosh^2s.
$$

We have $L(s,s)=0$. At fixed $s$,

$$
\partial_z L=-\frac1{z^2}+\frac{2(2-\tanh s)u}{(1-u)^2}
\le -\frac1{z^2}+\frac1{\sinh^2 z}<0.
$$

Thus $L<0$ for $z>s$. Increasing $s$ toward $t/3$ decreases $J$ and increases $\mathcal F$. Equality requires $x=y=z$. Planar shapes have zero numerator, completing the comparison for distinct centers.

## 4. The compact limit and a sharply flattened configuration

For any fixed noncoplanar shape contracting uniformly, the normalized determinant tends to the closed shell. The constant and three linear terms of the shifted Gaussians supply four independent orbitals. This is the shell–cluster correspondence of [Bayman and Bohr](https://doi.org/10.1016/0029-5582(58)90343-2). At coincident centers the raw determinant is zero, so this is a normalized limit.

There is also a crossover. In the two-equal family let $s\to0$ and $z=\lambda s^2$ for fixed $\lambda>0$. The exact formula for $J$ yields

$$
\lim\mathcal F=\left(\frac{2\lambda}{1+2\lambda}\right)^4.
$$

The current shape relative to the width matters even at very small sizes. A thin configuration can approach a different state if its third extent shrinks sufficiently fast. This is a distinction between families of states, with no arrival labels.

## 5. Numerical check after projecting onto $0^+$

**[E]** The theorem above concerns the intrinsic Slater determinant. For comparison, integrate the norm of its $J^\pi=0^+$ component over rotations and inversion. The reference filled shell already has those quantum numbers. Its normalized squared overlap after projection is the intrinsic overlap divided by the projected norm fraction. The code uses the determinant of the rotated single-species overlap to the fourth power and checks two quadrature grids.

| Shape at $R=b$ | $(x,y,z)$ | Intrinsic | After $0^+$ projection |
|---|---|---:|---:|
| Regular | $(1/3,1/3,1/3)$ | 0.090240 | 0.472114 |
| Stretched | $(0.2,0.2,0.6)$ | 0.054150 | 0.449793 |
| Unequal | $(0.15,0.30,0.55)$ | 0.046114 | 0.432881 |
| Flattened | $(0.45,0.45,0.10)$ | 0.021953 | 0.336673 |
| Square | $(0.5,0.5,0)$ | 0 | 0 |

These are model overlaps at an illustrative size. They are not measured probabilities that oxygen has a specific geometry. The projected comparison covers five shapes at three radii. The largest numerical change under grid refinement was below $1.2\times10^{-11}$. The intrinsic calculation additionally checks 25,000 randomized shapes against the two proof steps.

## 6. What an energy theory must add

The tetrahedron maximizes overlap in this family. It does not follow that the nuclear energy is lowest there. A realistic comparison must vary the width and separation, include forces and exchange, and allow superpositions of different geometries. A ground-state calculation must distinguish the bound $^{16}\mathrm O$ state from four separated alphas and from excited states with the same proton and neutron counts. The direct threshold test is 14.436666 MeV below the four-alpha limit. The first excited $0^+$ level is about 6.049 MeV above the ground state ([IAEA levels](https://nds.iaea.org/relnsd/v1/data?fields=levels&nuclides=16o)). Neither energy is derived by the overlap formula.

A chamber model could use the present occupied subspace or its correlations as an input. The signed post-alpha count alone vanishes for each separated alpha and for oxygen. The pulse order, by itself, cannot supply the missing stationary energy either.

## Reproduction

From the repository root, with NumPy, SciPy, SymPy and Matplotlib installed, run

~~~sh
cd research/isobar-contrast
OPENBLAS_NUM_THREADS=1 python verify_oxygen_configuration.py --json oxygen-configuration.json --figure oxygen-configuration.png
~~~
