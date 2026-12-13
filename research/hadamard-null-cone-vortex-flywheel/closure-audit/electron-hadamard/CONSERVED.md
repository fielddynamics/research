# Which 64-address read supports a conserved circulating source?

**Four-port closure · Follow-up to [static transfer](README.md) and [reciprocal feedback](FEEDBACK.md)**<br>
[Word calculation](hierarchy.py) · [Hamiltonian](conserved.py) · [Exact certificate](conserved_proof.py) · [29 tests](test_conserved.py) · [Figure](conserved.pdf)

**Operator clarification.** The [oscillator and spectral derivation](OSCILLATOR_SWEEPS.md) locates the mean below in the zero bin of the full three-sweep Walsh transform. The numbers of positive averages here refer to the feedback law.

**Result.** A uniform list of the 64 three-pole histories realizes three successive four-port averages exactly. A single common turn of the same addresses leaves nine times as much contrast. A pure winding cannot drive the scalar origin while both global phase symmetry and the tetrahedral turns are respected. Mixing the two opposite windings permits a signal through a cubic source.

**Physical limit.** The new candidate conserves total squared amplitude and energy. The steady origin share and the old static gain have different denominators. At coupling 2 the largest steady origin share in the family below is 0.12970%. The least-coupled member that attains 6.25% is linearly unstable for every number of averaging passes. No rest mass or gravitational acceleration was used in the calculation.

![Three address reads, steady response and time-dependent transfer](conserved.png)

## 1 · Two meanings of three digits [T]

Use the [four turns selected by the contact graph](../../../nuclear/shell-closure-lab/test-88-transition-exchange/proof-33/CLOSURE_BRIDGE.md). Denote the permutation fixing pole $p$ by $C_p$. Its three-step average on a four-vector is $A_p=(I+C_p+C_p^2)/3$. Let $P=J_4/4$ and $s_p$ be the three signs of pole $p$ in the normalized Hadamard basis. The contrast block of $A_p$ is $B_p=s_p s_p^T/3$. These signs have squared length 3 and off-diagonal dot product $-1$.

$$F=\tfrac14\sum_p A_p=P+\tfrac13(I-P),\qquad F^3=P+\tfrac1{27}(I-P).$$

**A word as a location.** Let $q(i,j,k)=i\oplus j\oplus k$. It is the unique binary-linear map invariant under permutations of the three digit positions that sends $(i,i,i)$ to $i$. The three coefficient matrices must coincide and adding three copies over the two-element field gives one copy. Each output has 16 preimages. Write $L$ for the 64-by-4 matrix that repeats a four-vector over these preimages.

A simultaneous turn is affine over the two-bit symbols. XOR of its three translated digits retains exactly one translation. Thus $q(C_p i,C_p j,C_p k)=C_p q(i,j,k)$, and for the shared-turn average $M$ including its constant component,

$$M L=L F,\qquad L^T M L/16=F.$$

This is one pass with contrast $1/3$. It retains the previous graded contrast traces $1,4,16$ and $17+4s$. If independent rotations act on each digit instead, the operator is $F^{\otimes 3}$. A nonconstant Walsh character of $q$ is a product of three nonconstant characters. Each contributes a factor $1/3$, giving $F^{\otimes 3}L=LF^3$. An individual digit rotation need not preserve the physical contact graph. This independence is an added premise.

**A word as a sequence.** Interpret $(i,j,k)$ as the first, second and third pole chosen on the same ports. The uniform mean of the **ordered** products is

$$\boxed{\frac1{64}\sum_{i,j,k} A_k A_j A_i=F^3.}$$

Distributivity suffices. The individual matrices need not commute. Each separate step can use the contact-preserving global turn through its induced action on $q$. Equal weights on all histories supply the independence in time. Uniformity at each position separately does not suffice. These are different mechanisms for realizing the same four-dimensional output.

## 2 · Exhaustive check of the 63 nonempty closed sets [T/D]

The [earlier orbit result](../../../nuclear/shell-closure-lab/test-88-transition-exchange/proof-33/OCCUPIED_PAIRS.md) gives one four-word orbit and five twelve-word orbits. Recompute these from the common turns. Suppose a closed support $S$ is now used as a uniform set of histories. Its average commutes with all even permutations, hence it is $P+\kappa_S(I-P)$ because the group is transitive on ordered distinct pairs.

