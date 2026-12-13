# Test 83 · One depth operator for field response and vortex phase

**Conditional theorem and numerical tests.** [PDF](unified-response.pdf) · [Field model](response.py) · [Mass contrasts](balance.py) · [31 tests](test_unity.py) · [Experiment](verify.py) · [Results](results.json) · [516 comparisons](windows.csv)

## Result in brief

The four sign-changing channels of [Test 81](../test-81-graded-pair-response/) can be found without their Walsh indices. In a nested radial model, they form the middle spectral band of the static field response. A weighted tree of [Test 82](../test-82-native-grade-echo/) vortex modes returns exactly the corresponding reflection if one extra echo elapses per level. We derive both operators and compare them on the same 64 physical triangle addresses.

The sign survives this change of implementation. The proposed energy splitting does **not** follow from the sign. The geometric timing rule also needs an additional read to obtain the origin trace. A separate four-slot determinant theorem gives a quantitative nuclear test.

**Scope.** We adopt the repository's constitutive laws and actual solid angles. The nested radial links, reflection-free transfer of child means, one clock interval per level, initial preparations and detector are modeling assumptions. An angular continuum field can redistribute flux laterally. The radial network below suppresses that effect. No nuclear mass, value of Newton's constant or universal time scale is derived.

## 1 · A radial action with measured response

Use the [unified action](../../unified-closure-action/unification/UNIFIED_CLOSURE_ACTION.md) and [dual laws](../../unified-closure-action/algebraic-bridges/). In the normalization $L=F(x^2)/2$, induction is $z=x\mu(x)$. The inverse field strengths on the two branches are

$$x_0(z)=(z+\sqrt{z^2+4z})/2,\qquad x_1(z)=z+\sqrt z.$$

For a radial link with flux density $q$ per unit angular measure the induction is $z=q/r^2$. Work per unit angular measure is

$$E_b(q;a,c)=\int_a^c r^2 L_b^*(q/r^2)\,dr,\qquad E'_b(q)=\int_a^c x_b(q/r^2)\,dr.$$

With $L_1^*(z)=z^2/2+2z^{3/2}/3$, the bound branch gives exactly

$$E_1(q;a,c)=\frac12(1/a-1/c)q^2+\frac23\log(c/a)q^{3/2}.$$

The logarithmic term counts equal **ratios** of radii. The quadratic term counts differences in inverse radius. This distinction will make two independent channel measurements possible.

Use the solid angle of each [recursive Triforce triangle](../../recursive-triforce-geometry/) divided by $4\pi$ as $w_i$. Each face has weight $1/4$. Its central primary triangle weighs $1/8$ and each lateral triangle $1/24$. The final children have unequal weights. We label a face by the missing tetrahedral vertex. On that face the same label always means the central child, and the remaining three labels track the vertices under the child map. Thus any simultaneous permutation of the four labels is a geometry symmetry.

Write $P_j$ for conditional means over leaves sharing their first $j$ labels, $P_0$ for the overall mean, and $P_3=I$. The metric is $W=\mathrm{diag}(w)$. The full input is a nonnegative density $x$ on the 64 leaves. At level $j$, the flux density is $P_jx$. For radii $r_0<r_1<r_2<r_3$ the total work is

$$
\mathcal E_b(x)=\sum_{j=1}^3\sum_i w_i E_b((P_jx)_i;r_{j-1},r_j).
$$

Weighted differentiation gives the potential $v$ and its derivative $K$.

$$
v(x)=\sum_j E'_{b,j}(P_jx),\qquad K(x)=\sum_j\mathrm{diag}(E''_{b,j}(P_jx))P_j .
$$

The diagonal coefficients are constant inside their own prefix groups. This is why each term is self-adjoint in the weighted metric. The differential formula assumes positive densities wherever the curvature is used.

## 2 · Recover the four channels from the field

**Uniform background, both regimes.** For $x=q\mathbf1$ with $q>0$, write $a_j=E''_{b,j}(q)>0$. Let $D_j=P_j-P_{j-1}$. Since $P_iP_j=P_{\min(i,j)}$, the eigenvalues on $D_1,D_2,D_3$ are $h=a_1+a_2+a_3$, $m=a_2+a_3$, $l=a_3$. The common mode also has eigenvalue $h$. Consequently

