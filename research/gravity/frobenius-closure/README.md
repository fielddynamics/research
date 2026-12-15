# TetA, TetB and the Frobenius reflection

**Research note · 14 December 2026**  
**[T]** Finite calculations for the specified coordinates and permutation group. **[D]** Consequences for intensities require the assumed symmetries of a detector. **[E]** Physical selection of a routing or a field coupling remains open.

**Main finding.** The trigram swap, placed at four particular offsets around the Singer cycle, generates exactly the labeled grades of Proof 35. A gain profile respects all four swaps if and only if it is constant within each grade. This gives a test of the uniformity assumption in the three-scan proposition.

## Reading the diagram

The top panel uses the vertex convention of [Proof 31](../../../proofs/hadamard-vortex-return/). TetA has the four blue vertices with coordinate product +1. TetB has their orange opposites. The green octahedron is the region where the two tetrahedra overlap. The labels A0 through A3 and B0 through B3 identify vertices.

Follow A2 in the two examples. Reflecting across the plane $y=z$ pairs A2 with A3 inside TetA and B2 with B3 inside TetB. Inverting all three coordinates pairs A2 with B2 across chambers. These are geometric correspondences. No transport through the core is assumed.

The lower panel uses a different numbering system. Each integer from 0 through 20 labels one Walsh direction. The seven purple entries are the directions fixed by the reflection acting on the three digits. The term **Fano plane** describes how those seven labels relate to one another in finite geometry. It gives no spatial location for them inside either chamber.

![Blue TetA and orange TetB form a stellated octahedron with a green octahedral core. A separate table highlights the seven fixed Walsh directions in purple.](frobenius.png)

[Download the one-page vector diagram](frobenius.pdf)

## 1. Which Frobenius?

Use the frequency labels of [Proof 35](../../../proofs/hadamard-gravity/), with $v=(1,0,0)$, $L(a,b,c)=(\omega c,a+c,b+c)$ and position $i=[L^iv]$. Write $\omega^2=\omega+1$. The projective brackets identify nonzero scalar multiples. All positions below are zero-based.

* **Square each coefficient** in this coordinate basis. The map $\sigma(a,b,c)=(a^2,b^2,c^2)$ induces a permutation $J$ of the 21 points. Normalizing the last nonzero coordinate to one shows that a fixed point has binary coordinates. Its fixed plane is $F=\{0,1,2,7,14,15,20\}$. This plane depends on the coordinate frame.
* **Raise a field element to the eighth power** in $\mathbb F_{64}=\mathbb F_4[t]/(t^3+t^2+t+\omega)$, where multiplication by $t$ implements $L$. This involution acts by $i\mapsto 8i\bmod21$ and fixes the seven multiples of three. Both involutions square scalars in $\mathbb F_4$, but the second also moves the basis elements $t,t^2$.

The three Singer subplanes $S_r=\{i:i\equiv r\bmod3\}$ intersect $F$ in $\{0,15\}$, $\{1,7\}$ and $\{2,14,20\}$ respectively. The last triple lies on the line $a=b$. Each of the four seven-point sets cuts seven ambient lines in triples and fourteen in singletons. Every pair of its points lies on exactly one of the triples.

## 2. The I Ching connection and the chamber check

Write the three digits simultaneously as $z=a+\omega b$ with $a,b$ binary trigrams. Then

$$
\omega z=b+\omega(a+b),\qquad \omega\sigma(z)=b+\omega a.
$$

Multiplication by $\omega$ is the threefold XOR read in the [common-mode study](../../exploratory/i-ching/COMMON_MODE_AND_SHARED_ZONE_PROOF.md). The second equation is trigram exchange. The prefactor disappears projectively, so **the swap and coefficient Frobenius induce exactly the same permutation**. The [reciprocity study](../../exploratory/i-ching/ICHING_FINITE_FIELD_RECIPROCITY.md) already records the seven fixed points and seven pairs. Here they are located in the particular cycle of Proof 35.

