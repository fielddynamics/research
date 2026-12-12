# Native face pairs, the resonance throat, and valence angular modes

The geometry and the dynamics answer different questions. The Triforce tiles determine which angular patterns the chamber can resolve. The Origin port determines which of those patterns can exchange across chambers. A frequency match specifies the resonance condition after the port matrix element has been determined. This note tests these distinctions using the native Stage IX tile geometry and the hypothesis that TetA and TetB exchange through an Origin without a direct spatial path. [Stage IX source](../../hadamard-null-cone-vortex-flywheel/verify_coupled_origins.py) · [Nonspatial resonance model](<../../antenna theory/research_notes/NONSPATIAL_RESONANCE_FIELD_ORIGIN.md>) · [Vortex proof](../../../proofs/vortices-of-the-stellated-octahedron/)

The [paired-frequency exchange test](MEDIATED_EXCHANGE.md) removes those direct cross edges and recovers all five dark-mode transfers in a specified Origin model.

The [native core response](NATIVE_CORE_RESPONSE.md) identifies the same five patterns with the core's balanced current space and verifies winding-driven transfer in the original Stage VII equations.

The [directional throat calculation](DIRECTIONAL_THROAT.md) uses the winding coherence at both contacts to calculate the \(d\)- and \(f\)-sector poles without fitting to atomic data.

[Proof 30](../../../proofs/orbital-connection-refinement/) lifts the balanced orbital modes into the affine-connection dictionary and proves their Euclidean trace and axial torsion cancellations.

The [signed torsion and native resonance audit](TORSION_RESONANCE.md) identifies an exact \(d/f\) separator on the connection slots. It checks whether the inherited Stage VII and Stage IX poles distinguish the angular families.

The [finite-momentum Bloch test](NATIVE_BLOCH_DISPERSION.md) derives exact flat modes and the direction-dependent dispersion of the remaining modes using the inherited lattice links.

The [electric winding benchmark](ELECTRIC_WINDING.md) compares the standard hydrogen dipole response with the native tetrahedral phase read and gives a polarization test for the proposed electron coupling.

The [repository matter and electric-response study](REPOSITORY_ELECTRIC_RESPONSE.md) traces the existing inward-vortex and outward-field models, tests whether the surrounding rings can turn on from zero, and identifies the five EM04 optical doublets with the orbital-current basis.

The [radiative channel study](RADIATIVE_CHANNEL.md) compares the native scalar band's polar spectral weight with the hydrogen electric-dipole emission target.

The [hydrogen radiation calculation](HYDROGEN_RADIATION.md) derives the conserved transition current, the outgoing SST Maxwell field, and the transfer of excitation energy to transverse vacuum modes.

The [two-electron radiation calculation](TWO_ELECTRON_RADIATION.md) tests the neutral helium and O VII resonance lines and gives an exchange control with identical one-electron densities and different pair energies.

The [native helium exchange test](NATIVE_HELIUM_EXCHANGE.md) checks the Stage VII nonlinear overlap and Stage IX polar read against the helium splitting and brightness, with the diamond Gauss kernel as a separate control.

The [gauge and Gauss calculation](GAUGE_GAUSS_MATCHING.md) supplies a conserved source for a specified charge and derives the remaining normalization needed to turn the Gauss kernel into a helium prediction.

The [unit-charge and impedance test](IMPEDANCE_AND_UNIT_CHARGE.md) checks the full native quadratic charge class, quantizes the dressed rotor and transfers the archived fine-structure estimates to helium and O VII without atomic fitting.

The [native resonance rotor candidate](RESONANT_ROTOR_CANDIDATE.md) obtains the compensating phase from two existing polarization channels and tests the sign of their relaxed charge energy.

The [21-mode contrast test](../../isobar-contrast/) identifies the central versus lateral tile population as the surviving charge signal and calculates the stiffness required for a positive response.

The [full Stage VII parity calculation](../../isobar-contrast/PARITY_RESPONSE.md) separates the conserved mode occupation from the oscillating chamber imbalance. It tests charge conservation by exchanging the chambers over half a beat.

