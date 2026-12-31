# Do the coupled TIME faces select opposite characters?

**Both faces retain the same prepared global character. Looking outward reverses the observed winding class on one face.** This geometric reversal carries no evidence of conversion from one global character into the other.

## A shared rotation

Use the [Study 32 address convention](WALK32.md). The rotation R takes each base-four digit through 1 → 3 → 2 → 1 and fixes zero. Set ζ = exp(2πi/3) and label a field by m when z(Ri) = ζᵐ z(i). On each chamber, apply

    (Pₘ z)(i) = [z(i) + ζ⁻ᵐ z(Ri) + ζᵐ z(R²i)] / 3.

Restricting to face zero commutes with R. The 16 TIME tiles consist of a fixed point and five triples, so the three restricted ranks are 6, 5 and 5. In the corner model with all links present, the simultaneous R permutation rotates both surfaces and the positive and negative axial triples. The Hamiltonian respects that permutation. The contact term respects it and a common phase. Uniqueness preserves a pure character on the whole field. As B receives amplitude, its TIME tiles must have the same global character as the input. The conclusion holds for a single isolated cell with this symmetry.

Initialize A012, A031 and A023 in that order with amplitude 0.75/√3 and successive phases 0, 2πm/3 and 4πm/3. The single A012 control instead uses amplitude 0.75 at that tile alone. Use unit contacts, an empty core and 400 samples from t = 0.02 to 8. The mean powers below sum over the TIME tiles of each chamber. The overlap concentration uses [Study 33](PHASE33.md).

| Input | A TIME power | B TIME power | Phase concentration | All 12 rim currents directed, A / B | Both directed | Both directed and opposite outward signs |
|---|---:|---:|---:|---:|---:|---:|
| Single A012 | .113036 | .039112 | .2935 | 0 / 0 | 0 | 0 |
| 0 | .123094 | .045146 | .5546 | 14 / 48 | 0 | 0 |
| +1 | .103971 | .044067 | .8201 | 52 / 35 | 5 | 2 |
| −1 | .103716 | .031920 | .3544 | 22 / 64 | 4 | 0 |

In all three pure launches the largest instantaneous power in any other character on either TIME face was below 1.3 × 10⁻³⁰. The single tile starts with equal powers across all three characters. The integrated chamber transfer includes direct surface links as well as the core.

## Outward winding is constrained modulo three

Inversion reverses the face normal while preserving the oriented area vector of an ordered triangle of tile centers. For the ordered launch triple the oriented area dotted into the outward normal is positive on A and negative on B. The same label sequence therefore runs oppositely when viewed from outside. These three tiles need not have direct hopping bonds between them.

For actual currents use the twelve adjacent tiles in the engine's TIME loop. The listed order is outward-positive on B and outward-negative on A. R advances eight steps along this loop, equivalently minus four. For a pure character the phase increment over four forward steps is −2πm/3 modulo 2π. The principal increments repeat three times by symmetry. Thus whenever all edge phases are defined away from the branch cut, the windings measured outward obey

    w_A ≡ m (mod 3),    w_B ≡ −m (mod 3).

These congruences allow windings with the same sign on both faces. The test checks them whenever every current on a rim has the same sign and magnitude above 10⁻⁸. Even m = 0 yields rim windings ±3, consistent with vanishing circulation inside the axial core. A directed rim, an aggregate signed current, and a core vortex measure different aspects of the state.

Run `node throat34.js`. The tests check geometric orientation, the winding congruences, power decomposition, conservation, the independent Study 33 overlap, and the final single-tile powers against the population track. The first sampled total B power maxima are at 0.46, 0.42 and 0.42 for m = 0, +1 and −1 respectively. All event counts are discrete samples.
