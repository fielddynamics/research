# How Frobenius connects 28 elements to 21 directions

Research experiment · 14 December 2026 · Companion to [Proof 35](../../../proofs/hadamard-gravity/). All changes are confined to this study.

**The useful link is a set of seven labels.** Once the cube and field coordinates are aligned, each label collects four geometric elements and three projective directions. Every seven-point Singer subplane visits every label once. The seven totals can test equality of grade intensities. A unit input shared across the 28 paths has minimum squared cost $1/28$ under an explicit cost law.

**Status.** [T] denotes finite mathematics, [D] a deduction under a stated model and [E] an exploratory physical interpretation. The construction leaves the absolute electromagnetic scale open.

## 1. Two operations called Frobenius [T]

In the conventions of Proof 35, $t^3=t^2+t+\omega$ and $t^{21}=\omega$ in $\mathbb F_4[L]$. Write a nonzero vector as $t^k$ and its direction as $i=k\bmod21$. The scalar copies of one direction differ by powers of $\omega$. All indices start at zero.

| Operation | Fixed projective positions | What it preserves |
|---|---|---|
| Square the three coefficients in the basis $1,t,t^2$ | 0, 1, 2, 7, 14, 15, 20 | The coordinate flag of grades |
| Raise the field element to the eighth power, $\tau(x)=x^8$ | 0, 3, 6, 9, 12, 15, 18 | Field addition and multiplication |

The first operation fixes $t$ and changes $t^3$. See the [earlier reflection study](../frobenius-closure/) for its geometry. The second induces $i\mapsto8i\bmod21$. Its fixed plane is one of the three orbits of $L^3$ on **directions**. The other two planes are exchanged. Only the residue-zero class is a subgroup of the projective cycle.

The multiplicative group has odd order 63. Its field automorphism $\tau$ lies outside that group. Among the involutory exponent automorphisms of the cyclic group, exponents 8, 55 and 62 fix 7, 9 and 1 nonzero elements respectively. Only 8 is the field involution. It fixes $\mathbb F_8$, so the 56 remaining vectors form **28 unordered pairs**.

For the field construction and the norm in the existing framework see [Finite-field reciprocity, sections 1–3](../../../research/exploratory/i-ching/ICHING_FINITE_FIELD_RECIPROCITY.md).

## 2. Where the 28 pairs go [T]

Write $x=a+\omega b$ over $\mathbb F_8$. Then $\tau x=a+b+\omega b$. Each free pair corresponds to the unordered trigram edge $\{a,a+b\}$ with $b\ne0$. Every such edge occurs exactly once.

There is a second, explicit labeling by the [28 skew Walsh channels](../../../research/exploratory/i-ching/WALSH_SKEW_CHANNEL_ACTION.md). Put

$$d=x+x^8,\qquad n=x^9,\qquad k=n/d^3,\qquad r=dk.$$

The elements $x/d$ and $x^8/d$ are the two roots of $z^2+z+r$. These roots lie outside $\mathbb F_8$, so $\operatorname{Tr}_{8/2}(r)=1$. Indeed $z^2+z$ has the four trace-zero elements as its image in $\mathbb F_8$. Conversely each trace-one label $(d,k)$ recovers a unique unordered pair as the roots of $X^2+dX+kd^3$. The resulting 28 matrices

$$A_{d,k}e_a=(-1)^{\operatorname{Tr}_{8/2}(ka)}e_{a+d}$$

are skew, square to $-I$, and have Frobenius Gram matrix $8I$. This bijection labels a basis. It does not identify the two underlying linear actions.

Scaling by $\mathbb F_8^\times$ preserves $r$ and squaring sends $r$ to $r^2$. The four trace-one elements split into unity and a triple, giving orbits of size **7 and 21**. Multiplication by $t$ fails to preserve the pair set. The affine maps $x\mapsto cx+a$ with $c\in\mathbb F_8^\times$ and $a\in\mathbb F_8$ are transitive on the pairs, but nonzero translations move the origin and fail to descend to the projective quotient.

**Direct projection fails a uniformity test.** Seven pairs have $r=1$. Their endpoints differ by a scalar in $\mathbb F_4^\times$ and land on the same fixed direction. Each of the other seven exchanged direction pairs receives three vector pairs. Equal endpoint weights give $2/56$ on seven directions and $3/56$ on fourteen. The unsigned incidence matrix has rank 14.

## 3. A common grouping of TetA, TetB and the field [T, conditional on the frame]

The [geometric inventory](../../../docs/01-foundations/09-twenty-eight-geometric-elements.md) counts eight vertices, twelve tetrahedral edges and eight faces. For the experiment mark the cube vertices by three-bit signs, with zero denoting a positive sign. Even bit parity gives TetA and odd parity gives TetB.

