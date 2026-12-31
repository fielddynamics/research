# From the I Ching register to a candidate value of G

*Study 35 · Revised synthesis and audit of “Synthesis from I Ching to Gravity G”*

**The 21-gate determinant can be realized exactly in a conservative hybrid.** Its internal directions must include both exchange parities. The numerical comparison with Newton's constant survives a correction to the printed conversion factor. The current GFD simulation does not select the required retention, establish a universal acceleration or derive the radiative multiplier.

## 1. What the register fixes

For paired trigrams (a,b), encode x = a + ωb over the four-element field, with ω² + ω + 1 = 0. Then R(a,b) = (b,a+b) acts by multiplication by ω. The origin and 21 nonzero triples give a fixed function space of dimension 22. Each of the other two R eigenvalues has multiplicity 21.

The 21 hyperplanes have 16 points apiece and intersect pairwise in four points. Centering their indicators by 1/4 gives mutually orthogonal columns of squared length 12. Write G for their span, the mean-zero part of Fix(R). In this article G_N denotes Newton's constant. The alternative contrast space H₀ has a different normal. The squared cosine of its one nonzero principal angle with G is 3/10.

Exchange E acts as x ↦ ω x̄. On projective labels it fixes seven binary points and pairs the other fourteen. Binary coordinate parity on those seven, extended evenly on the other fourteen, yields 14 + 3 + 4. Writing D for the odd quartet gives I_s = I + (s−1)D on G. Its trace is 17 + 4s. Coordinate cycling σ commutes with this grading. The signed cycle has order six. These facts concern the chosen binary coordinates.

The trace ratio (14a + 3b)/(14a − b) equals 17/13 exactly at equal weights for the stated two-weight family with nonzero denominator. Exchange symmetry alone allows many other weights. In general the four odd labels need 4/21 of the total trace weight, which is a weaker condition than equal weights on every gate.

## 2. What the exchange-even target changes

Section 3 of the supplied note defines the destination as **E-even**. This is different from an eigenspace of R. If Z is an orthonormal frame of one rotating R sector, then (Z + EZ)/√2 is an E-even rotating frame. Its σ multiplicities really are (7,7,7).

| σ sector | All gates | E-even gates | E-even rotating destinations |
|---|---:|---:|---:|
| 1 | 9 | 6 | 7 |
| ζ | 6 | 4 | 7 |
| ζ² | 6 | 4 | 7 |

For an intertwiner L with E-even image and an E-odd gate x, Lx = ELx = LEx = −Lx. Thus the rank ceiling is **14** before excluding the pair. It is **13** on Q₁₉, which contains six exchange-odd directions. Both bounds are attained when mixing between labels is allowed, as the joint multiplicities in the [Schur audit](SCHUR35.md) show. If each gate must remain in its own projective triple, the strictly E-even target allows only the seven Fano labels. E sends every other triple to a disjoint one.

There is a direct repair. Keep one real contrast of the three Walsh columns at each of the 19 ordinary labels. Their collective space splits into **13 exchange-even and 6 exchange-odd** directions. Each contrast uses the two conjugate R sectors equally. The two exceptional projective labels have no cyclically fixed rotating partner within their own triple. Their difference is the signed Chinese Pascal shell and their sum is its symmetric partner. The partner chamber supplies destinations for these two. This explains the 19 + 2 construction when label preservation is imposed. If labels can mix, all 21 fit statically in one register using both rotating sectors.

The note's three-sweep formula also checks out for a real three-dimensional model. Rotate by θ/3 between a fixed gate and a rotating-plane axis, cycling the axis by 120° between sweeps. The gate **amplitude** is 1 − 2 sin⁶(θ/6). Square it for power. At θ = arccos √α this gives 0.999135 power on the exceptional pair versus 0.007297 in the bulk. The product fails to commute with σ at that angle.

## 3. Determinant, current and matching

The [explicit hybrid](SCHUR35.md) is a 128-coordinate unitary control. Let x = cos²(gᵢt) and y = cos²(gₜt) denote the retained powers for bulk and throat. Then

    det T_A = cos¹⁹(gᵢt) cos²(gₜt) exp[−iφ(17 + 4s)]
    |det T_A|² = x¹⁹ y²
    −∂φ arg det T_A = 17 + 4s      away from zeros
    J_A→B = gₜ σₓ ⊗ P_pair.

For a normalized pair input in A, the instantaneous outflow is gₜ sin(2gₜt). No bulk input carries this current in the hybrid. In the engine the actual direct map has rank eight. At the gate level 80 of its 101 nonzero entries mix labels. The paired block has eigenvalues −2 and 0. Interference removes the direct symmetric transfer and doubles the signed hopping. The [mesh calculation](DEPTH35.md) checks four depths independently.

