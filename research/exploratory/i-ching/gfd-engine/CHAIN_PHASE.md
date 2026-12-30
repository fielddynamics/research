# Which part of the BBP launch can reach a cell?

The [four-cell chain](CORE_TEAM.md) produces the missing local base component. An exact obstruction prevents it from loading the entire original three-mode state into a previously empty endpoint. There is also a modified local preparation that avoids the obstruction. It gives the same clock when the four face reads are averaged.

Run `OPENBLAS_NUM_THREADS=1 python -B chain_phase.py`. The algebra uses the port blocks from the engine and checks local projections with rational matrices. The numerical search below is a separate test.

## Orientation throughout the evolution

For a simultaneous permutation p of the four labels, relabel each tile (f,c,u), fix the origin scalar, and transform the remaining origin coordinates by the orthogonal map permuting the four tetrahedral normals. This map conjugates the isolated matrix to itself and each interface Vᵢ to Vₚ₍ᵢ₎. It changes the sign of the source and the two signed modes by parity(p), and fixes the base mode C₂. All 24 maps are checked.

Consequently all distinct triples with the same orientation give identical endpoint coefficients. Switching orientation multiplies the C₂ coefficient by −1 and leaves the S₁ and S₅ coefficients unchanged at **every time**. A triple using only two port labels has a swap of the two unused labels that forces the C₂ coefficient to vanish. These statements concern separate launches at fixed geometry.

## An inaccessible component

Use unit hopping, zero rotation and linear dynamics. Let h be the isolated end matrix and V be the block mapping the last cell to its neighbour through port 2. Define

    D₅ = ker(h − 5I) ∩ ker V.

Each vector of this three-dimensional space extended by zeros is a full-chain eigenvector. An empty endpoint stays orthogonal to D₅ under any forcing through this one port. The [normalized modes](CORE_DYNAMICS.md) obey, with P the orthogonal projector onto D₅,

    ‖P S₅‖² = 9/13,       P S₁ = P C₂ = 0.

The corresponding invisible energy-2 subspace is orthogonal to C₂. By permutation the calculation applies to any of the four terminal ports. For the normalized target (S₁ + S₅ − 4i C₂)/√18 the squared overlap of any normalized endpoint with the target is at most 1 − (9/13)/18 = **25/26**.

The obstruction applies even if the three modal coefficients have the desired ratio. In an endpoint state with S₅ coefficient b, the power outside the three modes must be at least (9/4)|b|². Indeed (I−P)S₅ has squared norm 4/13. To obtain b requires total energy-5 power of at least (13/4)|b|² by Cauchy–Schwarz. This local bound concerns an endpoint with one port. Multiple independent entrance ports or a nonlinear local Hamiltonian require a new calculation.

## A compensating state and the four-face average

Set B=(13/4)(I−P)S₅. Its projection on S₅ equals one, its squared norm is 13/4, and it attains the minimum leakage bound. Disconnect the cell and prepare

    z = (a S₁ + b B − i d C₂)/√N,   N = a² + 13b²/4 + d².

For real inputs and ab nonzero the chamber imbalance remains 2ab cos(4t)/N. The face-dependent difference currents acquire one extra harmonic. With k=(1,1,−3,1) for port 2,

    ΔJ_f = [ad cos(t) − k_f bd cos(3t)/4] / (√2 N).

These identities follow from the exact compressed matrices in the script. Averaging all four currents removes the extra term identically. The original detector applied to this average gives the same normalized BBP signal for d/b=4. This is an alternative isolated preparation. The calculation does not show that the chain evolves to it.

## Looking for the required ratio

Starting from the original normalized signed transfer and zero elsewhere, scan t=0.25 through 128 in steps of 0.002 and refine the best grid point for each orientation by scalar minimization. For complex endpoint coefficients A, B₅, C in the original normalized modes, minimize |C+4i B₅| / √(|C|²+16|B₅|²). A target launch also requires A/B₅ real and nonzero.

| Orientation | Time | Residual | C/B₅ | A/B₅ | Fraction of local power in three modes |
|---|---:|---:|---|---|---:|
| + | 33.5120 | 0.0966 | −0.464−4.334i | 919+1280i | 0.990 |
| − | 57.7796 | 0.0343 | 0.115−3.848i | −56.7+93.7i | 0.076 |

Neither candidate passes the phase condition. The finite scan cannot exclude a closer ratio elsewhere. The projection obstruction above holds for all times independently of sampling.