* Each body diagonal supplies two opposite vertices and their two opposite faces, one vertex and one face from each chamber. Label these four objects by the odd endpoint of the diagonal.
* Label each tetrahedral edge by the XOR of its endpoints. Each nonzero even label collects two edges from each chamber.

Use the self-dual normal basis $\beta,\beta^2,\beta^4$ with $\beta^3+\beta^2+1=0$ to read the seven labels in $\mathbb F_8^\times$. The script takes the first root in exponent order. Cyclically rotating the bit convention permutes the labels.

The field norm $n=x^9$ is unchanged by both $\tau$ and the three scalar copies of a direction. Its value at position $i$ is $t^{9i}$, so it depends exactly on $i\bmod7$. Each norm value contains nine nonzero vectors, one fixed under $\tau$ and four free pairs. The four geometric objects in that group can be linked to **all three** projective directions sharing the norm.

| Label | Projective positions | Geometric objects |
|---|---|---|
| 111 | 0, 7, 14 | Vertices 000 and 111 and their opposite faces |
| 110 | 1, 8, 15 | Four edges with XOR 110 |
| 101 | 2, 9, 16 | Four edges with XOR 101 |
| 001 | 3, 10, 17 | Vertices 110 and 001 and their opposite faces |
| 011 | 4, 11, 18 | Four edges with XOR 011 |
| 100 | 5, 12, 19 | Vertices 011 and 100 and their opposite faces |
| 010 | 6, 13, 20 | Vertices 101 and 010 and their opposite faces |

The norm is intrinsic to the field. Matching geometric labels to field elements uses the marked cube. There is an obstruction to a one-to-one identification respecting the indicated cyclic rotation. Cycling the cube axes fixes two vertices and two opposite faces. Field squaring fixes just one unordered free pair, $\{\omega,\omega^2\}$. The fixed counts must agree under an equivariant bijection. Our incidence construction avoids choosing any order within a group of four.

## 4. How to test equality [T]

Let $P$ be the seven-by-21 norm incidence matrix and $F$ the 21-by-three indicator of the Singer classes $i\bmod3$. Since 3 and 7 are coprime, every class visits every norm label once. Hence $PF$ is the all-ones matrix. A source with equal entries within each Singer class, normalized to total one, loads every group by $1/7$, regardless of the three class totals.

A profile depending only on the norm and also constant on each Singer class must be constant everywhere. There is another practical test if the three **grades** have respective intensities $a,b,c$. The seven group totals are

| Positions modulo 7 | Total |
|---|---|
| 0 | $a+b+c$ |
| 1, 2, 4 | $b+2c$ |
| 3, 5, 6 | $3c$ |

Thus equal totals imply $a=b=c$. The three totals recover all three intensities, starting with $c$. Without grade symmetry, transferring intensity between positions 0 and 7 leaves every total unchanged and can change the product. Proof 35's full scan avoids this loss.

For the proposed eigenpattern test, $B$ has row and column sums four. Summing $Bp=\xi p$ for $p>0$ gives $\xi=4$. At a maximum the four neighbors must have that same value. Since the mask contains shift one, this propagates around the entire cycle. The positive solutions are **every** $p=c\mathbf1$ with $c>0$. On the three Fano classes the characteristic polynomial is $(z-4)(z^2+4z+7)$.

The second logarithmic derivatives for the two Proof 35 masks are $-17$ and $-21$ independently of $p$. For example, $c=1/4$ and $1/8$ pass the same symmetry, eigenvector and curvature tests, while their products differ by $2^{21}$. Each admits a lossless two-port completion with first column $(\sqrt c,\sqrt{1-c})$ and orthogonal second column. Conservation alone leaves the transmitted fraction free.

Of the 63 characters $\chi_m(t^k)=\exp(2\pi i mk/63)$ exactly the 21 with $3\mid m$ descend to directions. Their orders 1, 3, 7, 21 occur with multiplicities 1, 2, 6, 12. Seven are $\tau$-invariant. Every projective character has product one because $0+\cdots+20=210$, and every squared modulus equals one. Only the trivial character is everywhere positive.

## 5. When does a reciprocal appear? [D]

Here is a model with an independently testable input condition. Normalize a source $q$ to unit sum on the 21 positions. Set $u=Pq$. Suppose four paths in each group carry shares $j_{ga}$ with $\sum_a j_{ga}=u_g$. Assume the response minimizes a sum of unit quadratic costs. Then

$$
\min_j \sum_{g,a} j_{ga}^2
=\frac14\sum_g u_g^2
=\frac1{28}+\frac14\sum_g(u_g-1/7)^2.
$$

The first equality follows by completing the square around $u_g/4$. The second uses $\sum_g u_g=1$. Every Fano-uniform source reaches the minimum. In the marked scaffold the minimizing weights are $H^\top q/4$, where $H$ is the 21-by-28 incidence table for equal labels. At the minimum each path carries $1/28$.