$$\boxed{D_2=\frac{(hI-K)(K-lI)}{(h-m)(m-l)}.}$$

This follows from the spectrum for any positive link curvatures. The formula holds on both branches and for unequal shell widths. The selector kills the two extreme bands. A first-degree polynomial cannot vanish at both extremes and keep the middle. Let $Q=(I+R+R^2)/3$ for a physical 120-degree leg turn. The prefix ranks before averaging are $3,12,48$. Their invariant ranks are $1,4,16$ since the number of orbits of length-$j$ words is $(4^j+2)/3$. In particular $QD_2$ has rank four. The rotation or equivalent symmetry information is needed to go from twelve to four.

**Irregular background.** A single nonuniform field usually destroys this three-band spectrum. Even then, for distinct addresses $i,k$, $K_{ik}/w_k$ is the sum of positive link stiffnesses divided by group weights on their common path. Off-diagonal zeros identify distinct faces. On a face, $K_{ik}/K_{ki}=w_k/w_i$ fixes the weights up to the known face total. Within the face the smallest normalized overlap joins different primary triangles. Larger values join siblings. This recovers the nested partitions from a full, noiseless response matrix, up to relabeling. Random permutations and unequal loads are tested on both branches. It needs more observations than a scalar gravity measurement supplies.

**Arbitrary load, bound regime.** The two powers of $q$ yield an exact finite difference. With $B=\sum_j(1/r_{j-1}-1/r_j)P_j$,

$$
v(4x)/2-v(x)=Bx,\qquad 2K(4x)-K(x)=B.
$$

The first identity also works with empty cells. It gives a matrix action on one input. Recovering an unknown matrix needs spanning probes or the differential response. For radii $1,2,4,8$, set $T=8B$. Then

$$
T=4P_1+2P_2+I,\quad \mathrm{spec}(T)=\{7,3,1\},\qquad
\boxed{D_2=(7I-T)(T-I)/8.}
$$

This scale separation is specific to the bound law. The exterior branch fails the same subtraction.

## 3 · How the same operator appears on a vortex clock

For the dyadic shells at unit density, remove the quadratic contribution instead. The dimensionless logarithmic curvature is

$$
L=\frac{2}{\log 2}[K(\mathbf1)-B]=P_1+P_2+I.
$$

The three detail grades have eigenvalues $3,2,1$. Define $N=3I-L$. It has integer eigenvalues $0,1,2$ on the details and zero on the common mode. Thus

$$
\boxed{N(2I-N)=D_2,\qquad e^{i\pi N}=I-2D_2.}
$$

Using the quadratic curvature as a clock instead would give unequal gaps 4 and 2. A scalar duration cannot turn both gaps into odd multiples of $\pi$. The two field contributions give the same projector but only the logarithmic spacing supplies this simple phase construction.

### Implementation without a list of four channels

At every internal vertex the normalized square roots of the four child weights give a unit vector $u$. Apply the shortest proper rotation taking $u$ to the uniform unit vector, then the [Hadamard frame](../../../../proofs/hadamard-cube-frame/). The first output passes the weighted mean upwards. The other three form an orthonormal detail vector. Recursing gives one mean and 21 local triplets. Their total squared norm equals $x^*Wx$. The basis inside a triplet is immaterial because the vortex branch treats all three polarizations identically.

All detail nodes use the same rule. A fine triplet becomes available first, a primary triplet one interval later, and the root triplet last. Stop when the root is available. The local waits are therefore two, one and zero intervals. A common additional two-interval wait changes nothing. No mode number is tested. Equal effective delays and rephasing against the local reference are required. A simultaneous start with equal wait times would fail.

For each nonzero wait, the physical simulation puts the local triplet in the bright space of the original [Stage VII graph](../../hadamard-null-cone-vortex-flywheel/closure-audit/stage_vii.py). An auxiliary reference carries the unused squared norm for a unit input. This is the fixed-gain preparation of Test 82. After one interval all bright components reverse. After two they return. The mean bypasses the echo. The decoded local maps give $e^{i\pi N}$ on the full weighted tree. No entry of the previous 21-coordinate lookup table enters the calculation.

