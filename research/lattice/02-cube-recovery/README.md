# What a cube projection forgets

**Lattice study 02 · Hadamard cube recovery · 13 December 2026**

A displacement says how far a pair of vertices is separated. It can forget which vertex the pair started from. For the 64 ordered pairs of a cube, this distinction leaves two independent patterns invisible even to a complete table of three-dimensional displacements. Keeping track of the starting chamber at two sites makes both patterns observable.

![Selected sites and ranks on invariant inputs](recovery.png)

### Two ways to recover the 21 contrasts and the mean

* **With all 3D displacements available**, add two differences between starting chambers on adjacent sites of the intermediate ring. A two-point Hadamard sum and difference separates the two missing patterns after the visible contribution is subtracted.
* **With just one projection**, use ten ordinary sums and split six sites into two sums apiece. The resulting 22 numbers recover the invariant input exactly. Three other sites can be dropped. This is the layout in the figure.

Both statements assume invariance under cycling the three nonzero symbols simultaneously, as defined below. A general cube-pair input has 64 degrees of freedom. Section 3 gives a reversible 64-number schedule for that case.

The [earlier study](../README.md) compared approximate landmarks in two photographs. This calculation concerns an exact lattice built from vertex pairs. A photograph supplies neither the source signs nor the 64 amplitudes. This study establishes no physical energy scale or chemical prediction.

## 1. How the three Hadamard sweeps act

Let $a,b$ be three-bit vertices. Set $w_i=2a_i+b_i$. In each of the three coordinates the four possible labels are $0,1,2,3$. In lexicographic word order use

$$
H=\frac12\begin{pmatrix}
1&1&1&1\\1&1&-1&-1\\1&-1&1&-1\\1&-1&-1&1
\end{pmatrix},\qquad W=H\otimes H\otimes H .
$$

One sweep acts on each coordinate. The three sweeps commute. The resulting real orthogonal involution has entries $W_{(a,b),(c,d)}=(-1)^{a\cdot d+b\cdot c}/8$.

### The 22 invariant coordinates

Let $R$ send each basis word to its simultaneous relabelling by the cycle $(1\,2\,3)$, fixing symbol 0. In endpoint coordinates this sends $(a,b)$ to $(a\oplus b,a)$. Endpoint reversal $J$ swaps symbols 1 and 2. Then $JRJ=R^2$, and both $R$ and $J$ commute with $W$.

There is one fixed word and 21 three-word orbits. Write $O$ for the 64 by 22 matrix of orbit indicators in lexicographic representative order. The orthogonal projection onto invariant inputs is

$$Q=(I+R+R^2)/3=O(O^TO)^{-1}O^T.$$

At prefix depth $k$ there are $1+(4^k-1)/3$ orbits. The counts $1,2,6,22$ give the detail dimensions $1,4,16$ of [Proof 26](../../../proofs/recursive-field-closure-response/README.md). The mean occupies the remaining dimension.

### The seven oriented lines of the Fano plane

For each nonzero $u$, a single orbit contains $(0,u),(u,0),(u,u)$. The other 14 orbits form seven reversal pairs. Each pair orders the three points $\{a,b,a\oplus b\}$ of a binary line in its two cyclic directions. Thus reversal splits the invariant space into 15 even and 7 odd dimensions. This is a second decomposition of the same space.

Let $E$ contain the differences of orbit indicators on those seven lines. Then $E^TE=6I$. Label each line by its nonzero binary normal $n=a\times b\bmod 2$. On the orientation differences the three sweeps act by

$$ C=E^TWE/6,\qquad C^2=I,\qquad |2C_{nm}|=(n\cdot m)\bmod 2.$$

Each orientation therefore couples to four lines with magnitude $1/2$. The three zeros are exactly the lines whose normals are orthogonal to its normal over the binary field. Reversing a convention changes signs. The zero pattern survives. The test constructs all seven normals from endpoint pairs and verifies all 49 entries from the original transform. The signed matrix $2C$ is in [results.txt](results.txt).

## 2. Why two patterns disappear

Write $A$ for the 27 sums grouped by ordinary displacement $d=b-a$. Projecting to $(u,v)=(d_x-d_z,d_y-d_z)$ gives 19 sums $P$. The triangular metric is $u^2-uv+v^2$. The four body-diagonal views stacked together have rank 27 and factor through $A$, so they carry exactly the same linear information as $A$.

### An explicit cancellation

In a single coordinate, collecting displacements after a Hadamard sweep gives the Laurent polynomials

$$
(F_0,F_1,F_2,F_3)=(1,t,t^{-1},1)H.
$$

In particular $F_1=-F_2$. Use a separate variable for each coordinate. Let $\epsilon$ be the alternating sign on permutations of $123$ and zero elsewhere. Let $m$ be 1 on words with all digits nonzero except $111,222,333$, and zero elsewhere. Define