Let $l,m,d$ count words having respectively one, two and three distinct symbols. The trace of $B_kB_jB_i$ is the product of the three pairwise sign dot products divided by 27. The traces in these three cases are $1,1/9,-1/27$. Dividing by the dimension of the contrast space gives

$$\boxed{\kappa_S=\frac{27l+3m-d}{81(l+m+d)},\qquad
\kappa_S=\frac1{27}\ \Longleftrightarrow\ d=6l.}$$

The program verifies the complete matrices with integer arithmetic. Of 63 nonempty supports, **15** give the full three-pass gain. Seven omit the constant words and include only two-symbol orbits. Eight include the constant words and both all-distinct orbits.

| Uniform set of histories | Number of such sets | Contrast |
|---|---:|---:|
| Four constant words | 1 | $1/3$ |
| A twelve-word repeated-symbol orbit | 3 | $1/27$ |
| A twelve-word all-distinct orbit | 2 | $-1/81$ |
| A repeated-symbol orbit plus the four constants | 3 | $1/9$ |
| An all-distinct orbit plus the four constants | 2 | $2/27$ |
| All 64 words | 1 | $1/27$ |

Every orbit in the table has uniform one-digit marginals. The correlations between successive choices control the answer. The 12-to-16 move used in the earlier R3 thought experiment changes $1/27$ to $1/9$ **if** occupied locations determine the available histories. No nuclear identification follows from that assumption. [All supports](history_supports.csv)

## 3 · A symmetry obstruction independent of the feedback coefficient [T]

The 36-coordinate Stage IX cell has two normalized symmetric chamber windings $w_+$ and $w_-=\bar w_+$. A lateral tile with XOR label $d=1,2,3$ carries $\zeta^{d-1}/\sqrt{24}$ in $w_+$, with $\zeta=e^{2\pi i/3}$. Both windings vanish on the eight central tiles and the origin. Each common turn acts by one of the two nontrivial cube roots on the respective winding.

Suppose the dynamics is equivariant under the common tetrahedral turns and global phase multiplication. Starting from $w_+$, a turn and the matching phase shift give identical initial states. Uniqueness of evolution preserves this equality. A scalar origin transforms trivially under a turn but acquires the nontrivial phase under the shift. Its amplitude must be zero. The same reasoning applies to $w_-$. The [exact calculation](conserved_certificate.txt) also shows that the common nontrivial rotation sector has real dimension four and vanishes at all central and origin coordinates. This statement concerns the pure sector in an isolated symmetric system. An external field or a state that already contains another sector changes the premise.

For complex coefficients $a,b$ multiplying the two senses, a cubic origin source must carry one unit of common phase and be invariant under the order-three turn. The only allowed degree-three monomials are $a^2\bar b$ and $b^2\bar a$. There is no linear term. Interchanging the senses selects their sum for an exchange-even scalar. This is the lowest polynomial order permitting a source under these conditions.

## 4 · A conservative example and its sharp steady bound [D]

Keep the 36-coordinate linear Hamiltonian $H$ and the ring assignment $R$ from [the previous study](FEEDBACK.md). Let $D$ inject the central tiles and $K=D[I_2\otimes(P+\kappa(I-P))]R$. The new interaction is a hypothesis. It uses local amplitude times local intensity so that the source transforms with global phase.

$$\mathcal E=\psi^\dagger H\psi+2g\,\Re[\psi^\dagger K(|\psi|^2\odot\psi)].$$

For $z=K^T\psi$, the equation $i\dot\psi=\partial_{\bar\psi}\mathcal E$ is

$$i\dot\psi=H\psi+g[K(|\psi|^2\odot\psi)+\bar z\odot\psi^2+2 z\odot|\psi|^2].$$

The autonomous Hamiltonian conserves energy. Common phase invariance conserves $\|\psi\|^2$. This conserved quantity is dimensionless. No physical unit of electric charge or mass has been assigned.

**Exact stationary family.** Put $|a|^2+|b|^2=1$ and let $e_0$ select the scalar origin. At unit total norm write

$$\psi=\sqrt{1-p}(a w_++b w_-)+o e_0,\quad p=|o|^2.$$

The two linear windings have eigenvalue zero. Each ring returns the same cubic sum $C=(a^2\bar b+b^2\bar a)/(8\sqrt{24})$ by the three-term root-of-unity identity. With the central amplitudes zero the reverse terms vanish. The central equations reduce to

