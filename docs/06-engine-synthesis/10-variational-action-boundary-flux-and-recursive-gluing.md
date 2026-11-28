# Variational action, boundary flux and recursive gluing

*GFD engine synthesis · Research note 10 · Historical DFP + current GFD*

![Variational action, boundary flux and recursive gluing](../diagrams/engine-synthesis/10-boundary-gluing.svg)

## Original mathematical tests

The historical variational/exterior-calculus module includes plane-wave Euler–Lagrange and Noether examples, discrete $d_1d_0=0$, facewise Stokes, Hodge positivity, ADM constraint counts and simplified boundary matching. These are good reusable mathematical controls, but the examples do not jointly derive SST. For instance, the boundary example uses $\phi_L=A\sin(kx)$ and $\phi_R=B\sin(k(x-L))$ with $A=B=1$ and $k=\pi/L$; at $L/2$ the values are +1 and −1, giving continuity error 2 although the derivatives vanish. Treat this as a diagnostic to rerun, not a silently corrected test. The Hodge test examines positivity rather than a complete dual-complex star-square identity; the Bianchi test sets an identity flag. The boundary consistency example stipulates equal values and fluxes.

## Generalized closure

In a static potential problem, introduce $A(\nabla\Phi)=\mu(|\nabla\Phi|/a_0)\nabla\Phi$ and a variational energy with density $a_0^2F(|\nabla\Phi|^2/a_0^2)/(8\pi G)+\rho\Phi$, where $F'(y)=\mu(\sqrt y)$. Stationarity yields $\nabla\cdot A=4\pi G\rho$. For a domain $D$ with prescribed boundary trace $f$, define the minimized functional $W_D[f]$. Its variation is the conormal flux, and under constant shifts $W_D[f+C]=W_D[f]+CM_D$ when the owned source mass $M_D$ is fixed. This is an additive source-charge record, not a derivation of ADM or microscopic mass.

For disjoint interiors and shared boundary traces, the parent functional composes by partial minimization over child interface traces. Boundary fluxes cancel across a shared interface when the stationary matching conditions hold. This makes nested local registration compatible with a nonlinear continuum law without reopening each interior. It does not reduce a nonlinear boundary functional to one scalar mass in every environment. In the static case, overlap ownership is now resolved by the mountain-scale proof (below). Moving boundaries and binding energy require further dynamics.

**Next:** verify orientation signs, $d^2=0$, the actual dual Hodge complex, and discrete integration by parts on a multi-cell mesh. Compare direct minimization to hierarchical gluing with nonconstant boundary data. Keep static energy consistency distinct from the time-dependent tensor and gauge completion. [Modern unified action](../../research/unified-closure-action/unification/UNIFIED_CLOSURE_ACTION.md).

## Proof alignment — November 2026

The proof catalogue now settles part of what this note treats as open. Engine tests and proofs are different kinds of evidence: a historical `PASS` checks the engine against its own criteria, while a proof package establishes a statement under stated premises, often machine-checked in Lean.

| Established | Proof |
|---|---|
| The static energy above is proved $C^2$ and strictly convex with unique Dirichlet solutions; $F(y)=y-2\sqrt y+2\ln(1+\sqrt y)$ is the unique normalized kinetic function. | [aqual energy functional](../../proofs/aqual-energy-functional/) |
| The quasi-static field equation is derived from the covariant SST, so the static functional is the action's weak-field limit, not a separate postulate. | [sst quasi static limit](../../proofs/sst-quasi-static-limit/) |
| Least-energy registration is exactly balayage, with the energy splitting exactly; nested envelopes telescope ($B_kB_j=B_k$); and overlapping closure spheres are handled by ownership, the overlap accounting rule this note calls for. Moving boundaries and relativistic composition remain open. | [sst mountain scale](../../proofs/sst-mountain-scale/) |
| The closure boundary itself is located from the field: the stagnation saddles at $\pm r_J$ and the critical level $E_c=-\tfrac32GM/r_J$. | [closure surface](../../proofs/closure-surface/) |

## Historical test traceability

The following 8 selected classes are assigned to this note. Source links point to the pinned DFP commit; this is a source-based synthesis, not a fresh execution report.

- [test_variational_exterior_calculus.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/calculations/field_theory/test_variational_exterior_calculus.py): `EulerLagrangeConsistency`, `BoundaryTermMatching`, `NoetherCurrentConservation`, `ExteriorDerivativeNilpotency`, `StokesTheorem`, `HodgeStarConsistency`, `BianchiIdentity`, `FieldClosureBoundaryConsistency`.

[Full test crosswalk](../../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [Synthesis home](README.md)
