# Lattice 07 · From octahedral incidence to static AQUAL

**Conditional theorem and direct test of the Stage VII flywheel** · 13 December 2026

[Six-page note](hodge_chirality.pdf) · [LaTeX](hodge_chirality.tex) · [Graph and Gaussian checks](verification.txt) · [33-site checks](stage_vii.txt)

**Can a scalar potential produce the spin-one coupling?** Yes, in a particular local interaction. Weight the overlap of a corner gradient and a face circulation by the mean potential at each edge. The octahedron computes the cross product exactly. The existing collective flywheel gives a particularly useful negative control. Its core and ring currents are aligned and their overlap in this rule vanishes for every applied gradient.

## 1. What the graph supplies

Use the [preprint](../../../proofs/flywheel-aqual/README.md) order of the six midpoints and its normalized corner incidence. Let $L$ and $D$ be the oriented vertex-edge and edge-face incidences. For an affine potential $a\cdot x+c$ the diagonal edge weights are $W_{ab}=(a+b)\cdot x/2+c$. With $T=S/2$ for the four Hadamard sign rows and $F=\binom{S}{-S}/\sqrt8$, the complete eight-by-four map is

$$
J_x=D^\top W L^\top R^\top/\sqrt2=F[x]_\times T^\top.
$$

The constants drop out since $LD=0$. The symmetric operator with off-diagonal blocks $J_x$ and $J_x^\top$ acts as $i[x]_\times$ on a pair of real triplets. The remaining six port variables decouple. The two triplets have different reflection parity. Simply putting a phase difference on every bond of the old Hamiltonian is a pure gauge and leaves its spectrum unchanged.

Shift invariance selects the mixed product among uniform local quadratic products of these two edge signals with one scalar weight. The choice of this interaction class and its strength are physical assumptions. The unweighted Dirac square has zero cross block.

## 2. What the Gaussian hypothesis supplies

On all twelve real ports, minimize the Gaussian relative entropy at covariance $C=I-M$ with $0\preceq M\prec I$, plus the expected mixed work. At **every** fixed current of magnitude $b$ the least possible cost is $-b-\log(1-b)$, with $0\le b<1$. This supplies the scalar cost required by Theorem 3 of the preprint. No rank or polarization condition on $M$ is required.

Elimination subtracts $L(r)=r-\log(1+r)$ from $r^2/2$ and gives the simple flux $rx/(1+r)$ at $r=|x|$. The positive eigenmode is selected by the applied drive. No spontaneous breaking of time reversal is implied. A two-channel Gaussian observation realizes the optimal conditional covariance. The one-sided constraint is a model choice, with no derivation here from a quantum vacuum.

## 3. Why the trapped sector matters

| Unit drive, dimensionless eliminated gain | Axis | Body diagonal |
|---|---:|---:|
| Four corners | 0.306852819 | 0.306852819 |
| Six independent midpoints | 0.573272807 | 0.613705639 |

The extra input space equals $\ker R$ at eigenvalue eight of the Tetrix midpoint block. Its output lies in face Walsh grade two. The two additional singular values are $(\sqrt2 r,0)$ on an axis and $(r,r)$ on a body diagonal. At fixed reference covariance, unit coupling and bare stiffness, the original response already cancels the entire weak-field quadratic energy. Page 4 proves that any extra symmetric linear drive on or across added independent Gaussian variables then destroys local stability for at least one sign. This result allows nonlinear cavity couplings and changes of normalization.

The eigenvalue-eight multiplicity approaches half the interior dimension. Degeneracy alone does not place the band at the ground state or confine a quartic interaction to it. Likewise a directional one-step cubic scaling cannot determine a scalar fixed point for the refined energy. The cavity and refinement questions require their own dynamical hypotheses.

## 4. The direct flywheel test

The [existing stream and ring formulas](../../vortex-induced-triforce-refinement/core-flywheel/README.md) give the following contraction in the Stage VII normalization $\rho=\sqrt3/8$.

$$
j_{\rm ring}^\top D^\top W L^\top\sigma
=-\frac{3}{128}x\cdot(C_w\times C_v),\qquad
C_a=-i\bar a\times a.
$$

The published shared polarization forces $C_w\parallel C_v$ whenever both are nonzero. The verifier rebuilds all 104 bonds and evaluates the 24 outer ring bonds and 12 central bonds entering the read. A superposition of two different eigenbranches yields a nonzero mean along the third axis of 0.00119650428 in the stated model units. Both currents are axial, so this contraction reverses under a spatial reflection for a polar gradient. It cannot act alone as a reflection-invariant energy.

**Next discriminating test.** Identify an independent polar, time-odd probe on the native graph. Compute its mixed response with a ring current under a specified scalar drive. Check the sign, strength and projection onto the cavity before using that response in a macroscopic field law. The source identification, Gaussian statistics and $a_0$ remain open.

## Reproduction

From this directory run the following commands with Python, SymPy and NumPy. The recorded run used Python 3.12.14, SymPy 1.14 and NumPy 2.3.5. No network or external data is needed.

```sh
python verify_hodge.py
python verify_stage_vii.py
pdflatex -halt-on-error hodge_chirality.tex
pdflatex -halt-on-error hodge_chirality.tex
```

- [verify_hodge.py](verify_hodge.py) checks 48 symbolic identities, 48 signed axis permutations, 256 dense Gaussian cases and 64 enlarged-space controls.
- [verify_stage_vii.py](verify_stage_vii.py) checks the Hamiltonian reduction, two eigenbranches and the current contraction exactly. It also tests 128 shared and 128 general polarizations and a two-frequency orbit at 64 phases. It imports the local graph builder.

## Lineage

- [Stage IV, Hodge–Dirac incidences](../../hadamard-null-cone-vortex-flywheel/archive/stages-I-VI/CORE_HARDENING.md) · [Stage VII, Hamiltonian and modes](../../hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md) · [Stage VIII, axial receiver](../../hadamard-null-cone-vortex-flywheel/OPEN_THROAT.md)
- [Lattice 06](../06-flywheel-aqual/README.md) · [Flywheel preprint and Supplement A](../../../proofs/flywheel-aqual/README.md) · [Static field read](../../hadamard-null-cone-vortex-flywheel/FIELD_ORIGIN_GRAVITY_READ.md)