## The actual sixteen tiles give a complete angular read

Let \(n_i\) be the four cube vertices with coordinate product \(+1\). Then \(\sum_i n_i=0\), \(n_i\cdot n_i=3\), and \(n_i\cdot n_j=-1\) for \(i\ne j\). Label the face opposite \(n_j\) by \(j\). On that face the central tile is \((j,j)\), and the corner tile near \(n_i\) is \((i,j)\). Averaging the three vertices of each subdivided triangle gives the following unit directions:

$$
p_{jj}=-n_j/\sqrt3,\qquad
p_{ij}=(3n_i-n_j)/6\quad (i\ne j).
$$

Evaluating real spherical harmonics of degrees \(0,1,2,3\) at those tile directions defines a square map

$$
\mathcal H_0\oplus\mathcal H_1\oplus\mathcal H_2\oplus\mathcal H_3
\longrightarrow \mathbb R^{\{(i,j)\}}.
$$

Its determinant in the polynomial basis in the verifier is
\(8388608000(414+239\sqrt3)/282429536481\), which is nonzero. The construction commutes with the tetrahedral symmetry because applying the symmetry to a tile permutes both of its labels. Thus the \(K^2=16\) face-pair space is an explicit tetrahedrally equivariant angular readout for \(1+3+5+7\) modes. This is an interpolation result for angular profiles. Assigning dynamical energies requires a Hamiltonian and its coupling.

The eight cube corners alone have rank eight on these sixteen modes. Adding the six octahedron vertices raises the rank to thirteen. The three \(f\)-type functions \(X(Y^2-Z^2),Y(Z^2-X^2),Z(X^2-Y^2)\) vanish on all fourteen of those directions. They become resolvable on the actual off-axis corner tiles. The geometric off-axis samples live within each chamber and introduce no communication assumption between chambers.

## Why frequency matching alone misses five modes

Isolate one chamber of the Stage IX graph. Use its inherited hopping \(-1\) when two tiles share an edge, and use its four central tiles as the inputs to the linear Origin port. The one-chamber characteristic polynomial is

$$
(\lambda-1)^6(\lambda+1)^3(\lambda+3)(\lambda^2-5)^3.
$$

Exactly eleven of the sixteen dimensions are visible to the central read after linear evolution. The other five are already eigenvectors at the same local eigenvalue \(+1\). An explicit basis is the tile evaluation of

$$
\underbrace{X^2-Y^2,\ 3Z^2-r^2}_{E\ {\rm doublet}}\,,\qquad
\underbrace{X(Y^2-Z^2),\ Y(Z^2-X^2),\ Z(X^2-Y^2)}_{T_1\ {\rm triplet}} .
$$

Direct substitution shows that each evaluated vector is fixed by the chamber Hamiltonian and vanishes at its four central tiles. Exactly one additional eigenvector at \(+1\) is visible to the port. In other words, the same local eigenvalue can describe a visible scalar, a dark \(d\)-type doublet, and a dark \(f\)-type triplet. These eigenvalues use the native dimensionless generator.

The port obstruction holds through any linear mediation using those central inputs. If \(C\) inserts an Origin field into the four central tile coordinates, every dark vector \(v\) satisfies \(C^\dagger v=0\), so the induced transfer \(C_A(\omega I-H_O)^{-1}C_B^\dagger\) cannot act on it. Nonlinearity applied only after the same linear projection also leaves this dark sector uncoupled: the derivative of any interaction depending only on \(C_A^\dagger a,C_B^\dagger b\) has range in the respective port subspaces. To reach the dark sector, the inputs to the nonlinear term must include additional mode information.

There is an important diagnostic in the inherited graph. Raw Stage IX shared-edge adjacency includes **48 direct cross-chamber hoppings** between the two sets of sixteen tiles. With the two chambers paired by inversion, that cross block has eigenvalue \(-1\) on the dark \(E\) doublet and \(+1\) on the dark \(T_1\) triplet. These hoppings can therefore exchange the five modes without using the central port. A test of the nonspatial hypothesis must identify a mediated replacement for those matrix elements. Any linear mediating space reproducing a rank-five map on the full dark sector needs at least five independent directions there.

