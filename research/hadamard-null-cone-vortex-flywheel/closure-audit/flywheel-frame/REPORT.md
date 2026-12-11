# The stellated octahedron in the flywheel currents

The mathematical creation claim has two parts. The Stage VII evolution generates actual circulation in the central bonds from an initially empty core. Proofs 24–25 also reconstruct the regular stellated octahedron intrinsically from the flywheel's cycle and read algebra. The chosen graph supplies the incidence for those results. The geometry that follows from that incidence and the dynamical origin of the incidence are distinct questions.

## Reconstruction from the currents

I prepared three orthogonal chirality probes in the original 33-coordinate flywheel, with the same amplitude evolution and an initially empty core. I computed the mean current of each of the eight outer rings directly from the three bond currents in that ring. After acquisition, the reconstruction uses only the resulting current matrix, together with the known orthogonality and equal strength of the probes.

The flywheel formula gives a read matrix \(J_{ia}=g(t)s_i\cdot n_a\), where \(n_a\) are the three orthonormal probe axes, \(s_i\) are the four tetrahedral directions for one chamber, and \(g(t)\) is the common winding gain. Thus \(JJ^\mathsf T=g(t)^2G\) with \(G=4I-\mathbf1\mathbf1^\mathsf T\). Normalizing the common diagonal to three recovers \(G\) and removes the time-dependent gain. The other four rings return the inverted copy. The six pair midpoints \((s_i+s_j)/2\) have unit norm. Complementary pairs are opposite, and distinct pairs sharing one label are orthogonal. Those six midpoints form the octahedral core. The eight vertices \(\pm s_i\) give the two stellating tetrahedra.

The Python calculation recovers the normalized Gram to \(1.2\times10^{-14}\) across six times, and independently measures zero core angular current initially followed by nonzero current at every sampled positive time. The all-positive-time statement for the specified witness comes from the exact irrational frequency-ratio argument in the original flywheel proof. Thus the same geometry is recoverable from circulation records before and after core activation.

[Proof 24, from the collective flywheel](https://github.com/fielddynamics/research/tree/main/proofs/flywheel-tetrad-geometry) · [Proof 25, intrinsic solids](https://github.com/fielddynamics/research/blob/main/proofs/tetrad-flywheel-convergence/README.md#theorem-4--intrinsic-reconstruction-of-the-dual-tetrahedra) · [Initial empty-core evolution](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md#3-t-an-explicit-all-bond-nonzero-witness)

## What the same flywheel can settle on its own

The repository gives a nonlinear registered Field Origin candidate that keeps the amplitude variables and replaces a fixed cross-chamber hopping with an overlap-dependent gain. I allowed the two chambers to have independent initial chirality axes and tested the exact invariant collective sector of that candidate. The six multiplicity and chamber coefficients form the rows of an array \(X\) with three spatial columns. The 33-coordinate operators act on the row index in the same way for each spatial direction. I verified the separate local and registered cross operators by exact rational matrix multiplication on all three axes. With the multiplicity metric made orthonormal, the nonlinear evolution therefore has the form

\[
i\dot X=M(X)X,\qquad M(X)^\dagger=M(X),\qquad
\frac{d}{dt}(X^\dagger X)=0.
\]

This gives an exact limit on settling initially misaligned circular states. Let \(N_A,N_B\) be the initial occupations, let \(N=N_A+N_B\), and let \(\theta\) be the angle between their chirality axes. The magnitude of the complex circular-polarization overlap is \((1+\cos\theta)/2\). The smaller nonzero eigenvalue of the conserved spatial Gram is

\[
\lambda_- = \tfrac12\left[N-\sqrt{(N_A-N_B)^2+4N_AN_B\left(\frac{1+\cos\theta}{2}\right)^2}\right].
\]

By the best rank-one approximation theorem, \(\lambda_-\) is the least occupation outside a best single collective spatial orientation, even allowing that best orientation to vary in time. If the two initial occupations are equal, the fraction is \((1-\cos\theta)/4\). This gives 12.5% at \(60^\circ\), 25% at \(90^\circ\), and 50% at \(180^\circ\). Full nonlinear Stage VII integrations in the candidate vertex model preserved the predicted spatial Gram to approximately \(1.2\times10^{-11}\).

The flywheel supplies a common tetrahedral **metric shape** through its circulation algebra. A choice of how two independent phase records become registered relative to one another is an additional dynamical requirement. Within the tested closed vertex sector, the entire spatial Gram is conserved and arbitrary initial relative orientations cannot settle to one common orientation. A physical junction or environment selecting registration must act beyond the tested common left action, or provide the registration conditions before settlement. This gives a test at the actual Field Origin vertex alongside the earlier surface calculations.

[Registered nonlinear vertex candidate](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/vertex-research/CONSTITUTIVE_VERTEX.md) · [Relative read-frame registration](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/vertex-research/REGISTERED_SPECTRAL_VERTEX.md)

## Reproduce

Run `python check_frame.py` from this directory with NumPy, SciPy and SymPy installed. The original Stage VII source is a sibling file in the bundle. The script writes `results.json` and verifies the two independent calculations above. No live repository changes were made.
