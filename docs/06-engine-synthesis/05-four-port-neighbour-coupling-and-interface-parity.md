# Four-port neighbour coupling and interface parity

*GFD engine synthesis · Research note 05 · Historical DFP + current GFD*

![Four-port neighbour coupling and interface parity](../diagrams/engine-synthesis/05-neighbour-interfaces.svg)

## From interface compatibility to transport

The original interface-parity tests propose four channels on each triangular face, phase-locking through matched states and flux conversion to angular momentum. Equal channel counts permit a four-dimensional interface map, but do not select the map or force phase alignment. Two four-component unit-phase patterns can be orthogonal. A triangle admits continuous fields and arbitrary basis functions; the four medial children are a particular geometrically natural choice, not a universal channel-capacity theorem.

The modern geometric interface provides a concrete alternative: in the overlapping corner-origin model, the common midplane is a hexagon of area $2/3$ of either triangular cross-section. The normalized tile overlap matrix is

$$W=\frac19\begin{pmatrix}0&2&2&1\\2&0&2&1\\2&2&0&1\\1&1&1&6\end{pmatrix}.$$

It has rank four. The exact rank-one central-mediated branch is $W_c=vv^T/54$ with $v=(1,1,1,6)^T$. The remainder transmits winding modes. Isolating $W_c$ is a physical filtering hypothesis, not a consequence of full overlap alone. On a reciprocal diamond bond use $H_{ji}=-\kappa F_j W F_i^T$, $H_{ij}=H_{ji}^\dagger$. Norm transfer is the antisymmetric current $J_{i\leftarrow j}=2\operatorname{Im}(z_i^\dagger H_{ij}z_j)$ (dimensionless Schrödinger dynamics). The current ledger gives a genuine transport test.

## Packing constraints

Four exact tetrahedral directions cannot be selected from twelve equal FCC tangent contacts; those contact dot products are half-integers, not $-1/3$. Four prescribed regular contacts permit at most eight rigid equal tangent neighbours under the corner-first theorem. In the overlapping diamond model there are four direct bonds, twelve second-shell origins and 28 overlapping envelopes (including both first and second shells). They are different neighbour relations. In a face-bisector alternative the separation $d=2R/3$ follows from the face inradius $R/3$; this is not the same interface as the existing corner-origin $d=R$ model.

**Next:** construct all neighbour-to-face coordinate maps in each geometry; compare full, central-only and alternative rank-preserving transfer operators under detuning. Require a conservative local ledger and test phase coherence without a common imposed phase. [Modern interface](../../research/hadamard-null-cone-vortex-flywheel/HADAMARD_FLOWER_LATTICE.md) and [optical resonator](../../research/hadamard-null-cone-vortex-flywheel/OPTICAL_FOUR_PORT_RESONATOR.md).

## Proof alignment — November 2026

The proof catalogue now settles part of what this note treats as open. Engine tests and proofs are different kinds of evidence: a historical `PASS` checks the engine against its own criteria, while a proof package establishes a statement under stated premises, often machine-checked in Lean.

| Established | Proof |
|---|---|
| A registered field object meets its NET Field through exactly four leading channels, one temporal (clock, the lapse) and three spatial (free fall), with tides at $(s/r_J)^3$. The 1 + 3 count is generic; the tetrahedral content is how the four faces read the ports, with TetA and TetB chiral leaks cancelling. | [sst mountain scale](../../proofs/sst-mountain-scale/) |
| The settled four-face response has the rank-3 cross-face susceptibility $Dq=P/(1+R)-zz^T/[R(1+R)^2]$, a concrete interface target for the transfer operators above. | [collective tetrad settlement](../../proofs/collective-tetrad-settlement/) |
| Circulation on the stellated octahedron runs through the Field Origin: with the octahedron removed, nothing circulates on that graph. | [vortices of the stellated octahedron](../../proofs/vortices-of-the-stellated-octahedron/) |

## Historical test traceability

The following 10 selected classes are assigned to this note. Source links point to the pinned DFP commit; this is a source-based synthesis, not a fresh execution report.

- [test_interface_parity_triads.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/geometry/test_interface_parity_triads.py): `VertexChannelMismatch`, `MedialSubdivisionUniqueness`, `TriadToChannelMapping`, `SubdivisionCountMustEqualK`, `EntropyFreeCondition`, `TotalTriadCount`, `PhaseLockingMechanism`, `LinearToAngularConversion`, `ElectricFieldEmergence`, `CoherentRotationValidation`.

[Full test crosswalk](../../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [Synthesis home](README.md)