| Fixed points | Exchanged pairs |
|---|---|
| 0, 1, 2, 7, 14, 15, 20 | (3,13), (4,16), (5,17), (6,10), (8,11), (9,18), (12,19) |

For independent $a,b$, cyclic orderings of the three points $a,b,a+b$ make one orbit. Swapping $a,b$ reverses its order. Each of the seven pairs thus records both orientations of one binary Fano line. The seven fixed labels come from dependent trigrams. As a linear operator on the 21 contrasts, $J$ has **14 even directions** (seven fixed basis vectors and seven pair sums) and **7 odd directions** (pair differences). The seven fixed labels alone do not exhaust the invariant linear space.

**[T] Geometry check.** Follow [Proof 31](../../../proofs/hadamard-vortex-return/) with TetA vertices $(+++),(+--),(-+-),(--+)$ and TetB their negatives. Squaring a digit exchanges labels 2 and 3. This is the reflection $(x,y,z)\mapsto(x,z,y)$, which preserves each tetrahedron and reverses the threefold turn. Spatial inversion sends every vertex to the opposite chamber and commutes with the turn. In the 15-site Hamiltonian the reflection commutes with the graph for arbitrary center links. Inversion fails already on the unequal chamber energies 0 and 2. Both commute with the designed return at $\pi$. A snapshot at that return cannot distinguish the two symmetries by commutation alone. This comparison leaves P versus PT open and does not identify the permutation with a physical time reversal or with a measured circulation.

## 3. What the polynomial counts

On the three grades let $Y_s=\operatorname{diag}(1,sI_4,I_{16})$. The fixed labels fall in groups of 1, 2 and 4. The seven pairs fall in groups of 0, 1 and 6. Consequently

$$
\operatorname{tr}Y_s=f(4,s)=f(2,s)+2(6+s).
$$

| State | Fixed labels | Odd subspace | Even subspace | Total |
|---|---:|---:|---:|---:|
| TetB, $s=-1$ | 3 | 5 | 8 | 13 |
| Field Origin, $s=0$ | 5 | 6 | 11 | 17 |
| TetA, $s=1$ | 7 | 7 | 14 | 21 |

These are signed traces. The fixed column is included in the even column. The variable $s$ weights a grade. It does not specify the spatial operation $J$. The binary polynomial here counts a subgeometry and leaves the framework value $K=4$ unchanged.

**Walsh subtlety.** For binary $v,x$, the field trace of $v\cdot x$ is always zero, so taking just the binary rows and columns of the raw character table gives all ones. Sum the three scalar copies first. For nonzero binary $v$ the raw orbit sum on binary $x$ is

$$
4\,\mathbf1_{v\cdot x=0}-1=1+2(-1)^{v\cdot x}.
$$

Subtract one and halve to obtain each of the seven binary Walsh contrasts. Append the constant row to get the order-eight Hadamard matrix. The test also checks the formal triple sum at zero, whose three terms coincide. The seven binary points alone do not provide an invertible submatrix of the raw field transform.

## 4. Four placements recover the grade hypothesis

Let $C$ advance one position. Define $J_k=C^kJC^{-k}$, the same swap expressed from a different cycle start. **A placement is a relabeling.** It is neither an extra physical sweep nor a claim that the device implements $J_k$. For a set of offsets, draw an edge between every pair exchanged by each chosen map. A scalar profile is invariant under those maps exactly when it is constant on each connected component.

For offsets **1, 7, 14, 20**, the components are exactly

$$
\{0\},\quad\{1,4,14,16\},\quad\{2,3,5,6,7,8,9,10,11,12,13,15,17,18,19,20\}.
$$

The implementation enumerates every subset through size five and checks the selected groups independently with permutation-group arithmetic. A flag means a distinguished point on a specified projective line.

| Placements | Subsets | One orbit | Sizes 1, 4, 16 | Published labeled grades |
|---:|---:|---:|---:|---:|
| 1 | 21 | 0 | 0 | 0 |
| 2 | 210 | 0 | 0 | 0 |
| 3 | 1,330 | 126 | 0 | 0 |
| 4 | 5,985 | 4,725 | 252 | 1 |
| 5 | 20,349 | 19,530 | 168 | 1 |

