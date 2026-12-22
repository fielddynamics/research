# GFD proof and research dependencies

The [machine-readable manifest](dag_manifest.json) records 81 nodes and 169 dependencies across seven tiers. It includes 48 proof packages, eight earlier algebraic bridges and eight research results. The catalog counts 2,901 primary checks and 625 supplementary checks (568 in Proof 26, 7 in Proof 32, 20 in Proof 35, 9 in Proof 38 and 21 in Proof 39). Only the flywheel AQUAL draft remains outside the graph.

## Cycle and closure cost

| Proof | Direct inputs | Counted checks | Lean scope |
|---|---|---|---|
| [35 · Hadamard cycle](hadamard-gravity/) | P04, P12, P26, P31 | 56 original + 10 revision + 20 supplementary | [Finite cycle, scan and clocks](hadamard-gravity/LEAN_AUDIT.md) |
| [36 · Geometry of field closure](frobenius-closure-cost/) | P35 | 28 | [Quadratic cost, exponent labels and routing](frobenius-closure-cost/LEAN_AUDIT.md) |

The P35 to P36 edge supplies the projective interpretation of the seven groups. The equal-cost bound itself is independent of the routing. Both Lean packages build separately. The one-loop comparison is excluded from the totals.

## Chapters 4–6

| Proof | Direct inputs | Result |
|---|---|---|
| [37 · Nested Hadamard reflections](nested-hadamard-reflection/) | P04 | The invariant depth trace is $17+4s$. |
| [38 · Five contrasts](five-contrast-torsion/) | P23, P37 | The centred location mask uses five signed directions. |
| [39 · Signed Singer basis](signed-singer-basis/) | P37, P38 | The shifted probes reconstruct invariant contrasts and recover the depth trace. |

These tier 3 results carry status [T]. Proof 37 derives the trace directly from prefix averages. Proofs 26 and 31 give earlier treatments. Proof 39 constructs the station order of [Proof 35](hadamard-gravity/) explicitly, so that convention is a citation rather than a prerequisite. The edges record mathematical inputs. No physical gain law is assumed.

## Hexagonal ports

| Proof | Direct inputs | Counted checks | Lean scope |
|---|---|---|---|
| [40 · Hexagonal aperture](hexagonal-aperture/) | P23 | 30 | [Registration, coordinates, vertices and area ratios](hexagonal-aperture/LEAN_AUDIT.md) |
| [41 · Boundary reflections and transmission](triforce-transmission/) | P40, P37 | 34 | [Pairings, sector assembly, modes and local readings](triforce-transmission/LEAN_AUDIT.md) |

Proof 23 supplies the midpoint tiles. Proof 40 specifies their registration. Proof 41 uses Proof 37 only to interpret the measured imbalance as a signed trace. Both tier 3 packages have status [T+L] and independent Lean builds.

## From the record to the response

| Proof | Direct inputs | Counted checks | Lean scope |
|---|---|---|---|
| [42 · Directional registration](proof-42-from-the-hadamard-record-to-the-collective-drive/) | P04, P27, P37 | 29 | [CollectiveDrive](proof-42-from-the-hadamard-record-to-the-collective-drive/LEAN_AUDIT.md) |
| [43 · Field stiffness](proof-43-vacancy-energy-field-stiffness-and-the-deep-field-limit/) | P08, P27, P42 | 34 | [FieldStiffness](proof-43-vacancy-energy-field-stiffness-and-the-deep-field-limit/LEAN_AUDIT.md) |
| [44 · Vacancy laws](proof-44-open-and-bound-vacancy-laws/) | P42, P43, B1 | 52 | [BoundVacancy](proof-44-open-and-bound-vacancy-laws/LEAN_AUDIT.md) |

The dependencies describe mathematical inputs. The three Lean modules build independently. Proof 42 takes the scalar magnitude before averaging. Proof 43 assumes unit field work. Proof 44 compares occupancy work with the B1 correction convention. The second vacancy factor from Paper XIII is a hypothesis. Its nuclear applications remain exploratory.

## Directional information and recursive closure

