# Which 24-cell symmetries survive in GFD?

**The isolated cell preserves 96 of 1,152 real 24-cell actions on the Origin, counting both overall signs.** The eight coupling rows, four coordinate axes and their antipodes give the geometry. The test concerns symmetries preserving the Origin subspace. Other symmetries, general complex phases and effective transport in a lattice are outside this count.

## Six tests

1. **Four-dimensional geometry.** Take the distinct nonzero rows of the 128 by 4 Origin block W, add the four basis vectors and complete the set with antipodes. The 24 vertices make three orthonormal frames with absolute cross overlaps 1/2. Enumerating all ordered orthonormal bases of vertices and checking the image of every vertex gives 1,152 actions.
2. **Quaternion symmetry.** All 576 products of the 24 unit quaternions stay in the set. Of the 24 left multiplication matrices, only ±identity pass the dynamical test. Conjugation gives 12 different rotations, all allowed. This distinguishes a symmetry of the geometry from the actual Hamiltonian. It leaves open a phase acquired along a specific path.
3. **I Ching and Yang Hui signs.** The 24 alternating tiles form two separate orbits of 12 under even label permutations. The native action preserves each sign. A half-turn applied twice is +identity on these records, whereas its quaternion lift squares to −identity. Directly identifying the signs with spin lifts fails this test.
4. **Origin response.** For H with surface block L+B and coupling W, the second Origin block of powers of H is WᵀW = 8I. The third is Wᵀ(L+B)W = diag(−24,−8,−8,−8). The within-parent and same-chamber terms vanish separately. The entire split comes from chamber-crossing bonds. Any linear symmetry preserving the Origin must commute with this third moment. Exactly 96 pass. For each we explicitly lift the action to a signed tile permutation, verify commutation with H, and verify that the contact pairs are permuted. This preserves the nonlinear contact force. The scalar component is distinguished from a spatial triplet. Identifying it with physical time requires further evidence.
5. **Recurrence.** The binary Fibonacci update (a,b) → (b,a XOR b) is an exact label symmetry. Its 64 addresses give one fixed word and 21 triples. Prefix invariant ranks 1, 2, 6, 22 recover detail ranks 1, 4, 16 and the previous coupling trace 17+4s. The permutation is asymmetric, whereas the linear propagator exp(−itH) is symmetric under transpose for real symmetric H. Thus no time step implements this permutation on every state. Fibonacci residue periods 24 modulo 16 and 96 modulo 64 are arithmetic controls. They do not establish physical clock periods.
6. **Gravity control.** Recomputing the earlier rotor and matched-packet tests reproduces phase stiffness 0.100395105 and averaged rotor overlap below 10⁻¹⁵ in magnitude. In the separate full hourglass release on the carrier, the four excess accelerations at time 0.7 are −0.500896, +0.226815, +0.531773 and −0.515145. The stationary vacuum phase mixtures have integrated excesses −0.257348 and −0.247847 over 0–2. Those tests still show probe dependence. No quaternion force is inserted.

## Independent solver comparison

Start with unit power in the Origin and zero elsewhere. Use the full 132-coordinate isolated cell with contact strength one. The table gives total power remaining in the Origin. The Hadamard direction is (1,1,1,1)/2.

| Time | Scalar | Each of x, y, z | Hadamard |
|---|---:|---:|---:|
| 0.1 | 0.924360345 | 0.923363394 | 0.923612634 |
| 0.5 | 0.256698577 | 0.153847905 | 0.179794685 |
| 1 | 0.274917258 | 0.162857018 | 0.190287776 |

JavaScript agreed with all 15 rounded Python measurements to within 4 × 10⁻¹⁰. The 3 to 1 ratio concerns a matrix coefficient, not a ratio of elapsed times or measured power.

## Reproduce

Run these commands from the source directory with Python, NumPy, SciPy, SymPy and Node installed. For a lab v25 checkout, copy the two symmetry scripts next to engine.js.

    export OPENBLAS_NUM_THREADS=1
    python -B symmetry26.py
    node symmetry26_test.js
    python -B gravity24.py
    python -B fall25.py
    python -B full25.py
    node experiments.js --check

The test run also covered the original 24-cell script, core engine, solver, renderer, interfaces, integration and core25 tests. It did not run the entire historical verify.py or browser suite.
