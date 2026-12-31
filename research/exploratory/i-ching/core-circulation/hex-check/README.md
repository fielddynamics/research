# The six trigrams and the octahedral core

**Result.** The two additional coordinates of Study 31 are exactly the m = 2 and 4 Fourier subspace of the projected octahedral hexagon. They can carry strong currents around cycles while giving zero total axial current moment. In this engine the m = 1 and 5 imbalance measures that moment. The opposite-hexagram operation gives a balanced source for both.

![Cycle and axial current](hexagon.png)

## Geometry and convention

Read the displayed digits bottom to top, so the top line is the least significant bit. Use the proposed odd Tet A and even Tet B names as labels. The Study 31 A and B registers each have all 64 coordinates, including both parities.

| Index | Trigram | Label | Projected axis |
|---:|---|---|---|
| 0 | Thunder | 100 | +x |
| 1 | Lake | 110 | −z |
| 2 | Water | 010 | +y |
| 3 | Wind | 011 | −x |
| 4 | Mountain | 001 | +z |
| 5 | Fire | 101 | −y |

For the projection P perpendicular to (1,1,1), a cube point 2b−1 projects to twice the corresponding projected unit axis. The Petrie path is skew in 3D. The planar section through the origin instead intersects its edge midpoints. Each perimeter step flips one bit. Each diameter complements all three. The coordinate cycle in the engine moves two slots backwards. This direction convention exchanges the two signs of a mode label if reversed. The grade sign alternates and anticommutes with the shift. The product of grade sign and coordinate cycle is a different order-six operator from a one-slot permutation.

The oriented tetrahedral boundary has rank three and kernel spanned by the all-ones vector. With equal spatial coefficients the residual is exactly (c₀−c) times the oriented TIME triangle. This is an edge-chain identity. A measured Hamiltonian current also needs amplitudes, relative phases and a bond law. The rank-one and rank-two trigram pairs give 21 and 42 nonzero labels, hence 7 and 14 projective orbits respectively. Their real-space support does not follow from this counting. Pairing upper and lower trigrams also differs from labeling a line by its initial and changing states. The proposed geometry is a consistent modern representation. Historical intent would require independent evidence.

## Three operators that need to be distinguished

**The abstract ring.** Let L advance a basis ket by one slot. With positive-exponent Fourier coefficients the proposed spectrum follows from t(exp(−iα)L + exp(iα)L†) + dL³. The m = 2 versus 4 difference is −2√3 t sin α. A spectral splitting alone gives no population imbalance. The diameter term is Hermitian and internally conserves the six-port norm. There is no TIME coordinate to receive a drain in this matrix.

**The projected Clifford curl.** In the oriented frame (x,xy,y,yz,z,zx) with equal momentum components of unit magnitude and positive sign, the six-port block is (L−L†) diag(−1,+1,−1,+1,−1,+1). The product of its six link signs is −1. A change of basis phases can distribute that π phase around the ring. The spectrum is ±√3 twice each plus two zeros. The original matrix is real, so this sign does not select a handedness. At unequal momentum components the three edge weights generally differ. Restoring the scalar and pseudoscalar also restores the longitudinal couplings. The final zx blade has the opposite sign to the ordered xz gate. Transforming the basis requires transforming the quartic coefficients as well.

**The implemented corner core.** The Study 31 six-axis block is

\[
 K=I-\tfrac12(L+L^{-1}+L^2+L^{-2}).
\]

The second-neighbor bonds are the two triangles. No diameter hopping is present in K. Its eigenvalues in order m = 0 through 5 are (−1,1,2,1,2,1). The projector Q orthogonal to the 3+1 read equals the sum of the m = 2 and m = 4 projectors. This equality says exactly what the old four-coordinate read discarded.

## Signed current on all twelve bonds

For unit axis vectors rⱼ in the order above, let qⱼ be the corresponding core amplitude. Study 31 uses J(j,k) = Im(conj(qⱼ) qₖ) on a core bond. For step s = 1,2 let Jₛ be the sum over six forward bonds. For the normalized Fourier amplitudes aₘ,

\[
 J_s=\sum_m |a_m|^2\sin(\pi m s/3).
\]

Every forward cross product rⱼ × rⱼ₊ₛ has projection 1/√3 onto the unit TIME axis. Thus the signed area moment, defined here without a factor of one half, is

\[
 M_{111}=\frac{J_1+J_2}{\sqrt3}=|a_1|^2-|a_5|^2.
\]

This holds for arbitrary superpositions at each instant. For normalized m = 2, J₁ = √3/2 and J₂ = −√3/2. For m = 1 both equal √3/2. The moment is sensitive to orientation. The cycle norm, winding on a specified path, and the current moment answer different questions. Zero moment permits counterflows. This internal graph observable is not a measurement of physical angular momentum, spatial Poynting flux or gravity.

