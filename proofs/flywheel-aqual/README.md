# The Hadamard Flywheel and Static AQUAL

*Unnumbered proof draft · Gravity Field Dynamics (GFD) · Field Dynamics Research*

`Hadamard` `Sierpiński-tetrahedron` `spectral-decimation` `flywheel` `AQUAL` `proof`

---

This folder holds a four-page proof ([PDF](flywheel_aqual.pdf), [LaTeX](flywheel_aqual.tex)), a [standalone Python verifier](verify_flywheel_aqual.py) with [58 exact checks](verify_output.txt), the [gasket and shell calculations](GASKETS.md) and a [nonlinear midpoint experiment](refine_energy.py) with [results](refinement.csv). The longer [Study 06](../../research/lattice/06-flywheel-aqual/) records the original flywheel calculations.

**What reaches a corner?** A tetrahedron has six edge midpoints. Give each opposite pair the same value, with the three values adding to zero. Every corner then sees zero, even while the six sites carry a nonzero pattern. Reversing the sign on the opposite member of each pair gives three independent signals. Adding those signals at each corner reproduces the four-face Hadamard map exactly, including the component that the transverse circulation alone loses.

**Why the distinction matters.** A shared field magnitude and four separately saturating fields give different answers after just one subdivision. Each construction uses the same tetrahedron and the same local AQUAL formula. Their difference is measurable in the model.

## What the proof establishes

1. **Cavity and frame.** The alternating tensor has 24 nonzero entries. Its six-site image is the entire two-dimensional space invisible at all four corners of one refined cell. On the three opposite-sign coordinates the normalized incidence map is $RW/\sqrt2=S/2$. The parity partner of the alternating operator covers two of the three directions. Adding the missing axial projector restores a length-preserving map. The measured flywheel generator preserves the two sectors separately.
2. **Stationary response.** The existing nonlinear vertex contains the gain law. Its lower collective branch sustains every positive overlap ratio and minimizes energy at fixed intensity in the balanced sector. The original upper branch requires a ratio greater than approximately 0.193405. A real polarization can minimize the same energy with no circulation.
3. **Static AQUAL.** In the local linear work model with a shared radial unit capacity, the simple flux occurs exactly when the face map preserves lengths and the cost is $-b-\log(1-b)$. This is a conditional result about the work model. The Hamiltonian alone does not identify a potential gradient, a source coupling or a physical value of $a_0$.
4. **Refinement.** Give the parent fixed values $tTp$ in a unit direction $p$ and minimize over the six midpoints. With four independent child costs, the difference between body-diagonal and axial energies divided by $t$ tends to $(\sqrt6-2)/3$. With one cost on the combined norm $s_d$, minimization recovers the parent energy at every depth.

$$
s_d^2=(3/2)^d\sum_{|\alpha|=d}|T^T y_\alpha|^2,
\qquad \min E(s_d)=E(t).
$$

At three sweeps there are 64 child terms and the squared-norm factor is $27/8$. This follows from the exact factor $2/3$ per quadratic reduction. Pooling is an additional premise. Every increasing radial cost passes the same pooled test. A physical derivation still needs to explain why the cells pool and why this particular vacancy cost applies.

## What was tested

| Fixed-boundary depth | Interior sites | Eigenvalue 6 | Eigenvalue 8 | Independent single-cavity modes at 8 |
|---|---:|---:|---:|---:|
| 1 | 6 | 3 | 2 | 2 |
| 2 | 30 | 6 | 14 | 8 |
| 3 | 126 | 18 | 62 | 32 |

The verifier builds the graphs independently from integer barycentric coordinates and computes exact nullities. The numerical experiment solves the six nonlinear midpoint equations for two directions at seven amplitudes. At $t=10^6$ the scaled gap is 0.14982884 versus the exact limit 0.14982991. The comparison uses dimensionless model inputs.

![Stationary intensities and central fractions across the two admissible branches](figures/branches.png)

## Reproduce

From this directory use Python 3 with SymPy for the standalone check. The nonlinear experiment and the optional repository comparison also require NumPy and SciPy. The latter reruns the upstream scripts and regenerates their CSV outputs. The PDF uses the same IOP preprint class as [Proof 32](../shell-reflection-obstruction/). The distribution includes the class locally.

~~~sh
python3 -B verify_flywheel_aqual.py
python3 -B refine_energy.py
python3 -B verify_flywheel_aqual.py --lab
pdflatex flywheel_aqual.tex
pdflatex flywheel_aqual.tex
~~~

The extended run adds four checks, including the original signed tensor and three Study 06 programs, for 62 checks in total. These include 408 full nonlinear states, 500 energy comparisons, 1,500 directional probes and 800 conditional response checks. There is no Lean formalization. The draft leaves numbering open while another research candidate uses the label Proof 33.

## Related

[Proof 4 · Hadamard cube](../hadamard-cube-frame/) · [Proof 27 · Collective settlement](../collective-tetrad-settlement/) · [Proof 31 · 15-site return](../hadamard-vortex-return/) · [Stage VII · 33-site flywheel](../../research/hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md) · [Nonlinear vertex](../../research/hadamard-null-cone-vortex-flywheel/vertex-research/CONSTITUTIVE_VERTEX.md) · [Lattice studies](../../research/lattice/)

The 15-site return, the 33-site Hamiltonian and the tetrahedral subdivision graph have different state spaces. The manuscript identifies specific maps between selected coordinates. It assigns no MeV scale to an eigenvalue.