| Numerical comparison | Error |
|---|---:|
| Uniform exterior selector, Frobenius norm | $3.24\times10^{-15}$ |
| Uniform bound selector, Frobenius norm | $1.33\times10^{-15}$ |
| Two-load bound selector, Frobenius norm | $3.93\times10^{-15}$ |
| Tree assembled from three simulated basis returns, Frobenius norm | $2.69\times10^{-12}$ |
| Direct 20-cell simulation, one complex input, weighted norm | $1.18\times10^{-14}$ |

These are consistency checks of the chosen architecture. The clock interval is prescribed by the echo solution. The static action has no time equation forcing that schedule.

## 4 · Gravitational trace, origin read and the energy check

Let $U=e^{i\pi N}$. For a two-path amplitude read with weights $\mu,1-\mu$ define $s=2\mu-1$. On the rotation-invariant contrast space,

$$
G_s=Q[\mu I+(1-\mu)U-P_0]=Q[I-P_0+(s-1)D_2].
$$

The trace is $17+4s=13+8\mu$. The endpoint traces are 21 and 13 and their equal average gives 17. The equality of this read weight to a constitutive field share would be an extra physical assumption. The simple halfway real read in this new schedule gives **−15**, since the finest modes have then reversed while the middle modes are in quadrature. Test 82 used a different schedule.

The same relative sign acts on the full [null-rotation blocks](../../../../proofs/g-null-rotation/) after a grade-preserving change of basis. For any such identification $Z$ from the 21 coordinates, $UZ=Z\operatorname{diag}(1,-I_4,I_{16})$. Multiplying the forward shear by this diagonal gives its inverted version for every common shear parameter. This fixes the relative sign. There is no unique spinor basis inside each band. For positive $\alpha$, $\det\exp[(\log\alpha)G_s]=\alpha^{17+4s}$. A collective determinant detector and an electromagnetic normalization still need independent justification.

**Energy is a phase slope.** In Test 82 write $\omega(g)$ for the bright frequency and $\mathcal N$ for the prepared squared norm. In a neighborhood of the four-turn solution, with the reference period retimed to $8\pi/g$, the unwrapped phase and the energy difference obey