| Proof | Direct inputs | Counted checks | Lean scope |
|---|---|---:|---|
| [45 · Angular reconstruction](proof-45-angular-information-in-the-triforce-subdivision/) | P04, P23, P41 | 31 | [AngularInformation](proof-45-angular-information-in-the-triforce-subdivision/LEAN_AUDIT.md) |
| [46 · Angular conservation](proof-46-conservation-across-the-hexagonal-port/) | P41, P45 | 29 | [AngularPort](proof-46-conservation-across-the-hexagonal-port/LEAN_AUDIT.md) |
| [47 · Two-chamber equilibrium](proof-47-dual-chamber-equilibrium-and-the-squared-vacancy-law/) | P44, P46 | 46 | [DualChamber](proof-47-dual-chamber-equilibrium-and-the-squared-vacancy-law/LEAN_AUDIT.md) |
| [48 · Static registration](proof-48-recursive-field-closure-and-conservation-of-the-source/) | P26, P43 | 29 | [RecursiveRegistration](proof-48-recursive-field-closure-and-conservation-of-the-source/LEAN_AUDIT.md) |

Proof 45 uses the Hadamard signs and midpoint tiles, with the planar operator of Proof 41 for comparison. Proof 46 changes the averaging measure while keeping the transmitted differences. Proof 47 uses its spectrum for the rates. Global convergence needs only a stochastic average and the stated feedback. Proof 48 develops the independent static argument of Proof 26, Theorem 10, using the field energy of Proof 43. All four Lean packages build independently.

The [Proof 32 supplement](shell-reflection-obstruction/reconstruction.pdf) gives the inverse of the four-corner difference on a complete grid with two boundary traces. It adds seven supplementary checks to P32.

## From bond currents to the Triforce ratio

| Proof | Direct inputs | Counted checks | Lean scope |
|---|---|---:|---|
| [16 · Phase Winding and Bond Currents on the Stellated Octahedron](vortices-of-the-stellated-octahedron/) | P01, P04 | 81 | [BondCurrents](vortices-of-the-stellated-octahedron/LEAN_AUDIT.md) |
| [49 · Hadamard quadratures, face vortices and the shared-edge obstruction](proof-49-hadamard-quadratures-and-face-vortices/) | P16, P17, P40, P41, P45, P46 | 25 | [HadamardVortices](proof-49-hadamard-quadratures-and-face-vortices/LEAN_AUDIT.md) |
| [50 · When does the Triforce select 4:1:1?](proof-50-triforce-coupling-ratio/) | P49, P40, P41, P45, P46 | 11 | [TriforceRatio](proof-50-triforce-coupling-ratio/LEAN_AUDIT.md) |

Proof 16 supplies the graph conventions. Proof 49 uses Walsh modes and separates the six-site obstruction from the expanded carrier. Proof 50 tests the carrier itself. In both new papers the links from Proofs 40, 41, 45 and 46 supply the port comparison. Those measurements leave the contact calibration free. Each Lean module builds independently.

## Research results

