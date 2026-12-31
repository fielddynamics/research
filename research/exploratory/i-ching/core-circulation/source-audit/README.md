# Can the two TIME populations source electricity and gravity?

**The sum and difference are valid exchange observables. The difference fails the conserved-charge test in the current engine, even after allowing an arbitrary fixed Hermitian quadratic completion within each cell.** This audit covers the 134-coordinate Study 36 corner model, including the four resolved intercell links. The hypothetical 128-state curl lattice is a separate model.

## What follows from symmetry

With the specified separate parity actions, K and the three polar amplitudes are both odd, so their contraction is even. A single odd TIME amplitude cannot appear with a constant even coefficient on the right of that constraint if this parity is a symmetry. This statement permits additional odd factors. Inversion alone does not prove that the only possible source is a modulus squared. In the actual engine the commutator of the single-chamber surface block with the extended cube parity has Frobenius norm 21.9089. The geometric inversion of an isolated cell exchanges chambers and opposite cap vertices. It differs from acting with the internal grade alone.

For complex TIME coefficients a,b the two *diagonal* densities are M = |a|² + |b|² and Q = |a|² − |b|². The full set of real common-phase-invariant Hermitian bilinears also contains X = 2 Re(a* b) and Y = 2 Im(a* b). M,X are exchange-even and Q,Y are exchange-odd. They satisfy M² = Q² + X² + Y². In a coherent field Q = 0 does not set the exchange current to zero. Exchanging two channels is a discrete symmetry, insufficient by itself to imply a conserved signed charge.

The column t = g₁₁₁ is a contrast. In the engine's face coordinates t = (4 1_{f=0} − 1)/√192 because f = c XOR u XOR k. The unit uniform TIME-face vector is 1_{f=0}/4 = (w₀ + √3 t)/2. The full face contains 16 amplitudes. M is positive only when at least one projected coefficient is nonzero.

## A one-cell test

Let a₀ and b₀ be unit TIME vectors embedded in A and B. The linear coupling a₀†H b₀ equals 1. Prepare z = (a₀ ± i b₀)/√2 with empty core and unit total power. Each chamber initially has a common phase times a real profile. The diagonal real contact force then makes zero contribution to both projected power derivatives at launch. The cross-chamber term gives

    Q(0) = 0,    dQ/dt(0) = 4 Im(a* b) = ±2.

There are no exterior links. Thus the proposed total Q cannot obey source-free conservation. At unit contact through time 8, sampled every 0.01, the positive preparation has Q between −0.223113 and +0.504045. Its reflected preparation reverses Q. The in-phase control keeps Q at roundoff even though M changes. See phase-test.png and the CSVs.

The real signed Pascal family (0.4χ,0.4χ,0) has total power 7.68 and zero TIME contrast in both chambers. It evolves by a common phase. The pure chiral target from Study 36 at norm 0.75 stays orthogonal to the invariant gate in each chamber by rotation and common phase covariance. Both caps co-rotate at all 800 noninitial samples in this test with M below 4 × 10⁻³². These are counterexamples to identifying M with a positive read of every occupied field. They do not assign a physical rest mass to either preparation.

## A stronger restriction on additive charges

Take a finite connected open graph of two or more resolved corner cells with nonzero native links, nonzero contact strength on every pair, and no external forcing. Consider any real quantity

    C(z) = Σ_j z_j† F_j z_j

with constant Hermitian 134 × 134 matrices F_j, allowed to depend on the cell. Suppose it is conserved for every solution below capacity. Then C is a scalar multiple of total power. In a single isolated cell four contact-free modes yield additional quadratic invariants, but no chamber-odd one.

### 1. The contact law separates individual projectors

Write F for the block diagonal matrix with blocks F_j. The evolution uses H plus Σ_e h(r_e)P_e with h(r) = r/(1−r) and P_e the projector onto the two sites in pair e. A nonzero constant contact coefficient can be divided out. For initial condition s z with s positive and small, conservation divided by s² gives a constant term i z†[H,F]z and a series with coefficients

    Σ_e r_e(z)^k i z†[P_e,F]z = 0,     k = 1, 2, …