## What the coupling polynomial can carry

Reverse the order of a face pair by \(\tau(i,j)=(j,i)\). The symmetric sector has dimension ten and the antisymmetric sector dimension six. The \(d\)-type \(E\) doublet above is swap-even and the dark \(f\)-type \(T_1\) triplet swap-odd. Face-pair reversal acts differently from orbital inversion: for example, reversing the tile values of the \(p_x\) profile gives a mixture of \(X\), \(YZ\), and \(X(5X^2-3r^2)\). The signed trace is

$$
f(4,s)=1+\operatorname{tr}(I+s\tau)=1+10(1+s)+6(1-s)=17+4s .
$$

This gives a candidate link to the phase and current of the flywheel. For complex four-face amplitudes \(q=a+ib\), the pair record is

$$
qq^\dagger=(aa^T+bb^T)+i(ba^T-ab^T).
$$

The real record is symmetric. The imaginary record is the antisymmetric phase wedge used to read circulating currents in the flywheel work. Complex conjugation reverses that wedge. The two records together have the representation content needed to reach the two dark sectors, provided a vertex actually uses those pair projections. A single real common-phase input has zero phase wedge. A candidate dynamical test should compare independently prepared phase quadratures and verify frequency matches, signed transfer and stability using a specified native interaction. [Flywheel current reconstruction](../../../proofs/flywheel-tetrad-geometry/) · [Matched frequencies and frequency sums](../../hadamard-null-cone-vortex-flywheel/closure-audit/time-face-resonance/REPORT.md)

The distinction also helps interpret AQUAL. The cubic field generated by the invariant tetrahedral \(xyz\) drive can split an existing \(d\) shell if it enters the electron Hamiltonian. That invariant cubic field cannot by itself drive the \(E\) doublet from a scalar input. The directional face-pair product can contain \(E\), and the phase-current product can contain \(T_1\). Geometry, drive, and occupation therefore require separate equations. [AQUAL mode conversion](../../aqual/tetrahedral-mode-conversion/)

## A concrete route toward valence filling

The valence calculation currently uses the depth \(n+\ell\) to order states. The new angular readout explains why the sixteen face pairs can encode the \(s,p,d,f\) patterns, while the local spectrum demonstrates why those labels cannot by themselves determine energy order. The next spectral test is to replace the raw cross-tile hopping by a mediated pair response and retain the radial recursion. Then:

1. Derive the Origin transfer on the \(E\) and \(T_1\) channels from the phase-sensitive pair record. The [explicit replacement](MEDIATED_EXCHANGE.md) gives exact target phases, poles and residues for such a derivation.
2. Use the resulting frequency-dependent operator across recursive radial levels and compare its poles by angular character. An equal geometric scaling in the radial and angular steps could produce a dependence on \(n+\ell\) through logarithms, but it would also leave exact ties. The tie-breaking term needs its own mechanism.
3. Demand the hydrogen radial and angular benchmarks first, then test the \(4s/3d\) ordering as occupancy changes and score the same Hamiltonian against the existing valence benchmarks. The shell energies, fermionic occupation and physical electron coupling are additional dynamical requirements. [Valence rules and benchmarks](../README.md) · [Existing orbital/throat study](../../distributed-vortex-recruitment/research/gfd-orbital-throat-bridge/)

The proof-sized result available now is the angular readout together with the five-dimensional dark-sector obstruction. It tells us which information the nonspatial resonance model needs to access before a genuine shell-ordering test can begin.

## Reproduction

With SymPy installed, run

~~~sh
python verify_face_pairs.py
~~~

The verifier reconstructs the medial triangles, checks the harmonic basis, determinant and readout ranks, and computes the chamber spectrum, central-port visibility and direct cross-edge actions exactly.
