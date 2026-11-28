# The paired-field electromagnetic architecture

*Gravity Field Dynamics · Research synthesis · 28 November 2026*

**Research question.** How do the four coupled TetA/TetB Triforce face pairs organize the circulation, phase, field response and recursive registration of a single field object?

The eight constituent face vortices remain in the inventory. The four corresponding face pairs are the natural indexing architecture for the interactions. This volume puts the existing geometry, native linear H36 dynamics, complex coupling polynomial, Clifford formulation of electromagnetism and SST action in one reading order. It does not introduce a replacement engine or modify any numbered proof.

![Research map](figures/research-map.svg)

## Reading path

| Chapter | Subject | Main result |
|---|---|---|
| [01 — Foundations and geometric dictionary](chapters/01-foundations-and-dictionary.md) | Four pairs, eight faces, 16 and 64 paired addresses | Separation of geometric, dynamical and spectral coordinates |
| [02 — Paired-face Hamiltonian](chapters/02-paired-face-hamiltonian.md) | Common and difference amplitudes | Exact 17+19 decomposition and rank-one cross-port-side blocks |
| [03 — Origin resonance and readout](chapters/03-origin-resonance-and-readout.md) | Resolvents and reduced chains | 3+12 visible dimensions, 21 invisible, equal static response |
| [04 — Chamber exchange and charge](chapters/04-exchange-and-charge.md) | Dark modes and electric charge candidates | Five exact exchange doublets; distinction from conserved charge |
| [05 — Polar, axial and TIME-face dynamics](chapters/05-polar-axial-and-time-face.md) | Phase, scalar and directional response | Exact slow interference of selected modes; symmetry of face designation |
| [06 — Clifford, spinor and Maxwell bridge](chapters/06-clifford-spinor-maxwell.md) | Signed transport, gauge, SST medium | Reciprocal duality and geometric phase; physical mapping remains open |
| [07 — Neighbours and recursive settlement](chapters/07-neighbours-and-recursive-settlement.md) | Four-port interaction, boundary ledger, radiation | Leading transfer rank, recursive response and observation programme |
| [08 — Constants, charge assignments and backreaction](chapters/08-constants-and-backreaction.md) | α, G, a₀, gauge groups | a₀ through G's derived formula (α¹⁹), local coupling caveat |
| [09 — Research agenda](chapters/09-research-agenda.md) | Exploratory work packages | Next experiments and algebraic questions without imposed outcomes |

## Evidence and reproducibility

- [Verification and claim register](VERIFICATION.md): each major claim, method and its scope.
- [Source register](SOURCES.md): upstream source locations and known blob identities.
- [Original EM studies](studies/algebraic-exploration/README.md): all twelve task documents, earlier verifier, data and diagrams.
- [Prior exploratory laboratory](studies/exploratory-field-dynamics/README.md): all 50 experiments, recorded observations and figures, with a standalone native fixture.
- [Original paired-face studies](studies/paired-face-dynamics/README.md): the three detailed derivations and exact symbolic verifier.
- [New synthesis tests](tests/test_paired_synthesis.py): independent numerical and exact-algebra cross-checks.

From this directory:

```sh
python -m pip install -r requirements.txt
python studies/algebraic-exploration/verify_algebra.py
python studies/paired-face-dynamics/verify_paired_faces.py
python -m pytest tests -v
python -m pytest studies/exploratory-field-dynamics -q
python plot_synthesis.py
```

## How to read the status labels

**[T]** exact algebraic identity or theorem under stated hypotheses. **[D]** result of a specified dynamical model (including exact calculations on that model). **[E]** exploratory physical interpretation or identification. **[B]** external benchmark, not a GFD derivation. Mathematical and computational confirmation is not experimental confirmation of the physical theory.

The inherited H36 is linear and dimensionless; the separate Stage VII model is weighted and nonlinear. No new hopping weights, physical clock, electric charge unit, electromagnetic field-strength map or gravitational normalization are inferred by simply equating counts. The three-sweep theory is an organizing lens, not imposed on the observed trajectories.
