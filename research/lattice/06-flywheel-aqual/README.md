# The Hadamard flywheel and static AQUAL

**Proof edition.** [Five-page preprint](../../../proofs/flywheel-aqual/flywheel_aqual.pdf) · [Supplement A](../../../proofs/flywheel-aqual/supplementary/sierpinski_axial_reconstruction.pdf) · [Proof and checks](../../../proofs/flywheel-aqual/). The proof edition adds the octahedral incidence identity and compares independent and collective costs under refinement. The original longer study remains below.

**Lattice Study 06 · Conditional proof · 13 December 2026**

[Eight-page proof](flywheel.pdf) · [LaTeX source](flywheel.tex) · [Exact checks](tests.txt) · [Stationary states](branches.csv) · [Current probes](check.csv) · [Outer vortex bound and cubic derivation](current-probe.md)

Can an actual flywheel state carry the simple AQUAL flux at every strength? **Yes, with an explicit choice of how to read the state.** Does the isolated graph impose the gravitational field equation? That still requires a physical coupling between cells and a work law. This distinction affects which experiment to run.

![Required norm and core fraction of the two branches](branches.png)

## 1. A second stationary branch changes the answer

Use the existing [33-site graph](../../hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md) and its [nonlinear constitutive vertex](../../hadamard-null-cone-vortex-flywheel/vertex-research/CONSTITUTIVE_VERTEX.md) at parameter $t=1$. Set the registered overlap $U=\psi^\dagger V\psi/2>0$, $\chi=59/308$ and $r=U/\chi$. The gain $g=2r/(1+r)$ is built into this vertex. The nontrivial question is whether eigenstates of $H_0+gV$ actually have the overlap used to compute their own gain.

If $\ell_k(g)$ is an ordered eigenvalue of the balanced three-component reduction, the required squared norm is $N=2\chi r/\ell'_k(g)$. The derivative must be positive. The exact resultant and Sturm calculation in the paper gives the following ranges.

| Branch in the balanced sector | Range of positive $r$ | Core fraction at $r=1$ | Squared norm at $r=1$ |
|---|---|---:|---:|
| Lower | All | 86.773% | 0.526818 |
| Middle | None | — | — |
| Upper, containing the original witness | Above 0.193404574259… | 2.597% | 1 |

**At the same half-response, the two states put very different fractions of their intensity in the core.** This is a way to distinguish the states using more than the response curve. Scaling the original eigenvector alone moves it out of the stationary triplet for every other positive ratio.

At fixed intensity the lower family minimizes the nonlinear energy within the balanced collective sector. Its eigenvalue is concave in the gain and the interaction is convex in the overlap. These facts give a unique overlap for each intensity and a global energy inequality within that sector. Other graph modes exist. Intensity is conserved on a closed trajectory. A family indexed by intensity is not a mechanism for changing it.

## 2. What the rings contribute

Take $T=S/2$ with rows of $S$ the sign triples of positive product. The [collective coordinates](../../vortex-induced-triforce-refinement/collective-engine/closed-algebra/README.md) give circulation $C=-i\bar z\times z$ for unit complex polarization $z$. For a nonzero circulation let $n=C/|C|$. The positive-chamber ring means $j$ give $n=S^Tj/|S^Tj|$. Every unit $n$ is attainable by circular preparation. The conditional input is $x=rn$ and the output is $(g/2)x$. In these coordinates the output is exactly the simple AQUAL flux. This assigns the overlap and direction a meaning. It does not derive $x=\nabla\Phi/a_0$.

The measured central current $J$ at core intensity $N_c$ gives a transverse quarter turn. The outer means supply the missing axial projector.

$$
A=\frac{-2J}{gN_c|C|},\qquad Q=\frac{jj^T}{j^T j},\qquad
B=(A+Q)T=T([n]_\times+nn^T),\qquad B^TB=I_3 .
$$

This is the unique orientation-preserving isometry agreeing with the normalized current on the transverse plane. Page 5 gives a continuous frame transport that also works through an empty core. Both constructions are choices of measurement. A purely real polarization can have the same energy and give zero circulation. The [orientation study](../../gfd-geometric-algebra/studies/collective-flywheel-and-recruitment/14-eightfold-flywheel-energy-and-orientation-invariants.md) explains why the isolated evolution cannot generally choose the desired axis.

## 3. What is necessary for the field equation

For a prescribed linear map $B$ to zero-sum face coordinates, minimize $|x|^2/2-q\cdot Bx+W(|q|)$ over one shared unit ball. With the regularity and endpoint assumptions on page 6, the reduced flux equals $\mu(|x|)x$ at every $x$ **if and only if** $B^TB=I$ and $W(b)=-b-\log(1-b)$. Necessity follows by taking the large-drive limit along every direction, then inverting the response. The work term and unit capacity come from [Proof 27](../../../proofs/collective-tetrad-settlement/PROOF.md). Varying the [AQUAL energy](../../../proofs/aqual-energy-functional/README.md) gives the static equation.

The frame cancels from the scalar energy. Its handedness therefore needs an independent measurement. The graph's positive nonlinear interaction and the negative correction to gravitational energy have different signs. Equating them directly would miss the work term.

## 4. What the earlier lattice studies establish

- [01](../README.md) and [02](../02-cube-recovery/README.md) distinguish projected geometry from recovery of the 21 contrasts and mean. A photograph cannot fix an energy law.
- [03](../03-aqual-mev/README.md) tests angular splittings and real nuclear data. The proposed tetrahedral extra term slightly increased the 1,732-case mean absolute error. This proof supplies no conversion to MeV.
- [04](../04-shell-algebra/README.md) gives the Walsh shell algebra. The aligned central current is exactly $J_8=-gN_cT_1$ for positive body-diagonal circular polarization. Only that generator has been identified by this measurement.
- [05](../05-aqual-contours/README.md) uses the projected cubic $Y(n\times p)$, where $Y(p)=p_xp_yp_z$. The completed frame gives $Y(R_n(\pi/2)p)$. Both give the same equatorial trace, while at $p=n=(1,1,1)/\sqrt3$ they give zero and $1/(3\sqrt3)$. A polar measurement can discriminate them.

## 5. Verification and a falsifiable next test

Run from this folder in the repository or the fully extracted archive, using Python 3 with NumPy, SciPy and SymPy. Keep assertions enabled. The optional figure and paper builds require Matplotlib and pdfLaTeX respectively.

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B verify_branch.py
python3 -B verify_currents.py
python3 -B verify_response.py
python3 -B plot_branch.py
pdflatex -halt-on-error flywheel.tex
pdflatex -halt-on-error flywheel.tex
~~~

The scripts import the original [graph](../../hadamard-null-cone-vortex-flywheel/closure-audit/stage_vii.py) and [signed tensor](../ring.py). They certify the finite identities and compare with 408 full nonlinear stationary states, 500 energy comparisons, 1,500 active-core probe directions and 800 conditional response checks. The real-polarization control gives the same lower energy with zero ring current. The calculations are mathematical tests of a specified model.

**Next experiment.** Drive three independent spatial directions through a separately specified intercell interaction. Measure the response before applying the vacancy formula. The correction susceptibility should have two eigenvalues $1/(1+r)$ and one $1/(1+r)^2$, with the latter parallel to the drive. At $r=1$ this requires $(1/2,1/2,1/4)$. Test the axial response and the sign of the work at the same time. Passing a scalar gain test alone cannot establish the mechanism.
