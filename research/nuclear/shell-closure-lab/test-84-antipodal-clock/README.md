# Test 84 · The antipodal Hadamard clock

[Four-page proof and results](GFD-84.pdf) · [LaTeX](report.tex) · [Task](TASK.md) · [Graph](clock.py) · [Mass calculations](mass.py) · [Verifier](verify.py) · [Results](results.json) · [Log](verification.txt)

## Hypothesis and finding

Can identical chambers make the signed Hadamard read without three designed origin links? **Yes, for one shared input.** Write a four-vector on TetA and its negative on the antipodal corners of TetB, each normalized by $1/\sqrt2$. The mean then stays on the corners while the three differences exchange with the octahedron. The common origin and octahedral edge parameters drop out. Loading two independent inputs still encounters [Proof 31's obstruction](../../../../proofs/hadamard-vortex-return/).

This combines the uniform component with the [core exchange](../../../hadamard-null-cone-vortex-flywheel/closure-audit/core-exchange/) on [Proof 16's graph](../../../../proofs/vortices-of-the-stellated-octahedron/). The sign convention follows [Proof 4](../../../../proofs/hadamard-cube-frame/). We assume empty initial core, mirrored links, uniform site energies within each family and equal corner energies. The preparation and the relative phase reference matter.

## What the equations fix

At axial resonance the first return takes $\tau=\pi\hbar/(2|g|)$ for common corner link $g$. If the two bright levels can be resolved independently, their splitting must obey $\Delta E\,\tau=2\pi\hbar$. Page 2 classifies every detuned return. A global rescaling of energies and inverse rescaling of time preserve the read.

Page 3 gives a fixed 156-site implementation with four cells of 39 sites. **This is a proposed extension.** The 15-site result itself needs no such extension. The assumptions selecting the relative link strengths are the middle subspace from [Test 83](../test-83-unified-response/), fastest reversal at fixed total squared coupling, the original incidence signs and equivariance under all permutations of the three lateral labels. Taking a minimum time is a design choice. The angular weights come from recursive subdivision and solid-angle integration. No isotope measurements enter the graph.

With resonant links the compressed trace on the 21 invariant contrasts of [Proof 12](../../../../proofs/g-null-rotation/) is $17+4\cos(2gt/\hbar)$. At the midpoint the four reversing channels are in the core. The full graph is unitary. The compressed midpoint is a projector. The [collective optical normalization](../../../hadamard-null-cone-vortex-flywheel/G_CLOSURE_DERIVATION.md) needs further physical assumptions. This evolution gives no universal attenuation, null shear or Newton constant.

## Two checks against binding data

1. For a mean-referenced four-slot matrix with a fixed direction, the fourth difference of its averaged principal minors is exactly zero because it is $\det(I-U)$. This also holds for complex amplitudes before taking real parts. The oxygen sequence gives **−15.21336635 MeV**. This is a different statistic from the −112.83 keV sum of third differences in Test 83. It tests a fixed matrix at all occupancies with at most cubic background. Across Test 83's 516 overlapping windows, 388 fourth differences exceed three times the conservative standard-deviation bound. We recompute the differences from [AME2020](../data/SOURCES.md) with decimal arithmetic and sum the absolute stencil weights times the marginal uncertainties. Neither independence nor model uncertainty is inferred.
2. Empty-core loading fixes mean energy. The variance and all fixed quadratic spectral reads depend only on middle power for unit inputs. We tested [Test 82's](../test-82-native-grade-echo/) pair prefixes with equal and angular weights. With $p=Z/2,q=N/2$, use the first $p\bmod64$ and $q\bmod64$ leaves in lexicographic order. A filled leaf contributes unit integrated inventory, hence amplitude $1/\sqrt{w}$ in the weighted coordinates. Add or subtract the two inventories, project onto rotation-invariant contrasts, normalize and measure middle power. Zero contrast gives zero power. This convention is a model choice. A count-dependent coefficient, other preparations and general interactions fall outside this check.

Use the [Test 13](../test-13-mixed-asymmetry/) six-point stencil and its archived baseline, transfer flags and sharing comparator. We minimize absolute error over one free coefficient per feature by checking all breakpoints. The more permissive joint model allows all four coefficients simultaneously. Linear programming gives matching primal and dual objectives to numerical precision. The resulting minima are optimistic in-sample bounds on this specific family. These are previously examined, overlapping mass differences.

| Mean absolute error in MeV | Baseline | Best four coefficients | Earlier sharing rule |
|---|---:|---:|---:|
| 357 transfer cases | 0.23323 | 0.23254 | 0.21925 |
| 303 matched cases | 0.22462 | 0.22274 | 0.21343 |

**Conclusion.** An exact relative clock is possible. The scale and the preparation need independent physics. Even choosing the energy coefficients after seeing the data fails to beat the earlier sharing rule. A useful next measurement would independently resolve a splitting and a return time for the same oscillating pair. A binding model needs an interaction that can change the prepared energy or the measured observable.

## Reproduce

Run from this directory with Python 3, NumPy, SciPy and SymPy. The script reads the neighboring lab directories for the data files and writes results.json. The log contains 120 checks. Last digits of floating-point residuals can vary.

~~~sh
OPENBLAS_NUM_THREADS=1 python -B verify.py > verification.txt
pdflatex -jobname=GFD-84 report.tex
pdflatex -jobname=GFD-84 report.tex
~~~

The repository supplies the input files in data, test-13-mixed-asymmetry and test-83-unified-response. The portable archive also includes those inputs. The proofs use algebra, symbolic verification and numerical controls. There is no Lean formalization for this study.
