# What the cube can tell us about AQUAL and MeV

**Lattice study 03 · 13 December 2026 · Research result**

There are two distinct questions. Can a Hadamard cube carry the angular geometry required by AQUAL? Yes, through the f shell with an explicit choice of weights. Does a binding term built from that geometry predict nuclear energies more accurately? The tested term slightly increased the average error.

![Cube directions and the two AQUAL crossings](bridge.png)

### The strongest prediction within the model

On a sphere of fixed radius consider the second-order response to a tetrahedral drive. The d angular levels form a doublet and a triplet. The f levels form one singlet and two triplets. If the d levels coincide and the sixth harmonic remains, the f levels are still separated. Measured relative to the cyclic triplet, their two nonzero shifts have ratio **3 to 2**.

With inner radius 1, outer radius 8 and observation radius 2, the existing AQUAL solver gives a zero of the d difference at inner share **0.484319** on the drained branch and **0.397170** on the bound branch. This is a prediction about the angular potential at one radius. Spectroscopic energies require radial integrals, a coupling, and a drive amplitude.

### What changed for nuclear binding

The new geometry can break a previously identified degeneracy. Its coefficient learned from other elements is too small and has the wrong sign for the silicon–sulfur gap. Mean absolute error over 1,732 three-neighbor forecasts rose from 0.311398 to 0.311918 MeV. Retain the shell-sharing benchmark.

The calculations use [Study 02](../02-cube-recovery/README.md), [Proof 29](../../../proofs/aqual-angular-geometry/README.md), the [AQUAL boundary solver](../../aqual/tetrahedral-mode-conversion/README.md), and the [Proof 32](../../../proofs/shell-reflection-obstruction/README.md) benchmark. The proposed physical identification of the coordinates remains open.

## 1. What becomes of the two hidden modes?

Use the normalized three-sweep transform $W=H^{\otimes 3}$ from Study 02. Denote by $m$ the indicator of nonconstant words with three nonzero digits, and by $\epsilon$ the alternating sign on permutations of 123, zero elsewhere. The two invariant vectors invisible to the full table of displacement sums are $S=Wm$ and $T=W\epsilon$.

### Map the three contrast axes into geometry

As a model assumption, identify each nonzero Walsh index with a Cartesian component. This gives a real tensor with three indices. Average over the 12 proper tetrahedral rotations acting on all three indices. The even sign flips force the multiplicities of the three components to have the same parity, hence each appears once. Cyclic rotations leave two orbits among the six permutations. Their sum and difference give the two invariant tensors $|\epsilon|$ and $\epsilon$.

Write $Y=W|\epsilon|$. In the original coordinates this averaging sends $S$ to $Y$ and fixes $T$. Contracting with three copies of a unit vector $n=(x,y,z)$ gives

$$
|\epsilon|(n,n,n)=6xyz,\qquad \epsilon(n,n,n)=0,\qquad
\epsilon(u,v,w)=u\cdot(v\times w).
$$

Thus the symmetric channel gives precisely the scalar drive of Proof 29. The alternating channel requires distinct directions or another indexed observable. Directly contracting the original $m$ gives $(x+y+z)^3-x^3-y^3-z^3$, so the tetrahedral averaging step is essential.

### How much of this channel can displacements lose?

With $P_v=vv^T/(v^Tv)$, the hidden projector is $P_S+P_T$. Orthogonality of $W$ gives

$$
S^TS=24,\qquad Y^TY=T^TT=6,\qquad S^TY=6,\qquad T^TY=0 .
$$

Consequently $(P_S+P_T)Y=S/4$. Exactly **one quarter of the squared norm of Y** is hidden from the displacement table. This is a geometric norm fraction. It does not measure a fraction of nuclear energy. Two inputs that differ by $S$ have identical displacement totals but different $Y$ coefficients. The center source-parity difference of Study 02 returns 6 on $S$ and 0 on $T$. Once the visible part of an invariant input has been subtracted, that one extra measurement suffices for the scalar coefficient.

### Two distinct uses of the same cube