**Robustness.** Add a nonnegative cost for moving current between groups, with seven nodes linked in the order induced by $L$. In conductance units each node has four unit paths to ground and each adjacent link has conductance $4\lambda$. Kirchhoff balance gives $Qv=u$, $Q=4(I+\lambda L_7)$, with $L_7$ the cycle Laplacian. Total quadratic cost is $R(u)=u^\top Q^{-1}u$. Since $Q\mathbf1=4\mathbf1$, the uniform component contributes $1/28$ for every $\lambda\ge0$. The orthogonal component contributes strictly positively at finite $\lambda$. This conclusion holds for any symmetric nonnegative graph Laplacian in place of $L_7$.

A unit load concentrated at one node gives, by a diagonal cofactor,

$$
R_{\rm loc}=\frac{\lambda^3+6\lambda^2+5\lambda+1}
 {4(7\lambda^3+14\lambda^2+7\lambda+1)}.
$$

It decreases from $1/4$ to $1/28$ in the infinite-conductance limit. For example at $\lambda=1$ it is $13/116$.

### A falsifiable distinction between sources

As a separate experiment, normalize the **signed** diagonal $(1,sI_4,I_{16})$ by its trace $17+4s$ and project with $P$. This treats a mask as a source. Proof 35 treats it as a perturbation, so this is an added choice. At $s=-1$ only the grouped loads are nonnegative.

The middle mask $\{1,4,14,16\}$ reduces modulo seven to $D=\{0,1,2,4\}$. Each nonzero cyclic shift meets $D$ twice. For $h=\mathbf1_D$ this gives cyclic autocorrelation four at zero and two elsewhere. Thus the normalized load $u_s=(3\mathbf1+(s-1)h)/(17+4s)$ has cost

$$
R(u_s)=\frac1{28}
+\frac{2(1-s)^2}{(17+4s)^2}
\left(R_{\rm loc}-\frac1{28}\right).
$$

Indeed, with $A=Q^{-1}$ circulant, $h^\top A h=2 A_{00}+2\sum_j A_{0j}$ and $\sum_j A_{0j}=1/4$. Subtract the uniform part of $h$ to get $2(R_{\rm loc}-1/28)$. The code also checks the full polynomial identity by a bordered determinant.

| Source choice | Fraction of local excess above $1/28$ |
|---|---:|
| Any one uniformly loaded Singer subplane | 0 |
| TetA, $s=1$ | 0 |
| Field Origin, $s=0$ | $2/289$ |
| TetB, $s=-1$ | $8/169$ |

Squared mask entries would give a uniform TetB source. This is one way an independently specified source law can decide between the readings.

## 6. What fixes the scale? [E]

A model that **adds** the cost to the breadth $1+8(1+4^2)=137$ and **defines** common intensity as its reciprocal gives $p=28/3837$ for balanced loading. The step from a dimensionless quadratic cost to the coefficient of the electromagnetic action needs justification. The finite geometry allows two direct controls.

* Replacing all unit costs by a common multiple changes absolute response while preserving all permutations. Even if the integer 137 is held fixed, the fractional cost changes.
* Preserve the distinction between vertices, edges and faces. Give edges unit cost and vertices and faces cost two. With no intergroup links and equal group loads the result is $(3/4+4/2)/49=11/196$. This respects chamber exchange and cube symmetries of the cost assignment. A symmetry that merely permutes objects within each geometric type leaves these choices possible.

The [archived topological candidate](../../../docs/03-fundamental-constants/01-fine-structure-constant-alpha.md) has inverse $137.0357142857\ldots$ versus the reference $137.035999177$. The inverse differs by $-2.079$ ppm. Substitution into $\alpha^{21}$ changes the factor by $+43.659$ ppm at fixed other inputs. No value of $G$ was used for calibration.

**Next discriminating calculation.** Start with a specified electromagnetic source and kinetic form. Before averaging, compute its seven norm loads, the costs for the three geometric types and the coefficient of the uniform mode. Verify whether integrating out the paths adds that coefficient to the inverse coupling. Proof 35 also requires its independent matter-coupling premise $g^2/\kappa=\mathcal B(T)$.

## Reproduction

Run with Python 3.10+ and SymPy from this directory.

    python -B study.py
    python -B -m unittest -v

[26 checks](tests.txt) · [Report](verify_output.txt) · [Seven groups](fibres.csv) · [28 conjugate pairs](pairs.csv) · [21 characters](characters.csv) · [Code](study.py) · [Tests](test_study.py)

The field code uses exponent 0 for unity and -1 for the zero element. Trigrams in the CSV files are three-bit strings. The three CSV tables are regenerated by the first command. Repository references use fielddynamics/research revision 953376f, with the earlier reflection study in the neighboring working directory.
