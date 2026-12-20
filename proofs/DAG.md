# GFD proof and research dependencies

The [machine-readable manifest](dag_manifest.json) records 65 nodes and 127 dependencies across seven tiers. It includes 32 proof packages, eight earlier algebraic bridges, and eight research results added in December 2026. The verifier also checks the separate unregistered_folders list against disk. The index also includes Proofs 35 and 36, the flywheel AQUAL draft and the following unnumbered work outside the graph. [From channel averages to the coupling polynomial](nested-hadamard-reflection/) · [Five contrasts locate the torsion addresses](five-contrast-torsion/) · [A signed Singer basis from the torsion mask](signed-singer-basis/). Registration requires removing the folder from that list and reviewing its node and dependencies. The proof totals of 2,357 primary and 568 appendix checks are catalog metadata.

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
    P16["Proof 16 · Vortices"] --> P31
    P23 --> P31
    P26 --> P31
    B1 --> P31
    P26 --> P32["Proof 32 · Shell reflection and forecast limits"]
    P28 --> P32
~~~

From the repository root, run:

    python proofs/verify_gfd_dag.py

The verifier checks graph structure, tier order, status provenance, the proof folders, the 20 direct imports between registered Lean modules, and the linked research files. The Python and Lean proof suites retain their own entry points and CI checks.

The [51-node snapshot](../research/unified-closure-action/algebraic-bridges/expanded/dag-manifest-51.json) retains the earlier verified inventory. The [72-node summary](../research/unified-closure-action/algebraic-bridges/72-node-supplement/GFD_72_NODE_DAG_SUMMARY.md) is the author's supplied supplement. Its [audit and PDF](../research/unified-closure-action/algebraic-bridges/72-node-supplement/GFD-72-node-audit.pdf) document the missing edge manifest and the coverage of the supplied B1–B8 runner. The live dependency count above comes from the manifest checked into this directory.