The tensor contraction above uses the three Walsh indices. The next construction instead uses the physical directions of endpoint differences. Its columns are constant within each displacement bin, hence orthogonal to both $S$ and $T$. Direction samples alone cannot supply their amplitudes. A mechanism mapping an inventory to the boundary drive must retain extra information.

## 2. An exact 64-row representation through the f shell

The 64 ordered endpoint pairs give eight zero displacements and 56 directed nonzero pairs. Normalize each nonzero displacement. Group the resulting directions by the number of nonzero coordinates.

| Group | Directions | Pairs per direction | Weight per direction |
|:---|---:|---:|---:|
| Axes | 6 | 4 | $1/21$ |
| Face diagonals | 12 | 2 | $4/105$ |
| Body diagonals | 8 | 1 | $9/280$ |

The normalized directions and weights reproduce the classical **26-point Lebedev quadrature**. The weights follow by requiring the spherical means of $1,x^4,x^6$ to be $1,1/5,1/7$. They differ from counting every ordered pair equally. Reflections cancel all monomials with any odd exponent. The verifier checks all remaining moments through degree seven.

For each normalized real harmonic $h_j$ through degree three, define the row for pair $a,b$ by

$$
L_{ab,j}=\sqrt{w_d/c_d}\ h_j(d/|d|),\quad d=b-a\ne0,
$$

where $c_d$ is the multiplicity and $w_d$ the directional weight. Set the eight zero rows to zero. Products of two such harmonics have degree at most six. Therefore $L^TL=I_{16}$ and $(WL)^T(WL)=I_{16}$. In particular the p and axial f columns are exactly orthogonal without an orthogonalization convention.

### A necessary correction for calculating shifts

For the quadratic response to $xyz$, use $U=c_0+c_4H_4+c_6H_6$ on the unit sphere, with

$$H_4=x^4+y^4+z^4-3/5,\qquad H_6=x^2y^2z^2+H_4/22-1/105.$$

Write $a,b,c$ for the mean field on axes, face diagonals and body diagonals at the **same physical radius**. Evaluating the three polynomials and inverting gives

$$
\begin{pmatrix}c_0\\c_4\\c_6\end{pmatrix}=
\begin{pmatrix}
2/7&16/35&9/35\\
35/22&-4/11&-27/22\\
9&-36&27
\end{pmatrix}
\begin{pmatrix}a\\b\\c\end{pmatrix}.
$$

First recover these coefficients, then apply the exact angular matrices. Direct multiplication of samples can require moments of degree twelve. For example the continuous $p_x$ to axial $f_x$ matrix element of $H_6$ vanishes, while the sampled product gives $\sqrt{21}/2079$. The three-mean reconstruction assumes the stated response space. An omitted degree-eight field $\sum_i P_8(n_i)$ would inject $405/256$ into the inferred $c_4$.

## 3. A relation between the d and f angular responses

In the five groups below, the angular shift is $c_0+\alpha c_4+\beta c_6$. The coefficients follow from integrating each harmonic against the squared, normalized orbital shape. The tests also compute the off-diagonal entries.

| Group | Example shape on unit sphere | $\alpha$ | $\beta$ |
|:---|:---|---:|---:|
| d doublet | $3z^2-1$ | $4/35$ | 0 |
| d triplet | $xy$ | $-8/105$ | 0 |
| f singlet | $xyz$ | $-8/55$ | $160/33033$ |
| f axial triplet | $x(5x^2-3)$ | $4/55$ | $200/99099$ |
| f cyclic triplet | $x(y^2-z^2)$ | $-4/165$ | $-40/11011$ |

Let $D$ be the d doublet minus triplet, and $F_s,F_a$ the f singlet and axial triplet each minus the cyclic triplet. Elimination gives two useful identities.

$$D=\frac{4}{21}c_4=\frac{70a-16b-54c}{231},\qquad
\boxed{10F_s-15F_a+14D=0}.$$

For the displayed phases, the normalized p to axial f off-diagonal matrix element is $8\sqrt{21}\,c_4/315=(2\sqrt{21}/15)D$. It vanishes with $D$. If $c_6\ne0$ there, $F_s/F_a=3/2$ exactly. This angular identity is a consequence of cubic symmetry and the restricted harmonic content. Other fields in that same space obey it too. The locations of the zeros depend on the field law.

