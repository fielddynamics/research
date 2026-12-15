# Frontier and counterexamples

Use [the guide](GFD_BOOTSTRAP.md) for notation and the [verification record](research/knowledge/README.md) for source coverage. The tests below distinguish possible mechanisms. They do not add edges to the registered graph.

## Open physical steps

| Question | Established boundary | Next discriminating calculation |
|---|---|---|
| Does the metric require physical TetB? | [P02](proofs/tetrad-scheme-two-bounded-regions/) gives two determinant signs. [P06](proofs/gram-matrix-tetrad-equation/) shows metric blindness. | Specify a frame-indexed observable whose change survives a consistent change of basis. Coordinate torsion alone is insufficient. |
| What selects the law? | [P07](proofs/constitutive-law-exchange-symmetry/) and [P18](proofs/constitutive-law-tug-of-war/) prove uniqueness in stated classes. [P27](proofs/collective-tetrad-settlement/PROOF.md) assumes shared vacancy and work coupling. | Derive the rank-one feedback in the face susceptibility from an independent dynamics. A pointwise fit to μ cannot establish it. |
| What localises the drain? | [P19–22](proofs/closure-surface/) show why the stellar tail matters and where the Hill barrier lies. | Classify systems before seeing their rotation curves. Vary the sweep boundary while preserving the exterior potential. Identify a selection criterion that breaks the degeneracy. |
| How does the read become a source? | [P26 §6–8](proofs/recursive-field-closure-response/PROOF_26.md) distinguishes sufficiency, basis choice, gain, source and action. | Test independent direction blocking and isolate any lower-order response. Obtain a common intensity without fitting G. Derive a universal coupling to stress-energy and test light propagation separately. |
| Can the full action survive laboratory constraints? | The electromagnetic term implies a potential dependence of α in tension with laboratory bounds. The static field equation does not resolve this. | Compare the predicted local variation with the measurements under a specified matter coupling. See [standing limits](CLAUDE.md) and [Coles Notes §12](GFD_COLES_NOTES.md). |
| Does the framework predict cosmology? | No full CMB spectrum follows from a single enhancement. The Hubble band and varying-a₀ evolution are exploratory. | Fix the background and perturbation equations and compare a full spectrum. Keep the constant empirical galactic scale separate. |
| Can angular or shell structure predict matter? | [P29](proofs/aqual-angular-geometry/PROOF.md) separates angular harmonics from radial eigenstates. [P30](proofs/orbital-connection-refinement/PROOF.md) depends on the lift. [P32](proofs/shell-reflection-obstruction/) identifies missing contrast. | Before a new fit, check whether the proposed feature varies across the reflected pairs. A microscopic orbital model also needs spin, antisymmetry, radial dynamics and interactions. |

## A test of source selection [E, proposed diagnostic]

For the realisable **mathematical** family of diagonal gains in [P26 T8](proofs/recursive-field-closure-response/PROOF_26.md), start with a common intensity 0<p<1 and perturb the three grade intensities to (p+4ε,p−ε,p). Restrict ε so all intensities stay in (0,1). Their multiplicities are 1,4,16.

The normalised trace remains p exactly. The volume response divided by its unperturbed value is

$$(1+4u)(1-u)^4=1-10u^2+20u^3-15u^4+4u^5,\qquad u=\varepsilon/p.$$

Thus **the linear response vanishes in both tests**. Measure the even second difference. The trace gives zero and the determinant has curvature −20p¹⁹ with respect to ε. At u=1/10 the determinant ratio is 45927/50000. This deduction uses independent control within the stipulated grade family. A common gate exposes no such control. Even the measured curvature cannot by itself identify a unique source among all symmetric functionals. Reproduce with `test_source_discrimination`. This diagnostic is recorded separately from the DAG.

[Proof 35](proofs/hadamard-gravity/) supplies a possible readout under diagonal routing. Check that restriction first. In two coordinates the columns (1,0) and (3/5,4/5) both have unit squared length, yet their Gram determinant is 16/25. Extend by identity on the remaining coordinates. Equal intensities alone miss this mixing. A common rescaling can make the example contractive without changing the relative discrepancy.

## Results that close off shortcuts

- [P23](proofs/recursive-triforce-closure/) and [P26](proofs/recursive-field-closure-response/) rule out identifying physical pointing with the abstract middle sign. The invariant mean-zero compression has a −1/4 eigenvalue. Four fixed ordered corner pairs versus one fixed address also obstruct an equivariant bijection.
- [P09](proofs/bimetric-two-potential-energy/) reconstructs a nonrelativistic BIMOND interaction by duality. [P15](proofs/bimetric-lock-constitutive-law/) rules out obtaining the law from the specified Hassan–Rosen lock. Importing gradient dependence into the second lapse changes the model.
- [P28](proofs/isobar-error-floor/) gives a sharp maximum absolute error of about 33.009 MeV on the common AME2020 sample for total binding from A alone [O]. [P32](proofs/shell-reflection-obstruction/) gives 1.280584, 0.701912 and 0.558491 MeV on its six targets for the fixed, retuned and signed classes [O]. These are different prediction problems.
- The [unnumbered draft](proofs/flywheel-aqual/) requires an explicit field identification. [Proof 36](proofs/frobenius-closure-cost/) minimises a specified quadratic cost. The interpretation as an electromagnetic correction remains [E]. These and Proof 35 are outside the registered graph.
- The [72-node supplement](research/unified-closure-action/algebraic-bridges/72-node-supplement/GFD_72_NODE_DAG_SUMMARY.md) is separate. Require an explicit edge list and supporting argument before reconciliation. A difference of seven in the totals does not establish seven new dependencies.

## Dependency questions to retain

The graph combines mathematical prerequisites with research context. P07 lists the coupling polynomial and P08 lists B5. The degree-one argument and energy integral in the guide can each be run without that contextual step. Likewise P14's static lapse identity uses no bimetric lock even though its package cites B7. Preserve the recorded edges until their intended meanings are reviewed.

P28's minimax theorem needs no AME data. Its observational application does. Likewise P32's numerical corollary needs the six measured contrasts and the sample selection even though the symbolic obstruction does not. The graph's G node includes a loop factor while Eq(12) in [llms.txt](llms.txt) is tree level. Keep the physical selection, continuum reduction and proposed loop separate in future graph revisions.