The 252 quartets cover 84 of the 105 possible flags. The unique quartet is conditional on the published labels, the chosen basis and this family of conjugates. It was found by exhaustive search against a known target. The search gives no independent physical preference for those offsets.

There is a shorter uniqueness check. Only placements 0, 1, 7, 14 and 20 preserve both the point 0 and the line $c=0$. Any exact realization of the labeled grades must draw from these five. Of their five four-element subsets, only the one omitting 0 connects the entire middle grade and the entire finest grade. The generated group has order 1,152. It lies inside the flag stabilizer in the projective semilinear group. The full group has order $2(64-1)(64-4)(64-16)/3=120960$ and acts transitively on 105 flags, so this subgroup is the full flag stabilizer.

Four **consecutive** placements 0, 1, 2, 3 instead select point 2 on the line $a=0$ with other points 1, 5, 15, 17. Translating the start moves that flag, and none of the 21 starts gives the published flag. The five-point union agrees with the earlier experimental energy probe's support. That probe gave position 15 the negative weight, whereas these placements distinguish position 2. The support match does not recover the signed decoder.

Five consecutive placements generate the full projective semilinear group. For the published quartet, a fifth placement has four possible outcomes. Adding 0 leaves the three grades intact. Two choices merge just the first two grades, two merge the last two and twelve merge all three. The count of placements by itself does not determine the result.

## 5. Two tests for proposed transmissions

**[D] Test approximate grade symmetry.** For real intensities $p_i$, sum the squared differences over the seven exchanged pairs of each placement in the published quartet, counting repetitions. Call this sum $d^2$. If $\bar p$ replaces each grade by its own mean, then

$$
\|p-\bar p\|_2\leq \sqrt{2}\,d .
$$

The incidence matrix of the pair differences gives graph Laplacian $\sum_k(I-J_k)$. Its kernel consists of the three grade constants. Exact polynomial root counting excludes positive eigenvalues through $1/2$, giving the bound on the orthogonal complement. For five consecutive placements the same argument gives $\sqrt{3}\,d$ with the single global mean and those five placements. In particular, exact invariance under five consecutive placements would force equal intensities. Their common magnitude is free. For a mixing device even full permutation symmetry allows $T=I/2+\mathbf1\mathbf1^T/42$, which fails the diagonal product law.

**[T] Test the two seven-point detectors.** Measure incoherent sums over $k+F$ for all shifts. The resulting circulant has full rank 21. For the Gram matrix its characteristic polynomial is

$$
(x-49)(x-1)^2(x^3-28x^2+84x-56)^2(x^3-10x^2+24x-8)^4.
$$

The nonzero constant term certifies invertibility. A Singer subplane gives only three independent sums because its translates repeat after three shifts. For example, moving intensity from position 0 to 3 leaves all those sums unchanged but changes the unshifted fixed-plane sum. The four-point detector in Proof 35 already has full rank and uses fewer inputs per reading. The seven-point detector supplies an independent consistency check if it can be prepared separately.

## Scope and reproduction

These are identities and counterexamples in finite geometry. They do not establish a shared physical chamber, a mechanism selecting the four placements, the absolute value of a gain, the source ratio or a measured gravitational constant. A useful next experiment is to compute the gain profile from independently specified dynamics and evaluate the symmetry residual before averaging any grades.

Run in this directory with Python 3.10+ and SymPy. To redraw the vector PDF and PNG, also install NumPy and Matplotlib.

    python -B frobenius.py
    python -B -m unittest -v
    python -B diagram.py

[Report](verify_output.txt) · [30 tests](tests.txt) · [All 21 positions](positions.csv) · [All 252 quartets](quartets.csv) · [Code](frobenius.py)

The label order and graph conventions were checked against fielddynamics/research revision 953376f. The archive includes the study only. Repository links above resolve in the full checkout.