### Testing the constitutive law

Use the existing annulus solver with $x(1-\mu)^{1+b}=\mu$ for dimensionless background field magnitude $x$, $b=0,1$. Normalize $S$ to unit Euclidean norm before tetrahedral projection. The imposed first-order trace is then $(6/\sqrt{24})xyz$, so the quadratic field is $3/2$ times the repository's unit-$xyz$ result. This normalization is a convention.

| Branch | Inner share at a zero of $D$ | $F_s$ | $F_a$ |
|:---|---:|---:|---:|
| Drained | 0.484318545 | 0.000495163 | 0.000330108 |
| Bound | 0.397170270 | 0.000332593 | 0.000221729 |

The values refer to the potential at radius 2, in dimensionless second-order units. The root search used $[0.35,0.50]$ and two solver tolerances. The maximum movement of a root was below $5\times10^{-10}$. No uniqueness claim is made. Boundary flux and interior potential are distinct. Physical d and f shells can have different radial weights, so a common fixed-radius identity need not survive integration.

## 4. Does the geometry help predict nuclear binding?

Use $K=P_Y+P_T$ as the equal-weight projector onto both proper tetrahedral invariants. Assign the pair slots of [Test 86](../../nuclear/shell-closure-lab/test-86-three-neighbor/README.md) to the cube in the existing order. The energy ansatz and the use of both invariants are additional hypotheses. The scalar AQUAL equation does not prescribe this nuclear interaction.

For prefix indicators $b_p,b_q$ of occupied proton and neutron pair slots, let $L_K$ be $K$ with its diagonal set to zero. Compare the bilinear term $b_p^TKb_q$ with the [Test 93](../../nuclear/shell-closure-lab/test-93-occupied-background/README.md) term

$$C(p,q)=\tfrac12(b_p\odot b_q)^T L_K(b_p+b_q).$$

At $p=q=i+1$, the backward mixed difference reads $K_{ii}$ for the bilinear term and $\sum_{j<i}K_{ij}$ for the occupied term. Each of $S,T,Y$ has zero sum on every aligned four-word block because its last Walsh symbol is nonzero. For a slot ending a block, the latter difference is therefore exactly $-K_{ii}$. At oxygen-16 this gives $-1/96$ for the combined projector and zero for $T$ alone. This concerns the four-corner binding difference, separate from the four-helium threshold.

### The two-shell obstruction

In order Ne–Ca, Mg–Ar, Si–S, Ti–Ni and Cr–Fe, the occupied projector gives the five pair differences $u=(1,1,3,1,-5)/96$. Test 93's obstruction vector $w=(-1,-2,4,2,1)$ has $w^Tu=1/16$. Thus this term adds a direction missing from the earlier 14-column model. Matching the observed weighted residual of 4.718334 MeV by that direction alone would require a slope of 75.4933 MeV. That number uses the answers and never enters a forecast.

In the held-out silicon–sulfur fold the learned slope was $-0.091069$ MeV. Its effect on the required $+2.099223$ MeV separation is $-0.002846$ MeV. The new degree of freedom is real. The fitted scale fails this test.

### Same-input forecast comparison

| Sample | Cases | Shell MAE | Plus occupied projector |
|:---|---:|---:|---:|
| Step two | 1,732 | 0.311398 | 0.311918 |
| Step two through A = 192 | 1,410 | 0.343689 | 0.344055 |
| All stencils | 1,957 | 0.403327 | 0.403848 |
| AME2016 to AME2020 | 46 | 0.433718 | 0.433933 |

All errors are in MeV. Each forecast uses three measured neighbors. Use the archived excluded proton bands and training-only absolute loss fits. The transfer check uses 1,915 earlier squares. All 11 extensions lost on the primary sample. The 23 equal-count cases improved from 0.9081 to 0.9042 MeV with the primary projector, a small subgroup result. These retrospective comparisons share input masses.

See [PLAN.md](PLAN.md), [run instructions](RUN.md), [scores](scores.csv), [signed errors](errors.csv) and [fit coefficients](fits.csv).