$$o=g(1-p)^{3/2}C,\qquad
\boxed{p=g^2|C|^2(1-p)^3.}$$

There is one solution in $[0,1)$ for the population, independent of $\kappa$. For $a$ real nonnegative and $b=|b|e^{i\theta}$, the numerator squared is $|ab|^2(1+2|ab|\cos3\theta)$. The maximum is $1/2$, attained for equal amplitudes and relative phase a multiple of $2\pi/3$. Thus

$$p/(1-p)^3\le g^2/3072.$$

At $g=1$ and $g=2$ the maximum steady percentages are respectively 0.03252% and 0.12970%. The maximizing configuration is a standing combination with zero signed winding. A circulating mixture can also excite the origin. The energy of these exact stationary states is zero in the specified Hamiltonian.

**Two denominators.** The source on each central tile in this family equals $o$. Pooling corresponding A and B drives gives four entries $2o$, of squared norm $16p$. For nonzero drive the origin-to-pooled-drive ratio is still exactly $1/16$. The origin-to-conserved-norm ratio is $p$. The distinction survives reciprocal feedback and conservation. Neither calculation specifies which ratio enters the gravitational boundary action.

## 5 · Forcing the steady origin share to 1/16 [T within this model]

Solving the preceding bound backwards at $p=1/16$ gives

$$g\ge\sqrt{\frac{3072p}{(1-p)^3}}=\frac{512}{15\sqrt5}\simeq15.26489.$$

At equality the standing pair has real lateral entries $(2,-1,-1)\sqrt5/16$ on each ring, up to symmetry, and scalar origin $1/4$. The ring-uniform Walsh block has nine coordinates. Denote its linear matrix by $h$, its feedback map by $k$ and the diagonal of squared lateral amplitudes by $L$ with zero on the central and origin coordinates. The common sector of $k$ is independent of $\kappa$. Put $B=g(kL+Lk^T)$. Differentiating the real and imaginary perturbations at the real state gives the two blocks $h+3B$ and $h+B$. The squared-frequency matrix $(h+B)(h+3B)$ has a characteristic polynomial containing the factor

$$25x^3-590x^2+2521x-3876.$$

Its discriminant is $-233287512000$. The conjugate nonreal squared frequencies give an exponentially growing direction, regardless of how the contrast gain is chosen. This rules out the **minimum-coupling** state as a stable way to impose the target. It leaves higher couplings open. For example the [inverse grid](conserved_inverse.csv) at imbalance 0.5, phase $\pi/3$, $g\simeq68.10$ and four positive averages shows no exponential growth at the sampled point. The target was imposed in this inverse calculation.

## 6 · Measurements and scope [D]

Starting with the origin empty, at $g=2$, $\kappa=1/27$ and zero relative phase, we integrated the nonlinear flow through time 24. The [481 samples per run](conserved_time.csv) give the following peak scalar populations.

| Initial winding power split | Peak scalar origin population |
|---|---:|
| 100/0 | below $10^{-22}$ percent |
| 75/25 | 0.33205% |
| 50/50 | 0.47539% |

The time evolution is oscillatory. The transient peak can exceed the stationary bound. Total norm squared and energy drift by less than $10^{-12}$ on these runs.

The [spectral grid](conserved_grid.csv) covers 11 equally spaced couplings from 1 to 2, 11 imbalances from 0 to 1 and 13 phases from 0 to $\pi/3$, inclusive. Sixteen contrast multipliers give 25,168 cases. The largest stationary residual is below $1.2\times10^{-15}$. We flag real parts above $10^{-7}$ in the real linearization. The [summary](conserved_summary.csv) gives 804, 221, 1,303, 0 and 0 flagged cases for zero through four equal positive averages. There is no general monotonicity. These finite tests cannot exclude weak growth, Jordan blocks or nonlinear instabilities. The [oscillator comparison](OSCILLATOR_SWEEPS.md) adds two signed controls and separates repeated averaging from the actual Hadamard sweeps.

To reproduce from this directory use NumPy, SciPy, SymPy and Matplotlib.

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B hierarchy.py
python3 -B conserved_proof.py
python3 -B conserved.py
python3 -B plot_conserved.py
python3 -B -m unittest -v test_conserved
~~~