$$S=Wm,\qquad T=W\epsilon.$$

For $T$, the displacement polynomial is a determinant with opposite columns 1 and 2. For $S$, the polynomial for all nonzero digits is the product of $F_1+F_2+F_3=F_3$ over the three coordinates. Removing $333$ cancels that product. Removing $111$ and $222$ has zero net effect because there are three factors. Hence $AS=AT=0$. Reversal preserves $S$ and negates $T$. Their squared norms are 24 and 6.

The exact ranks of $AWO$ grouped by the number of nonzero symbols in the Walsh input are shown below. The full rank is 20, so $S,T$ span the whole invariant kernel. This grouping counts active coordinates. Prefix depth is a different grading.

| Active coordinates | 0 | 1 | 2 | 3 | Total |
|:---|---:|---:|---:|---:|---:|
| Invariant dimensions | 1 | 3 | 9 | 9 | 22 |
| Surviving dimensions | 1 | 3 | 9 | 7 | 20 |

### Recovering the pair by a two-point Hadamard read

At each site let $D$ sum the contributions weighted by $(-1)^{\sum_i a_i}$, the difference of the even and odd starting chambers. For invariant $x$, solve for $x_0$ with the same $Ax$ and orthogonal to $S,T$. This is unique by the kernel calculation. Write $x-x_0=sS+tT$. At the intermediate sites $(1,2),(2,1)$ the residuals satisfy

$$
\binom{r_1}{r_2}=\left.D(x-x_0)\right|_{\rm pair}
=\begin{pmatrix}-1&-1\\-1&1\end{pmatrix}\binom{s}{t},
\qquad s=-\frac{r_1+r_2}{2},\quad t=\frac{r_2-r_1}{2}.
$$

On this ring $DS$ is constant and $DT$ alternates. Any adjacent pair works with the appropriate sign convention. The test verifies the resulting inverse on $Q$ itself. Without subtracting the visible part, other modes can produce the same two readings.

## 3. One view and the full 64-address decoder

On invariant inputs $P$ sees 10 even and 6 odd dimensions. It misses five even directions and $T$. It therefore needs at least six more independent scalar observations. The following layout attains that bound while dropping three redundant sites.

1. Omit the inner triangle $(-1,-1),(0,1),(1,0)$.
2. At $(0,0),(-1,0),(0,-1),(1,1),(1,2),(2,1)$ report separate sums for even and odd source parity.
3. Report a single total at each of the ten remaining sites.

Let $M$ be the resulting 22 rows in [schedule.csv](schedule.csv) order, phase 0. Exact elimination gives $\det(MO)=2$. Thus $O(MO)^{-1}Mx=x$ for invariant $x$. As controls, keeping total and difference at split sites gives determinant 128. Using the six corresponding sums after $W$ alongside 16 ordinary totals gives $-75$. All three choices work. This layout was selected by searching candidate arrangements.

### When the input is arbitrary

One pass confuses the unit inputs at words $000$ and $111$ even though their orbit averages differ. For a static input $x$ use three simultaneous symbol orderings and record $y_j=MR^jx$ for $j=0,1,2$. These orderings are additional operations distinct from the three coordinate sweeps of $W$. Then

$$ Qx=O(MO)^{-1}(y_0+y_1+y_2)/3.$$

Keeping the separate readings gives cumulative ranks $22,44,64$. With ordinary unsplit sites the three orderings reach only 52. Omit zero-based rows 58 and 63 of the 66 split measurements. The remaining square matrix has determinant $-2$ and recovers the entire input from exact sums. This is a change of coordinates with no compression claim.

| Readout | Determinant | Rank mod 2 | Maximum absolute inverse row sum |
|:---|---:|---:|---:|
| Selected 64 sums | $-2$ | 63 | 40 |
| Pin the origin | $-1$ | 64 | 47 |

If only the parity of each sum is retained, toggling the four base-four words $000,111,222,333$ together is invisible even with all 66 sums. Replacing row 8 of the selected schedule by a direct reading of $000$ gives an integer inverse valid modulo any integer greater than one. This assumes access to that address. The last column gives the sharp worst-case coordinate error multiplier for bounded additive error on each unscaled real reading.

### Controls and reproduction

For $T$ alone, eight of 256 source sign assignments cancel the inner ring and retain a nonzero intermediate signal. They agree with chamber parity up to global reversal on the six off-axis vertices. The axial signs are free. Other masks can recover full rank without this isolation property. The grade-one flywheel contraction also vanishes along the viewing axis.

Run `python3 recovery.py` and `python3 test_recovery.py` here with SymPy. The CSV files include the two square matrices and their inverses. In [ranks.csv](ranks.csv), “invariant” assumes $x=Qx$. “Observable” counts invariant linear functionals recoverable from arbitrary inputs, the dimension of the intersection of the read's row space with that of $O^T$.