**Variational statement.** Fix the mean retained power μ = (19x + 2y)/21. The arithmetic-geometric mean inequality gives x¹⁹ y² ≤ μ²¹, with equality precisely at x = y. This fixes both powers uniquely at that μ. For positive times on the first quarter-turn branch with nonnegative couplings it also gives gᵢ = gₜ. Outside that branch, distinct angles can give equal powers. Requiring equality throughout an interval fixes the magnitudes. Maximizing the determinant is an extra selection principle, and fixing the mean does not predict its value. The unweighted determinant phase ratio survives mismatching the two couplings.

**Native test.** For the isolated linear corner cell, project the return to G_A. Average its 21 squared singular values. The minimum on a grid of 2,401 times through 24 is 0.396707 at 10.38. For a gate projector P the absolute derivative of each input's retained power is bounded by the operator norm of [H,P], here 6.061983. Subtracting 0.005 times that bound gives a lower estimate of 0.366397 between samples, subject to floating-point accuracy. Even the mean is far above α. This test does not address later times or an alternative nonlinear read protocol.

| Time | Mean retained power | Geometric mean / arithmetic mean |
|---:|---:|---:|
| 0.37 | 0.685255 | 0.727707 |
| 1.00 | 0.652723 | 0.714449 |
| 10.38 | 0.396707 | 0.443772 |
| 24.00 | 0.472038 | 0.583659 |

## 4. Physical assumptions and numerical comparison

An electromagnetic identification x = y = α yields α²¹. Combining the volume with the ratio of two grade responses gives the dimensionless candidate (17/13)α²¹ = 1.749755969 × 10⁻⁴⁵. This multiplication requires a physical readout rule. Unitary norm conservation by itself does not equate registration probability to the fine-structure constant. No approximation to α from integer topology was used.

With h = 6.62607015 × 10⁻³⁴ J s, c = 299792458 m/s, mₑ = 9.1093837139 × 10⁻³¹ kg and α⁻¹ = 137.035999177, the conversion factor is

    ℏc/mₑ² = 3.8099464500 × 10³⁴ m³ kg⁻¹ s⁻².

The supplied section 6 prints 3.816503 × 10³⁴. Using that number would give a residual of +1,708.75 ppm with one correction. Recomputing the scale from the constants recovers the reported close agreement.

| Multiplier applied to the tree estimate | G_N in 10⁻¹¹ m³ kg⁻¹ s⁻² | Residual in ppm |
|---|---:|---:|
| None | 6.66647654 | −1,172.18 |
| 1 + α/(2π), once overall | 6.67421905 | −12.13 |
| Twice, sensitivity control | 6.68197056 | +1,149.27 |
| Once per gate, sensitivity control | 6.83097160 | +23,473.86 |

The CODATA 2022 reference is 6.67430(15) × 10⁻¹¹ with relative standard uncertainty 22.47 ppm. The one-factor estimate lies within that uncertainty. The agreement depends on the specified inputs. The simulation does not measure G_N independently. The additional rows probe sensitivity to placement of the factor.

Paper 07 v6 proposes the Schwinger correction once overall. In QED the leading electron anomalous magnetic moment is the Pauli form factor F₂(0) = α/(2π). QED does not universally multiply each electromagnetic amplitude or a gravitational determinant by 1 + F₂(0). Establishing this application requires a specified interaction, an observable and a calculation showing where and how many times the term enters. Selection of mₑ as the mass scale is a separate physical assumption.

## 5. The next test

The [Pascal calculation](PASCAL35.md) eliminates the unresolved sites of the linear corner cell. It gives no frequency where both the onsite energy and the magnitude of the real hopping match for the two channels. The isolated 13-dimensional response survives nonlinear contact, yet three quarters of the leading power sent to neighbors leaves that reduced space. The next step is to resolve the receiving modes and test their frequency-dependent return to the original pair. A native explanation needs an interval of nearly isotropic return, a mechanism for selecting its mean, and a field that produces the same acceleration for independent probes. The [three-neighbor test](TRIAD35.md) addresses the last requirement.

The audit uses the supplied seven-section synthesis, Paper 07 v6 in the research checkout at b732225 (especially “The One-Loop Correction”), the [CODATA 2022 constants](https://physics.nist.gov/cuu/Constants/), and Schwinger's [electron magnetic moment result](https://doi.org/10.1103/PhysRev.73.416). The specific CHAIN.md cited in the attachment was unavailable in the checkout. Its stated distinctions were tested directly where possible. Run synthesis35.py, hybrid35.py and schur35.py for the calculations and data.
