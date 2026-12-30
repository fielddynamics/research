# Can hidden child dynamics select TIME?

The unforced cell develops signed power and can carry circulation. **Neither observation is sufficient to single out one face.** Equal parent amplitudes can conceal a preference in the initial child data. Relabeling that preference moves the measured response with it.

Run `node autonomy_test.js` or select either autonomy experiment. Both use the 132 coordinates of [the refined cell](MODEL.md), 64 tiles per chamber plus four origin components. They evolve over 0 ≤ t ≤ 6 with samples every 0.05. Set ω = 0 and g = 1 except for the linear control. All initial amplitudes are real. No drive, reset, face phase, externally prepared signed orbit or clock crossing is used.

## An exact obstruction

Let Uₚ permute all three address digits (f,c,u) by the same permutation p, preserve the scalar origin and act on its three polar components by the signed permutation taking tip Sᵢ to Sₚ₍ᵢ₎. The shared-edge Hamiltonian commutes with Uₚ. Relabeling preserves contact pairs, their radii and the vacancy force. These statements also hold for the optional uniform depth operator. The equations have unique evolution below the capacity boundary.

The four translations pₐ(i) = i XOR a are even permutations. They act transitively on faces and preserve the orientation of each [12-edge loop](MODEL.md). If the initial field is invariant under these translations, all four face powers and all four oriented currents stay equal. This is a statement about a single trajectory. It does not depend on averaging over runs. The readout calls face zero TIME.

For each quartet of children, the parent read E† is their sum divided by two. Projection EE† and the detail projector Q = I − EE† commute with every Uₚ. Consequently, exact elimination of initially absent detail preserves the same symmetry. In the linear case the memory term contains

    E† H Q exp(−it Q H Q) Q H E

and each factor respects relabeling. A nonzero initial Qψ can contribute a separate source. The nonlinear runs evolve the entire state directly, so the symmetry argument also applies without assuming a linear convolution. An exact parent history cannot choose a preferred face from translation-invariant full data. Symmetry of only the parent **readout** is weaker.

## Experiment 1 · does signed power pick TIME?

Use either a unit scalar origin or the [GFD64 contrast](reference/gfd64/power.csv) with amplitude

    B(f,c,u) = [0,1,0,−1]_(f XOR c) / 2

and zeros elsewhere. Both start with zero child detail, signed projection and loop current. The origin is invariant under every permutation. The contrast is invariant under translations. Swapping labels 1 and 3 maps the contrast to its global negative while reversing loop orientation on face zero. Current is unchanged by a global sign. Combined with transitivity this forces all four loop currents to vanish for either preparation.

Let a = Σχψ_A and b = Σχψ_B with χ the 24-entry permutation sign of the [64-address atlas](reference/gfd64/atlas.csv). At initial squared norm N the total signed power fraction is (|a|² + |b|²)/(24 N). Its opposite-chamber component is |a − b|²/(48 N). An even translation preserves χ, so signed excitation alone does not break the face symmetry.

| Quantity | Sampled result |
|---|---:|
| Peak detail power from the origin, both chambers | 52.553% |
| Peak signed power from the contrast | 2.106% |
| Peak opposite signed power from the contrast | 0.956% |
| Peak signed power from the origin or linear contrast | below 10⁻²⁵% |
| Largest difference between TetB face currents | below 2 × 10⁻¹⁴ |

The linear signed subspace is invariant, so the uniform-child contrast stays orthogonal to it at g = 0. The nonlinear interaction allows partial excitation. The apparent zero traces coincide in the plot.

There is a stronger exclusion for this contrast. A wholly signed state (αχ, βχ, 0) at N = 8 has |α|² + |β|² = 1/3. The two signed exchange modes have linear eigenvalues 1 and 5. Each chamber has 12 contact pairs with excess energy 4Wₑₓ per pair, where Wₑₓ(r) = −log(1−r) − r − r²/2. Convexity of Wₑₓ(√s) in s gives

    Energy / N ≥ 1 + 12 Wₑₓ(1/√6) = 1.39703821.

The contrast starts at 1.21713947 per norm. Energy and norm conservation exclude a wholly signed orbit even beyond the sampled interval. This bound concerns that preparation. It does not prohibit a signed component accompanied by other modes.

## Experiment 2 · move the hidden child pattern

Superpose (4[u = a] − 1)/8 on the TetB contrast for each a ∈ {0,1,2,3} in turn. A fifth control adds (4[u = f] − 1)/8 instead. Each added quartet sums to zero. All five preparations have identical parent amplitudes, initial norm 11, child detail power 3, equal face powers, zero signed projection and zero currents. The four fixed-label preparations have identical energy by symmetry. The face-following control has a different energy, so it tests symmetry rather than a matched energy response.

The initially hidden difference reaches the parents immediately. The time derivative of the imaginary part of parent B00 is −3/4 for a = 0 and +1/4 for a = 1,2,3. No direct contact force acts on that parent. At t = 1 the four TIME currents in order are −0.15418, +0.55612, −0.94596 and +0.53462. The peak spread over the sampled interval is 1.54606. Every sample satisfies J_f(a) = J_(f XOR a)(0) to numerical precision. The face-following control has equal loops with peak magnitude 0.45196.

A hidden label is already a directional input. The four translated runs are a balanced control, and their responses give equal weight to every face. There is no unique TIME event in the symmetric runs, so no recurring interval or growth-to-clock ratio is fitted here. The [prepared crossing experiment](FIELDS.md) asks a separate question.

## Research and verification

The geometric and transport sources are [Study 19](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/native-transfer) and the prefix projections in [Proof 26](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/proofs/recursive-field-closure-response). The continuous interaction uses the GFD64 placement of the [Study 22](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/aperture-source) vacancy potential. The GFD64 calculations in `current.py` and `trajectories.py` supply the sign modes, energy bound and independent DOP853 reference. The hidden-pattern family is a new control.

The tests check all 24 permutations of the full Hamiltonian at ω = 0 and 1, the pair sets, loop orientation, projected initial states, short-time slopes and step halving. Every signed sample from the standard contrast is compared to the archived DOP853 reference. A measurable loop split for translation-invariant data, or a failure of the predicted permutation under relabeling, would invalidate the symmetry check for this implementation.
