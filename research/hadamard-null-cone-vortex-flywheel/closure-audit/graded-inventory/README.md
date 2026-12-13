# One inventory, two ways to index 21 contrasts

[Python verifier](verify_graded.py) · [All 21 coordinates](coordinates.csv) · [Stage VII inverse](../inventory-read/README.md)

## Result

The depth grades 1, 4, 16 and the three sweeps of seven can be assigned simultaneously to the **same** invariant Walsh contrasts. The construction below supplies a possible read protocol. It does not show that the vortex dynamics select it. For a retained ledger, the Field Origin operator gives ranks **17, 20, 21** over one, two and three shifted observations. Destructively applying the same filters in series leaves rank **12**. The total count is separate throughout.

## 1. What the matrix acts on

The [G matrix synthesis, Part III](https://github.com/fielddynamics/research/blob/main/research/g_from_topology/g_matrix_synthesis.md) uses
$G_s=\operatorname{diag}(1,sI_4,I_{16})$ in depth order. The [recursive generator](https://github.com/fielddynamics/research/blob/main/research/g_from_topology/updated-research/RECURSIVE_SIERPINSKI_GENERATOR.md) locates those sizes in the detail spaces.
Its trace $17+4s$ is independent of the input. The inventory-dependent quantity is the vector $G_s c$. At $s=-1$ the matrix is invertible. At $s=0$ it drops the middle grade. This experiment uses $G_0$ as a filter. The exponential $\alpha^{G_0}$ in the determinant formula acts with factor **one** on the middle grade, so it would not drop those components.

Take real occupancies $b$ indexed by pairs of binary trigrams. Use the unnormalized symplectic Walsh signs $H_{(a,b),(c,d)}=(-1)^{a\cdot d+b\cdot c}$, with binary dot products. The rotation $R(a,b)=(b,a\oplus b)$ fixes zero and makes 21 triples. The ledger is the total $A$ and one sum $c_\ell$ of Walsh coefficients per nonzero frequency triple. If $W$ stacks the 21 sums of Walsh rows, then

$$
A=\mathbf1^T b,\qquad c=Wb,\qquad
\frac{A}{64}\mathbf1+\frac{W^Tc}{192}=\frac{I+R+R^2}{3}b.
$$

The verifier checks this on the full matrix. It reconstructs the rotation average. Distinct singletons related by $R$ already coincide. The one-dimensional depth grade is a contrast, separate from $A$. See [Proof 26, §§3–5](https://github.com/fielddynamics/research/blob/main/proofs/recursive-field-closure-response/PROOF_26.md) and [Atomic inverse reconstruction](https://github.com/fielddynamics/research/blob/main/research/g_from_topology/updated-research/ATOMIC_INVERSE_RECONSTRUCTION.md).

## 2. Two labels determine every coordinate

Use the [I Ching finite-field convention](https://github.com/fielddynamics/research/blob/main/research/exploratory/i-ching/ICHING_FINITE_FIELD_RECIPROCITY.md). Write each nonzero Walsh frequency as $x=a+\omega b$ in GF(64), with $a,b$ trigrams in the self-dual normal basis of GF(8) and $\omega^2+\omega+1=0$. Multiplying by $\omega$ implements $R$. Give each triple the labels

$$
n=x^9\in\mathrm{GF}(8)^*,\qquad x^{21}=\omega^j,\quad j=0,1,2.
$$

Both are constant on the triple. If two labels agree, the ratio of their representatives has order dividing $\gcd(9,21)=3$. Hence it belongs to $\mathrm{GF}(4)^*$ and the representatives belong to the same triple. This proves a bijection to seven trigrams times three phase labels. Trigram swap takes $j$ to $-j$ at fixed $n$. A phase label is a discrete index here, without a calibrated duration or frequency.

The [read sweep synthesis, Part II](https://github.com/fielddynamics/research/blob/main/research/g_from_topology/read_sweep_synthesis.md) suggests three groups of seven. This construction realizes the count without identifying the seven with physical faces and axes. Grade each frequency by its last nonzero digit pair, in the original bit order. Entries below are the **depth**, with depth 2 the only one weighted by $s$.

| Trigram | Phase 0 | Phase 1 | Phase 2 |
|---|---:|---:|---:|
| 001 | 2 | 3 | 3 |
| 010 | 1 | 3 | 3 |
| 011 | 2 | 3 | 3 |
| 100 | 3 | 3 | 3 |
| 101 | 3 | 3 | 3 |
| 110 | 3 | 2 | 2 |
| 111 | 3 | 3 | 3 |
| **Trace per phase** | **$5+2s$** | **$6+s$** | **$6+s$** |

Consequently the traces split as $7+7+7$, $5+6+6$ and $3+5+5$. The depth flag and field basis matter for the individual entries. The three groups are a partition of modes. They do not establish three equal physical losses.

## 3. A test of closure with memory

Choose $\eta$ with $\eta^9=1,\eta^{21}=\omega$. Multiplication by $\eta$ cycles $j$ at fixed $n$ and cubes to $R$ on frequencies. It induces a permutation $T$ of order three on the ledger. The verifier constructs its dual permutation on all 64 addresses. This turn differs from the rotation $R$ already averaged out.

Let $P=G_0$. If each read observes the same retained record, define $L$ by vertically stacking the three blocks $P,PT,PT^2$. Its output is $Lc=(Pc,PTc,PT^2c)$. Each coefficient is observed one, two or three times according to its row in the table. Thus $L^TL$ is positive diagonal, and $(L^TL)^{-1}L^T$ recovers $c$. One observation misses four coordinates. Two miss one coordinate in row 110. Three recover every coordinate.

In contrast, $(PT)^3$ preserves only the four rows without any depth-2 entry. Its rank is 12. A change of the TetB sign alone cannot restore erased coordinates either, since $PG_{-1}=P$. Also $[T,P]$ has rank six. A physical realization of this read needs a reference fixing the grade filter relative to the turning labels. A symmetry-preserving channel alone does not supply this choice.

**Concrete collision.** For each hidden row $w$ of $W$, $b=(\mathbf1+w^T)/4$ is binary with 16 occupied cells. Its only nonzero invariant contrast equals 48 in that hidden coordinate. Four different inventories therefore have the same total and zero origin output. These are mathematical controls. They have no assigned isotope or binding energy.

## 4. Can the inherited resonance carry the result?

A constructive test uses the [Stage VII cross block](../inventory-read/README.md) and the equal-frequency projection of the inherited interaction. Cycle corners 1,2,3 together while holding corner 0 fixed. The twelve outer directed edges form four triples. Place four trigram rows on their real components and three on imaginary components in a fixed phase convention. Place the total on the real inner slot at corner 0. The CSV specifies every slot. This assignment is a design choice.

Writing $E$ for this real $32\times22$ embedding, the verifier proves $E^TE=I$ and checks that the physical corner permutation on the slots implements $\operatorname{diag}(1,T)$ on the code. For both the direct and equal-frequency cross blocks $X$, the real map $\operatorname{diag}(X,X)E$ has rank 22. The frequency-1 projection alone has rank 16. The equal-frequency calculation is for the linear interaction with gain frozen. It is separate from the following instantaneous nonlinear check.

Choose a fixed TetA probe $a=C^{-T}e_{12}$ with zero-based slot 12 the fixed inner coordinate. Then $\operatorname{Re}(a^\dagger Cb_{\rm chamber})=A$. For a nonempty nonnegative input, this fixes the sign and opens the gain. We supplied the three encoded snapshots to the original Stage VII derivative separately and decoded the local responses. All 197 cases recovered all 22 coordinates within absolute tolerance $2\times10^{-10}$. The inputs were four collision controls, the full block, 64 singletons and 128 seeded binary samples. The empty input has zero gain and is outside the inverse test.

**Limit.** The choice of phase convention, encoding, probe, repeated access and turn is imposed. The equations do not yet show a field preparing them autonomously. The test establishes algebraic capacity and an explicit inverse under these conditions. It does not derive a clock, nuclear state, energy scale or Newton's constant. The next discriminating test is whether a native trajectory can produce the three readings from one preparation without externally resetting or relabelling the source.

Run **python -B verify_graded.py** with NumPy, SciPy and SymPy. This also runs the previous inverse checks and regenerates the coordinate table.
