# Critical research findings

## Priority 1 — Establish a complete, time-consistent read (C01–C20)

Native finite coherent port histories reconstruct the isolated H36 state with full numerical rank at the chosen four times. However, an isolated inverse applied to a coupled two-cell state is biased (C04). Distinct native eigenenergies can also alias at commensurate sampling times with a selected scalar observation (C02). Therefore an autonomous three-sweep controller must specify a dynamical observation map, sampling, neighbor inputs and an epoch-consistent commit, not only a static address permutation. C14 constructs a known-H common-time inverse; C15/C20 show why a full address count alone is inadequate.

C06–C07 separate owned-energy current from norm current. C09 exhibits one symmetry-breaking defect that exposes a previously dark eigenmode. These results constrain what any native energy read must retain; they do not decide the physical observation mechanism.

## Priority 2 — Give settlement a measurable dynamic target (C21–C30)

Under the optional rate in Proof 27, with dimensionless rate κ=1, the linearized relaxation eigenvalues about drive magnitude R are −(1+R) along the drive and −1 across it. C22 tests R=3 by finite differences. For aligned oscillatory forcing about R=2, C28 verifies the complex gain

$$\mathcal H(\omega)=\frac{1}{3(3+i\omega)}.$$

This predicts both amplitude and phase; it is stronger than checking the static function again. C25 independently obtains a rotating-drive stationary solution in a rotating frame and compares it with time integration. C29 verifies nonzero periodic work-loop area for the dynamic rate versus zero for instantaneous equilibrium. These are conditional, testable consequences, not a derivation of the actual field clock. A physical Hamiltonian mechanism would need to reproduce or replace these transfer properties.

## Priority 3 — Register boundary response rather than only inventory (C31–C40)

C33 solves a linear/AQUAL series boundary problem both by scalar flux matching and by minimizing an integrated-flux energy. C37 shows on a heterogeneous chain that nested boundary elimination is exactly associative and agrees with independent series resistance. C38 shows that equal counts and total stiffness can yield different exterior responses (.75 versus 1). C39–C40 show why the background-dependent differential response must be retained, particularly for anisotropic perturbations. This suggests a precise upgrade to recursive closure bookkeeping: register a boundary energy or a response operator, with a declared domain of validity, in addition to conserved inventory. General nonlinear three-dimensional gluing and physical registration remain open.

## Priority 4 — Select a physical energy-to-clock observable (C41–C50)

For a uniform lapse rescaling of the nonlinear energy, applying the lapse only inside the nonlinear argument yields a different derivative. C41 reproduces that consistency condition independently. C42 illustrates the ambiguity of local energy allocation even with an identical total Hamiltonian. C43 tests the mixed lapse derivative of the inherited-style link scaling; at unit lapse it is one quarter of the bond energy. A physical vertex must decide how this source is assigned.

The closed 21-mode unitary in C46 cannot attenuate determinant magnitude; C47 demonstrates how an enlarged unitary system can transfer missing norm into a complementary mode if a gain is assumed. C48 verifies that ordinary quadratic work is additive (21α in the chosen example), not multiplicative (α²¹). Together they define a mechanism-selection gate for Proof 26 without changing that proof. C49–C50 show why static elimination and stiffness cannot alone establish the frequency response or causal speed.

## Recommended next implementation

Build a native coupled-cell measurement model with explicit state, port histories, energy ownership and coherent transport. Test the same model against C01–C20 and compare its dynamic response with C22/C25/C28. Only if this succeeds should its response be promoted to a registered boundary operator (C33/C37/C39) and evaluated against the energy/lapse gates (C41–C50). This is a research dependency order, not an assertion that those bridges have already been solved.