## How the register can reach the core

In the isolated 134-coordinate corner model, simultaneous R on both surfaces and a two-slot backward rotation on the core commute with the linear generator. The same permutation preserves the nonlinear contact pairs. Consequently an R-fixed surface launch with empty core stays in the fixed subspace by uniqueness of the evolution below capacity. Only core m = 0 and 3 are then accessible. This applies even to complex Fourier combinations of the six Fano gates, which are individually R-fixed. Cycling their labels by σ differs from rotating within an R orbit.

Let T be the normalized 111 gate and y its real standing Study 35 target. In the Study 36 convention define

\[
 r_\pm=\frac{1}{\sqrt2}\left(y\pm i\frac{R^T-R}{\sqrt3}y\right).
\]

These are exact R eigenvectors with eigenvalues exp(±2πi/3). The register complement C gives

\[
 CT=(-T+2r_++2r_-)/3.
\]

One can also obtain r± by projecting CT onto the two R characters and normalizing. Applied to the empty core from chamber A, the squared instantaneous drive is entirely in m = 3 for T, m = 1 for r₊ and m = 5 for r₋. Each of those three drives has unit squared norm. The balanced flip supplies 4/9 in each rotating channel. This tests the routing of given inputs. The hybrid generator is not inserted into the Study 31 time evolution.

## The diameter interaction in the proposed quartic

In the unsigned Walsh gate convention take bⱼ = exp(iπmj/3)/√6. The selected Fano contribution to the TIME equation is proportional to

\[
 \sum_{j=0}^2 b_j b_{j+3}=\tfrac12(\delta_{m0}-\delta_{m3}).
\]

For a pure traveling Fourier mode this particular term vanishes. The full Kerr force contains conjugated terms too. For a unit constant character w and unit wave z built from those six gates, the projection of |w+z|²(w+z) onto T equals 2(−1)ᵐ/(64√3) for m = 1,2,4,5. The symmetric Pascal projection is −√2/(64√3) and the antisymmetric χ projection is zero. This gives a reversible channel even where the selected Fano monomial cancels. Opposite handedness within each pair has identical projections. The earlier single-orbit quartic energy preference alone cannot establish a spontaneous lock. A 2-mode Hamiltonian depending only on intensities conserves both intensities. The proposed quartic tests are algebraic and separate from the engine's actual contact barrier.

## Reproduction and limits

From the core-circulation directory run with Node.js, Python 3.10+, NumPy and SciPy. Matplotlib is optional.

```sh
export PYTHONPATH="$PWD/../gfd-engine:$PWD/action-check"
export OPENBLAS_NUM_THREADS=1
python -B hex-check/ring.py
python -B hex-check/plot.py
```

The tests call the existing Node Study 31 corner integrator with one cell, g = 1, unit initial power, and no driving. Each of 23 launches has 401 readings spaced by 0.025 through t = 10. Results include all six Fano waves, raw TIME, Cuo TIME, standing and both rotating companions, four pure core controls and eight perturbations. For the last eight, add ε r₊ to T or y and normalize, with ε from 0.1 through 0.0001. The peak absolute moment divided by the initial r₊ versus r₋ power difference stays between 0.04865 and 0.04897 across these runs. This finite-window response does not establish long-term stability. The largest norm error was below 7×10⁻¹⁵ and the largest reported energy drift below 8×10⁻¹⁰.

See measurements.csv for every readout, results.txt for the checks, and ring.py for conventions. The model has a single shared six-axis core. Establishing a two-sided hourglass still requires simultaneous measurements on both sides of the TIME face, signed through-flow, and persistence without a prepared rotating input.

## Interactive comparison with the proposed spiral

Open the standalone GFD-Stellated-Core.html in a browser. The lab embeds the Study 31 solver. It starts paused at t = 0.300 with the positive companion prepared. Drag to orbit, select Axial to see the hexagon, or pick a core wave at m = 2 to see cancellation. The pink hourglass is an optional illustration. Its position and pitch never enter the solver.

For the two rotating surface launches at t = 0.300 the core receives 0.110974 from A and sends 0.099478 to B per unit simulation time. The remainder 0.011495 is the instantaneous increase in stored core power. The axial moments are ±0.037127. Raw TIME at that instant gives 0.111570 in and 0.099596 out with no axial moment. The rotating runs show 30 sign changes on the A link sum and 32 on the B link sum across the 401 readings. The measured exchange is reversible. These currents sum all links between a chamber and the six-axis core. They do not isolate the Pascal throat or trace a continuum streamline.

To rebuild the standalone file run `python -B hex-check/build_view.py` with the path settings above. The optional browser test uses Python Playwright with Chromium at /usr/bin/chromium.