| Research result | Evidence |
| --- | --- |
| Two-regime clock and settlement identity | [Unified-action bridge audit](../research/unified-closure-action/algebraic-bridges/) |
| Static spherical exterior spectrum | [AQUAL boundary-response study and PDF](../research/aqual/spherical-boundary-response/) |
| Fixed-foliation cone and dipole relation | [Expanded bridge review](../research/unified-closure-action/algebraic-bridges/expanded/REPORT.md) |
| Projective moments and extended BCH check-space equivalence | [Quantum Compute study and PDF](<../research/quantum compute/projective-bch/>) |
| Logical action of the order-three address permutation | [Exact computation](<../research/quantum compute/projective-bch/algebra-results.json>) |
| Classical oscillator pilot on the projective parity QUBO | [30-case benchmark](<../research/quantum compute/projective-bch/oscillator-results.json>) |
| Flywheel frame, resonance, and conditional settlement tests | [Flywheel study series](../research/hadamard-null-cone-vortex-flywheel/closure-audit/) |
| AME2020 binding and two-neutron gap floors | [Proof 28 data application](isobar-error-floor/#ame2020-application-o) |

Selected proof and research dependencies are shown below. Arrows point from prerequisites to results.

~~~mermaid
flowchart TD
    B1["B1 · Regime duals"] --> Clock["Clock and settlement identity"]
    B4["B4 · Exterior clock"] --> Clock
    B5["B5 · Settlement susceptibility"] --> Spectrum["Spherical multipole spectrum"]
    B6["B6 · Constitutive boundary flux"] --> Spectrum
    Spectrum --> Cone["Cone and dipole relation"]
    B3["B3 · Fixed-foliation cone"] --> Cone
    P26["Proof 26 · Projective contrasts"] --> Code["Projective BCH equivalence"]
    Code --> Logical["Logical order-three action"]
    Code --> Pilot["Oscillator decoding pilot"]
    P25["Proof 25 · Flywheel convergence"] --> Flywheel["Flywheel and resonance studies"]
    P28["Proof 28 · Sharp isobar error floors"] --> Nuclear["AME2020 isobar error floors"]
    AME["AME2020 common mass sample"] --> Nuclear
    P04["Proof 4 · Hadamard cube frame"] --> P29["Proof 29 · AQUAL angular geometry"]
    P08["Proof 8 · AQUAL energy"] --> P29
    P23["Proof 23 · Recursive Triforce closure"] --> P30["Proof 30 · Orbital connection refinement"]
    P29 --> P30
    P04 --> P31["Proof 31 · Hadamard return on the vortex graph"]
    P12["Proof 12 · Graded null rotation"] --> P31
    P16["Proof 16 · Bond currents"] --> P31
    P23 --> P31
    P26 --> P31
    B1 --> P31
    P26 --> P32["Proof 32 · Shell reflection and forecast limits"]
    P28 --> P32
    P04 --> P35["Proof 35 · Hadamard cycle"]
    P12 --> P35
    P26 --> P35
    P31 --> P35
    P35 --> P36["Proof 36 · Geometry of field closure"]
    P04 --> P37["Proof 37 · Nested Hadamard reflections"]
    P23 --> P38["Proof 38 · Five-contrast torsion mask"]
    P37 --> P38
    P37 --> P39["Proof 39 · Signed Singer basis"]
    P38 --> P39
    P23 --> P40["Proof 40 · Hexagonal aperture"]
    P40 --> P41["Proof 41 · Boundary reflections and transmission"]
    P37 --> P41
    P04 --> P42["Proof 42 · Directional registration"]
    P27 --> P42
    P37 --> P42
    P08 --> P43["Proof 43 · Field stiffness"]
    P27 --> P43
    P42 --> P43
    P42 --> P44["Proof 44 · Vacancy laws"]
    P43 --> P44
    B1 --> P44
    P04 --> P45["Proof 45 · Angular reconstruction"]
    P23 --> P45
    P41 --> P45
    P41 --> P46["Proof 46 · Angular conservation"]
    P45 --> P46
    P44 --> P47["Proof 47 · Two-chamber equilibrium"]
    P46 --> P47
    P26 --> P48["Proof 48 · Static registration"]
    P43 --> P48
    P16 --> P49["Proof 49 · Affine vortices and carriers"]
    P17["Proof 17 · Walsh eigenmodes"] --> P49
    P49 --> P50["Proof 50 · Conditional 4:1:1 ratio"]
    P40 & P41 & P45 & P46 --> P49
    P40 & P41 & P45 & P46 --> P50
~~~

From the repository root, run:

    python proofs/verify_gfd_dag.py

The verifier checks graph structure, tier order, status provenance, the proof folders, the 20 direct imports between registered Lean modules, and the linked research files. The Python and Lean proof suites retain their own entry points and CI checks.

The [51-node snapshot](../research/unified-closure-action/algebraic-bridges/expanded/dag-manifest-51.json) retains the earlier verified inventory. The [72-node summary](../research/unified-closure-action/algebraic-bridges/72-node-supplement/GFD_72_NODE_DAG_SUMMARY.md) is the author's supplied supplement. Its [audit and PDF](../research/unified-closure-action/algebraic-bridges/72-node-supplement/GFD-72-node-audit.pdf) document the missing edge manifest and the coverage of the supplied B1–B8 runner. The live dependency count above comes from the manifest checked into this directory.
