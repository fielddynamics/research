# Test 33 · The 1, 3, 3, 1 body diagonal

[Task](TASK.md) · [Diagram](diagonal.pdf) · [Verifier](verify_axis.py) · [All orientations](axis.json)

## The geometric question

Yes. The eight outer tips of the stellated octahedron in the [Hadamard construction](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/HADAMARD_FLOWER_LATTICE.md) are $s=(x,y,z)\in\{-1,+1\}^3$. The six vertices of the central octahedron and the origin are separate. Use the [chamber convention](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/MATTER_VORTEX_CHARGE.md) with $p=xyz=+1$ on TetA and $-1$ on TetB.

| Height $x+y+z$ | Positive coordinates | Tips | Chamber | Signed count |
|---:|---:|---:|---|---:|
| −3 | 0 | 1 | TetB | −1 |
| −1 | 1 | 3 | TetA | +3 |
| +1 | 2 | 3 | TetB | −3 |
| +3 | 3 | 1 | TetA | +1 |

For unit height along [111] divide by $\sqrt3$. The threefold rotation cyclically permutes coordinates. Each middle triple forms a single orbit, while both poles stay fixed.

**Uniqueness.** For any linear height $a x+b y+c z$, a unique lowest tip requires all coefficients nonzero. Moving up from that tip flips one or more signs at costs $2|a|,2|b|,2|c|$. The first distinct layer above it has three tips exactly when the three costs tie. This selects precisely the four unoriented body diagonals. A cube axis gives 4, 4 and a face diagonal gives 2, 4, 2.

## The signed sum and the cubic response

Take the mean $F_j$ on layer $j$ from the bottom. Regardless of variation within each layer,

$$\sum_s p_s F(s)=-F_0+3F_1-3F_2+F_3=\Delta^3F_0.$$

This orientation points toward TetA. An axis with its positive tip in TetB reverses the sign relative to its ordered means. The actual chamber sum of a fixed field is invariant under relabeling. For complex records $r_s$ the Walsh parity amplitude is $\sum_s p_s r_s/8$. For **intensities** $F(s)=|r_s|^2$, the repository's $q=n_B-n_A$ is $-\Delta^3F_0/4$. An energy contrast in MeV cannot simply be substituted for a dimensionless occupation.

A directional input gives a stronger test. Let $F(s)=f(u\cdot s)$. Summing with parity applies the product of the three centered differences with shifts $u_x,u_y,u_z$ to $f$ at zero. A missing component cancels the sum for any function. For powers through three, summing over signs kills every monomial except those with all three exponents odd. Thus

$$\sum_s p_s (u\cdot s)^j=0\quad(j=0,1,2),\qquad \sum_s p_s (u\cdot s)^3=48u_xu_yu_z.$$

For a unit vector the maximum magnitude is $16/\sqrt3$, by the arithmetic-geometric mean inequality on the squared components. Equality occurs exactly on body diagonals. This is a prediction for the specified input. Equal averaging over opposite directions cancels the signed cubic signal. A persistent signed read would require an orientation or a chamber bias.

## Why oxygen and zinc have different evidential weight

In [Test 27](../test-27-quartet-curvature/) one quartet stays present and each of three others is absent or present. These eight subsets already form a Boolean cube. Set $s_i=+1$ for presence. Grouping by the number added gives He-4, Be-8, C-12 and O-16. Under the subset-mean interpretation, the measured combination

$$B({}^{16}\mathrm O)-3B({}^{12}\mathrm C)+3B({}^{8}\mathrm{Be})-B({}^{4}\mathrm{He})=-7.66309796\ {\rm MeV}$$

is exactly the raw parity sum on that **configuration** cube. It measures the part that fixed single and pair terms cannot supply. The eight subsets are hypothetical configurations. They are not eight independent nuclear measurements.

In [Test 32](../test-32-alpha-steps/) the four entries are already combinations of neighboring masses. The same weights occur because they remove any quadratic trend across equal steps. A physical assignment of these four entries to chamber layers still needs an independent argument. Any four numbers can be read as layer means. The weights alone cannot identify a spatial direction, a resonance or a capture process.

A discriminating next calculation would assign a microscopic response to the eight configurations **before** using the mass data, then compare diagonal, face and axial drives at equal norm. Check whether the sign survives the physically appropriate orientation average and whether oxygen and zinc follow from one energy scale.

Run **python verify_axis.py --plot**. The verifier enumerates all eight oriented diagonals and 728 nonzero integer directions in a finite box and expands the four angular moments symbolically. The cost argument above establishes uniqueness for real directions.