$$
\theta(g)=-8\pi(\omega(g)-1)/g,\qquad
\boxed{\Delta=\mathcal N(\omega-1-g\omega')=
\frac{\mathcal N g^2}{8\pi}\theta'(g).}
$$

This follows from $\omega'=2h$ in Test 82. Direct differencing gives $-7.163835184$ for the slope against $-7.163835183$ analytically. On the weighted tree $U(g)=\exp(i\theta(g)N)$ and $-i U^{-1}\partial_gU=\theta' N$. Consequently the normalized phase derivative, the logarithmic field response and the two-load quadratic field response recover the same middle projector. This derivative compares re-prepared solutions, not a force measurement on one trajectory.

**A limit that matters for unification.** If all 21 local triplets are prepared identically apart from their data, the total excess conserved energy is $\Delta\sum_j\|D_jx\|_W^2=\Delta\|(I-P_0)x\|_W^2$. A longer wait does not multiply the energy. The delay rule removes sorting from the sign calculation but also removes Test 82's special energetic weighting of the middle grade. Inferring a middle-only mass correction from this return would conflate energy with accumulated phase.

## 5 · Nuclear checks and a four-slot determinant theorem

### What radial minimization selects

As a trial, one alpha occupies one complete four-leaf primary tile with constant flux density and total flux one. Use at most one per tile. The quadratic and three-halves powers are strictly convex. At fixed total on a tile, constant density minimizes its leaf work. A single alpha prefers the largest primary solid angle, the central tile. With up to four alphas the face-level cost is minimized by putting them on distinct faces. These minima can be attained simultaneously. Exhaustive enumeration of the 2,517 subsets of sizes zero through four gives multiplicities $1,4,6,4,1$ and energy exactly proportional to the alpha count. Oxygen gets four equal faces in this model and **zero extra binding**. This explains a packing pattern under the assumed constraints. The radial action alone supplies no interaction between those four occupied faces.

### Does a collective determinant supply the missing interaction?

This is a separate hypothesis motivated by the collective gravity read. Let a fixed real contraction $U$ act on four slots. When subset $S$ is active, suppose its collective contribution is $c\det U_{SS}$, with empty determinant one. The observed value at count $k$ is the uniform mean over those subsets plus any quadratic background in $k$. The constants and matrix may vary between five-mass windows, but are fixed within a window. This includes arbitrary asymmetry and mixing inside $U$. We use an orthonormal slot basis. It does not follow that nuclear binding measures this determinant.

Write $P_0,P_1$ here for the two consecutive third differences of the five values, as in [Test 63](../test-63-walsh-binding/). For this proof set $c=1$. Expand $U=I-B$ inside each minor. A fixed $j$-subset occurs in a fraction $\binom{k}{j}/\binom4j$ of the $k$-subsets. Thus the Newton coefficients at orders three and four are

$$
P_0=-\tfrac14\operatorname{tr}(\operatorname{adj}B),\qquad P_1-P_0=\det B.
$$

For invertible $B$, use $I-U^TU=B+B^T-B^TB$. Taking the trace after multiplication by $B^{-T},B^{-1}$ gives the exact leakage identity

$$
\boxed{P_0+P_1=-\frac{\det B}{4}\operatorname{tr}\left[B^{-T}(I-U^TU)B^{-1}\right].}
$$

A real contraction has $\det(I-U)\ge0$ by conjugate eigenvalue pairing. The trace on the right is nonnegative. Together $P_1-P_0\ge0$ and $P_0+P_1\le0$ yield

$$
\boxed{|P_1|\le |P_0|.}
$$

The inequality extends to singular $B$ by continuity or directly by $P_1=P_0$. It survives either sign of the common prefactor and arbitrary quadratic backgrounds. If $B$ is invertible and $U$ is orthogonal, $P_1=-P_0$. In the other direction, any interior ratio $r=P_1/P_0$ can be realized with $U=rI$ and a free common scale. The bound is sharp.

### The oxygen discrepancy

Use [AME2020 atomic masses](../data/SOURCES.md), subtracting the linear helium reference. The values at counts 0 through 4 are $0,0,-0.09184026,7.27474761,14.43666565$ MeV. These give

| Third difference | MeV |
|---|---:|
| $P_0$ | +7.55026839 |
| $P_1$ | −7.66309796 |
| $P_0+P_1$ | −0.11282957 |

The ratio is $-1.01494378$, outside the passive real interval. Holding the first four entries fixed requires moving oxygen by **at least 112.829570 keV**. The sum is exactly the old oxygen balance $Q_4-2Q_3$. With the tabulated marginal mass uncertainties the upper bound on its standard deviation allowing arbitrary correlations is 0.0006 keV. That covers mass-table uncertainty alone. The larger uncertainty is the model identification. The result does not imply energy gain in an actual nucleus.

Across the earlier 516 overlapping five-mass windows, **245** lie outside the interval, of which **155** have excess above three times the sum of the marginal-error bounds for the two differences. Each bound uses the sum of absolute coefficient times tabulated uncertainty. The counts are descriptive, with no independence assumption or discovery significance.

**Explicit exception.** The real part of a complex determinant differs from the determinant of a real amplitude read. The unitary diagonal with phases $(\pi/4,\pi/4,\pi/4,3\pi/2)$ violates the inequality for the former read. These phases lie on the eight-step grid, but the common timing rule does not produce this particular assignment. Complex phases, count-dependent responses and genuine higher-order backgrounds remain possibilities. This exception is not a fit to the oxygen gap.

## Reproduce

From this folder run the following with Python 3.12, NumPy, SciPy and SymPy.

~~~sh
OPENBLAS_NUM_THREADS=1 python -B -m unittest -v
OPENBLAS_NUM_THREADS=1 python -B verify.py
~~~

The experiment regenerates results.json and windows.csv. Inputs are Tests 63, 81 and 82, the Stage VII solver, the mass table and its uncertainty extract. The exact proofs are written algebra with symbolic and numerical checks, without a new Lean proof.
