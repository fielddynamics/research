# Electron closure and the static Hadamard response

**Stage IX · Algebraic follow-up to the four-port closure engine**<br>
[Code](hadamard_closure.py) · [32 tests](test_hadamard_closure.py) · [Run record](checks.txt) · [Diagram](electron_hadamard.pdf) · [Mass calculations](mass.csv) · [Bond controls](stress.csv)

**[Autonomous cube read](CUBE_READ.md)** · [18 tests](test_cube_read.py) · [Diagram](cube_read.pdf). A fixed extension generates six interaction orders by propagation. Seven receiver groups recover 21 invariant contrasts in three samples with a separate total.

**[The coupled oscillator and three Hadamard sweeps](OSCILLATOR_SWEEPS.md)** · [Illustrated read](oscillator_sweeps.pdf) · [21 tests](test_oscillator_sweeps.py). The other-three coupling factors into the clock return and the contact average. A proposed cyclic probe retains all 21 invariant contrasts before thresholding.

**[Conserved circulation and source normalization](CONSERVED.md)** · [29 tests](test_conserved.py). Opposite windings can drive the scalar origin. The smallest coupling that forces its population to one sixteenth is linearly unstable.

**[Reciprocal feedback and three-pass stability](FEEDBACK.md)** · [30 follow-up tests](test_reciprocal.py) isolate a growing contrast mode in a proposed nonlinear extension. Three repeated averages give bounded linear perturbations under the ring assignment. Alternative groupings and norm conservation change the result. [Figure](feedback.pdf)

**[T] The exact result.** Apply a static source to the four central TetA tiles of the archived 36-coordinate Hamiltonian in unit hopping. Its response at the four Field Origin coordinates is a normalized four-point Hadamard transform times $1/4$. The square of this transfer is $1/16$ in every input direction. The same number is the first derivative of the central return with respect to a uniform shift of the four origin coordinates.

**[E] The physical step.** The electron closure calculation needs $Gm/R^2=a_0/16$. The graph supplies a candidate dimensionless coefficient. Equating its squared static gain to the acceleration ratio requires an independently normalized coupling of the field to matter. No electron mass enters the graph calculation.

![Static matrix, frequency variation and conditional mass](electron_hadamard.png)

