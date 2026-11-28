# Initial algebraic findings

These calculations are intended as discovery starting points. The complete output is in [results.json](results.json), with the actual run in [verification.log](verification.log). The 12 tasks are not 12 completed physical derivations.

## 1. A new exact optical exchange result

[EM04](tasks/EM04-native-charge-and-spectral-inventory.md) extends the existing result that the H36 chamber-odd occupation fails to commute with the Hamiltonian. Parity resolves the full integer H into 17- and 19-dimensional blocks; only energies 0 and 2 are shared, and the chamber-difference observable compresses to zero on both degenerate eigenspaces. Its infinite-time average is therefore exactly zero for every isolated linear initial state. Furthermore Q maps the five-dimensional zero-energy eigenspace isometrically to the five-dimensional energy-2 eigenspace. The resulting five exchange doublets allow a signed optical oscillation cos(2t) at fixed energy and norm. The recorded spectral scan has 19 nonzero distinct energy-pair blocks; the largest is the 0↔2 block (norm √5).

![Charge oscillation](figures/charge-doublet.svg)

![Transition strengths](figures/charge-transition-spectrum.svg)

This is an exact algebraic result for the existing model and a new calculation in this package, not a claim of priority across every historical research script. The natural follow-on is to classify the 24-dimensional space of parity-odd conserved Hermitian operators and investigate their spatial support and port visibility, including the effect of load and nonlinear dynamics. The optical occupation difference is not automatically the conserved electric charge.

## 2. Two different cube operators, one address geometry

[EM01](tasks/EM01-signed-clifford-cube.md) shows why signed Clifford multiplication and the unsigned cube adjacency cannot be exchanged indiscriminately. The same face cycle gives −I versus +I. The signed derivative squares to |k|²I, providing a link to the wave operator. The physical meaning of this sign cocycle is open.

## 3. Phase and the coupling polynomial

[EM03](tasks/EM03-spinor-phase-and-gauge.md) obtains the exact semicircle and a two-angle Berry connection with sphere flux 2π. This is a genuine U(1) phase geometry to compare to link phases, not yet the Maxwell potential.

![Coupling polynomial](figures/complex-polynomial.svg)

[EM06](tasks/EM06-four-port-polar-axial-response.md) derives the coherent-neighbour input power split m/4 and 1−m/4. The quadrature pattern has zero common power and unit axial magnitude at the normalized input. The previous five-cell results motivate calculating the actual frequency-dependent transfer gains rather than equating input coordinates with measured field output.

## 4. Maxwell, boundary response and lapse

[EM02](tasks/EM02-sst-maxwell-duality.md) joins the grade projections to the SST medium. The action permits energy exchange proportional to Zdot(B²−E²)/2, and the source-free dual field lives in the reciprocal medium. [EM05](tasks/EM05-gauge-links-and-continuity.md) derives a gauge-covariant discrete current and cochain structure. [EM07](tasks/EM07-vortex-recruitment-and-photons.md) separates the scalar acoustic pole from the two transverse Maxwell polarizations. [EM08](tasks/EM08-electromagnetic-closure-and-boundaries.md) derives an exterior energy integral and proposes a trace-energy record for closures. [EM12](tasks/EM12-electromagnetic-backreaction-and-clock.md) separates the explicit coefficient contribution from the complete lapse variation. A null wave has nonzero stress-energy despite zero explicit invariant source.

## 5. Constants and particle assignments

[EM09](tasks/EM09-fine-structure-and-gravity.md) eliminates G and the classical radius from the inherited equations, yielding the α^19 relation. The inverse-alpha approximation differs from the 2022 CODATA value by −2.079 ppm. At fixed electron mass, replacing measured α by the geometric approximation increases the value of the G formula by approximately 43.66 ppm; the two numerical approximations should not be treated as independent exact predictions.

[EM10](tasks/EM10-gauge-groups-and-mixing.md) computes an illustrative one-loop crossing for sin²θ_W=1/4 at ~3.68 TeV with stated measured reference inputs. The two inverse coupling ratio crossings disagree and are far outside a credible shared perturbative matching scale. This is a benchmark for a proposed gauge kinetic model, not a GFD prediction of that energy. [EM11](tasks/EM11-charge-quantization-and-anomalies.md) rewrites the signed popcount map in Walsh grades 2 and 3; antipodal complement is not charge conjugation for this map. The general color-number anomaly family shows the importance of deriving the gauge representation itself.

## Next sequence

Work on EM04 and EM06 first, using the inherited H36 graph and Stage VII model separately. Explore the conserved-observable family, loaded-state spectral changes, and neighbour transfer functions. Use EM01/EM03/EM05 as the algebraic language for actual phases and currents; then investigate EM07/EM08 with large networks. Continue EM02/EM12 in parallel for the covariant action. EM09–EM11 are independent algebraic programmes for physical normalization and particle representations, not prerequisites that the dynamics must be made to satisfy.