Generic z has distinct nonzero pair radii because these pairs are disjoint. The first as many equations as pairs form an invertible Vandermonde system times nonzero column factors. Each quadratic form vanishes on a dense set and hence everywhere. Consequently F commutes with H and every P_e. In particular each F_j commutes with its own isolated Hamiltonian H₀.

### 2. The active 130-dimensional space

Within each two-site pair the corresponding H₀ block is [[1,−2],[−2,1]]. Therefore the F_j block on that pair is a real linear combination of I and the swap. One off-diagonal block of H₀² between pairs 0 and 1 has a single nonzero entry. Intertwining that block forces the swap terms of both pairs to vanish and their identity coefficients to agree. The graph of nonzero pair blocks of H₀² is connected. Starting with a scalar block, a rank-deficient link alone would not always force the next block to be scalar. In this engine the propagation is checked explicitly in conserved.py using only links of full rank or single-entry links. Thus one scalar applies to all pairs, and by commutation to the linear span of all H₀ powers acting on them.

To determine the dimension exactly, use the rational lift of the axial coordinates q to (Uᵀq,Qq), where Q = I − UUᵀ, as in the hourglass audit. The redundant 138-coordinate lift preserves the 134-dimensional physical subspace. Six times its linear matrix has integer entries. The ranks from powers zero through five, cumulatively, modulo 101 are 48,83,112,125,129,130. The last is a lower bound on rational rank.

There is an exact orthogonal complement of dimension at least four. In a chamber write Z_{(f,c,u),d} = 1_{f=c} 1_{f XOR u=d}. The four columns X = (Z,−Z,0) avoid every contact, have squared norm 8 and are mapped into themselves by H₀. The restriction has eigenvalues 2,5,5,6. Hence the active dimension is exactly 130. Both TIME columns belong to that active space. All four remaining columns are odd under chamber exchange and under the full geometric inversion, so any Hermitian quadratic supported there is even. Thus even in isolation there is no nonzero exchange-odd charge of the tested form.

### 3. The links remove the four extra freedoms

On an edge j→k with matrix B the condition is F_k B = B F_j. Projecting onto the active subspaces on both ends equates their scalar coefficients because the active-to-active block is nonzero. Projecting from the four exceptional columns into the other active space then forces the exceptional block to have that same scalar, since the map has rank four. The transpose gives the same conclusion at the other end. The code certifies both ranks for all four orientations using the actual engine links. Connectivity propagates the equality.

This proof does not address link bilinears between cells, nonlinear or constrained charges, extra gauge degrees of freedom, quantum states, a different Hamiltonian or a conservation law that holds only on a restricted solution family. The engine's conserved energy contains nonlinear terms and lies outside the theorem.

## What a field derivation still needs

The curl operator annihilates longitudinal amplitudes. That leaves a constraint to be supplied. Maxwell evolution preserves Gauss's law when its source obeys continuity and the initial data satisfy the constraint. At exactly zero momentum in a closed periodic domain the total electric charge has to vanish unless boundary flux or an offset is included. A constant Walsh vector is an internal mode. It is distinct from the spatial zero wavevector. A static 1/r kernel needs a spatial Laplacian, normalization and boundary conditions. A source parity alone also leaves the coupling sign, test-body response and relative strength free. The 21-channel return determinant is not a static propagator.

A practical next test is to define an independent oriented electric link field with an explicit transformation rule, then measure whether its local divergence equals the proposed source and whether its time evolution preserves the constraint. If that requires modifying the evolution, label it as a new model. See the repository discussion of [Gauss flux and the gauge-compatible source requirement](https://github.com/fielddynamics/research/blob/main/docs/06-engine-synthesis/11-spherical-field-envelopes-gauss-law-and-electromagnetism.md).

## Reproduction

The package includes the source dependencies for these tests and the measurements. Use Node, Python, NumPy and SciPy. The chart additionally requires Matplotlib. From the core-circulation directory run

    export PYTHONPATH="$PWD/../gfd-engine"
    export OPENBLAS_NUM_THREADS=1
    python -B source-audit/conserved.py
    python -B source-audit/measure.py
    python -B source-audit/graph.py

The finite certificate uses the fixed rational corner matrices and the resolved overlap table. The numerical check uses DOP853 at relative tolerance 2 × 10⁻¹². The source snapshots refer to engine version c62b0f7. No engine force or repository file was changed.