The original [electron-mass note](https://github.com/fielddynamics/research/blob/main/docs/03-fundamental-constants/02-electron-mass.md), [four-port settlement](../../ELECTRON_CLOSURE_SETTLEMENT.md), [engine internals](../../CLOSURE_ENGINE_INTERNALS.md) and [native Walsh read](../../NATIVE_WALSH_READ.md) describe the problem. The earlier pair record $P_{ij}=(d_i+d_j)/2$ gives $16d$ on summing equal entries and $d$ on averaging. The present calculation instead specifies a drive, uses the internal bonds, and records the response at a different set of sites. The two calculations have different observables.

## 1 · Static transfer theorem [T]

Use the lab's [Stage IX operator](../../../nuclear/shell-closure-lab/data/SOURCES.md) in geometric face order. It has eight central tiles $C=(A,B)$, 24 lateral tiles $L$ and four coordinates $O$ at the origin. The tests reconstruct all 128 signed bonds independently from the triangle vertices. The following calculation refers to the **central** tiles. They differ from the four symmetric combinations of lateral tiles in the optical read.

Write $H_{CO}=-T$ with $T=(T_A;T_B)$ stacked vertically. The actual signs are

$$
T_A=\begin{pmatrix}
1&1&1&-1\\
1&1&-1&1\\
1&-1&1&1\\
1&-1&-1&-1
\end{pmatrix},\quad
T_B=T_A\,\operatorname{diag}(1,-1,-1,-1).
$$

Hence $T_A^TT_A=T_B^TT_B=4I$, $T^TT=8I$, and $U=T_A/2$ is an orthogonal Hadamard transform. For a drive $f\in\mathbb C^4$ on A, solve $-Hx=E_A f$ with $E_A$ the coordinate injection. The five zero modes of $H$ are entirely lateral. The static solution exists, with unique central and origin components even though the lateral component is ambiguous. Use the minimum-norm solution for full-cell norm comparisons. A static particular solution requires preparation or an appropriate limiting prescription. A freely oscillating cell does not converge to it by itself.

**Eliminate the actual lateral degrees of freedom.** Write $q=(1,1,1,1,-1,-1,-1,-1)^T$. With $+$ denoting the Moore–Penrose inverse, exact rational elimination gives

$$
H_{CL}\ker H_{LL}=0,\qquad
S=H_{CC}-H_{CL}H_{LL}^{+}H_{LC}=I_8+qq^T/4 .
$$

These identities are directly checked in the [geometry tests](test_hadamard_closure.py). The origin has zero onsite block. The remaining two equations, with $x_C=y$ and $x_O=o$, are

$$-S y+T o=(f,0)^T,\qquad T^T y=0.$$

Here $(f,0)^T$ denotes the stacked chamber drive. Since $T^Tq=0$, multiplying the first equation by $T^T$ eliminates $y$. This proves

$$
\boxed{o=\frac{T_A^T}{8}f=\frac14 U^Tf,\qquad
\|o\|^2=\frac1{16}\|f\|^2.}
$$

The denominator 8 uses **both** tetrahedra in the origin constraint. The numerator uses **one** driven tetrahedron. In general, two equal sign frames with $K$ columns and $T_A^TT_A=T_B^TT_B=K I$ would give squared gain $1/(4K)$ under the same decoupling condition. This equals $1/K^2$ at $K=4$ only. It does not establish a universal pair-counting rule.

For drives on both chambers the numerator becomes $T_A^Tf_A+T_B^Tf_B$. At unit **total drive norm**, coherent common drives can reach $1/8$ and opposite common drives can give zero. Summing two masses for the two chambers would double-count a single field.

## 2 · A return measurement and a normalization check [T]

Let $\mathcal G=(-H)^+$ and let $P_O$ project onto all four origin coordinates. Exact inversion gives $\mathcal G_{OO}=I/8$. Shift the origin Hamiltonian by $\eta P_O$ and denote the static response on A by $D(\eta)=[(-H-\eta P_O)^+]_{AA}$. On the complement of the unchanged five lateral nulls, the matrix inverse update gives

$$
D(\eta)-D(0)=\mathcal G_{AO}\,\eta(I-\eta\mathcal G_{OO})^{-1}\mathcal G_{OA}
=\frac{\eta}{16(1-\eta/8)}I,\qquad \eta\ne 8.
$$

Thus $D'(0)=I/16$. For a unit drive $f$ the slope of $f^\dagger D f$ is exactly the origin's squared response. These are two views of one identity. At $\eta=8$ four additional nulls appear. Calling $\eta/8$ a physical occupancy would add a new assumption. A shift of only the temporal coordinate gives the rank-one derivative $J_4/64$, with the same eigenvalue $1/16$ on a uniform drive.

**Where 16 disappears.** The graph is a forced linear system. The output norm divided by the input drive norm is a susceptibility in squared inverse hopping units. It is not a fraction of conserved probability. For a unit drive the exact solution norms are

| Input in sign basis | A tiles | B tiles | Laterals | Origin | Total | Origin share of state |
|---|---:|---:|---:|---:|---:|---:|
| Scalar | 1/36 | 1/36 | 0 | 1/16 | 17/144 | 9/17 |
| Any one polar direction | 1/4 | 1/4 | 1 | 1/16 | 25/16 | 1/25 |

For example, changing all origin bonds to strength $w$ while holding the source fixed changes the squared gain to $1/(16w^2)$. Normalizing the source in the same units as that bond removes the scale. By contrast, internal changes obeying $T^TS(I-TT^T/8)=0$ keep the result when the static drive is solvable and eliminated nulls are uncoupled. [Controls](stress.csv) vary internal bonds, the origin strength and the chamber balance separately. Unit hopping is part of the claim.

The [phase-neutral polar read](../../FIELD_ORIGIN_GRAVITY_READ.md) is $\mathbf P(a,b)=2\operatorname{Re}(a^* b)$. It scales by $1/16$ from $U^Tf$ to $o$. For a perfectly uniform drive both polar vectors are zero. The scalar signal cannot alone demonstrate a nonzero acceleration.

## 3 · The frequency test [T]

For a central harmonic source use $(zI-H)^{-1}$, continuously extended across poles absent from this transfer. Generate the four Krylov spaces directly from the cell columns $E_A U$. In each one the program constructs $HK=KM$ and computes $E_O^TK(zI-M)^{-1}e_1$. This gives the scalar and three identical polar gains

$$s(z)=\frac{-2(z+3)}{z^3+6z^2-11z-24},\qquad
p(z)=\frac{-2(z^2+z-4)}{z^4+2z^3-19z^2-4z+32}.$$

Both start at $1/4-z/32+O(z^2)$. For real frequencies, the numerators of $16s^2-1$ and $16p^2-1$ have monic greatest common divisor $z$. Thus the common squared gain $1/16$ occurs **only at zero** in this frequency convention. At the vortex beat $z=2$ the two gains are $5/7$ and $1/5$. A common shift of the source frequency and Hamiltonian leaves the result unchanged. An independent physical reference for steady drive is required.

## 4 · Can the circulating state supply the drive? [D/E]

The earlier [eight-ring exchange](../../CLOSURE_ENGINE_INTERNALS.md) and [closure dynamics](../../../nuclear/shell-closure-lab/test-88-transition-exchange/proof-33/COMPRESSION.md) expose a selection rule. The linear winding amplitudes have zero central and origin projection. A direct linear read of the isolated vortex therefore gives no central drive.

One explicit test uses a phase-neutral **quadratic** source. Give each central face the summed squared amplitudes of the corresponding lateral ring. On the unit-norm exchange solution, $f_A=N_A(t)\mathbf1/4$ and $f_B=N_B(t)\mathbf1/4$. The populations satisfy $N_A+N_B=1$ and their difference oscillates at 2. The constant part gives $o=(1/8,0,0,0)^T$. The oscillating part is a chamber-odd scalar. It has zero transfer to the origin, including at frequency 2. This yields a constant origin signal for the particular driven solution despite moving populations.

**This control exposes the normalization problem.** The squared signal is $1/64$ per unit total ring population squared. Dividing by the squared norm of the aggregated face drive $\|\mathbf1/4\|^2=1/4$ instead gives $1/16$. The quadratic source law, its normalization and reciprocal backreaction are additional physics. The test demonstrates a possible steady read of an oscillating state, without showing that the native linear Hamiltonian generates that read.

## 5 · What follows for the electron mass [D]

The [prior closure model](../../ELECTRON_CLOSURE_SETTLEMENT.md) assumes an electromagnetic length $R=\alpha\hbar/(mc)$ and an acceleration threshold $Gm/R^2=\beta a_0$. The new candidate is $\beta=\|\mathcal G_{OA} f\|^2/\|f\|^2$ in the specified units. **Equating this response to the acceleration ratio remains a hypothesis.** Under that identification,

$$m=\left(\frac{a_0\alpha^2\hbar^2}{16Gc^2}\right)^{1/3}.$$

Using the [archived constants](../../verify_electron_closure.py) and measured $G$ gives the following sensitivity. The measured mass enters only in the comparison.

| Assumed $a_0$ in $10^{-10}$ m/s² | $mc^2$ in keV | Difference from reference |
|---:|---:|---:|
| 1.20 | 507.493 | −0.6861% |
| 1.22 | 510.297 | −0.1374% |
| 1.225 | 510.993 | −0.00115% |

The reference is 510.99895 keV. At 1.22 the result is $9.09687\times10^{-31}$ kg and $R=2.82182$ fm, an electromagnetic scale. The last row is a sensitivity example. Inverting the reference mass demands $a_0=1.2250424\times10^{-10}$ m/s², so selecting the closest row from these cases cannot validate the model. These differences do not include astrophysical uncertainties.

Using the proposed topology relation $Gm^2=\gamma\hbar c$ changes the formula to $m=\beta a_0\alpha^2\hbar/(\gamma c^3)$. The prior choices of $\gamma=(17/13)\alpha^{21}$ and its proposed loop multiplier $1+\alpha/(2\pi)$ give errors of −0.295% and −0.410% at 1.22 respectively. [All nine calculations](mass.csv) retain their input labels. The static transfer neither derives nor changes the $13,17,21$ polynomial.

## 6 · Decisive test and reproduction

**Next physical test.** Derive the conjugate source to a boundary lapse shift in the same action that generates the vortex. One must fix the coupling per unit of conserved source independently of the electron mass, then evaluate the radial response. The alternatives above predict different factors for the same graph. A successful derivation must choose the normalization and show why the resulting ratio is $Gm/(R^2a_0)$ without using a mass-inverted $a_0$. A steady mode, its stability and a physical radial energy scale are separate requirements.

Run from this directory with Python, NumPy and SymPy. Plot generation additionally uses Matplotlib. The input is the IX block in the [archived cell data](../../../nuclear/shell-closure-lab/data/cell-operators.json) or its local copy in the standalone archive.

~~~sh
python3 -B hadamard_closure.py
python3 -B -m unittest discover -v
python3 -B plot.py
~~~

[Exact output](algebra.txt) · [32-check log](checks.txt). The original [electron closure](../../verify_electron_closure.py) and [engine](../../verify_closure_engine.py) verifiers were also rerun from the repository revision 82cbad6, with 87 and 104 checks passing respectively. All counts refer to mathematical or computational checks.
