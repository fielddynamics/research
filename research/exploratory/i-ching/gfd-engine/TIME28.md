# Does the TIME current select the determinant power?

**Neither of the two free current returns selects α.** The [standing TIME vortex](VORTEX17.md) carries a constant current, so we start it slightly away from equilibrium. A one percent decrease and a one percent increase in field amplitude give return times differing by 0.353 model units. The corresponding volume powers differ by a factor of 27 billion.

## A clock inside the field

Take the resolved periodic pair at zero momentum with unit hopping and contact strength. Multiply the winding −5 solution at μ = 10 by a scalar s at launch. Release it without driving. Read the twelve oriented TIME edges on B₀ using the engine current

$$
J(z)=-2\sum_{i\to j}H_{ij}\operatorname{Im}(\bar z_i z_j).
$$

Stop at the first positive time when J recovers its initial value **with the initial slope sign**. This measures a return of one observable. The full field need not recur. Independently propagate both quadratures of all 21 [contrast inputs](singer27.py) on B₀ through the tangent equation along the moving field. At the stop, project A₁ onto the same contrasts. For this complex transfer K, write V = |det K|² and p = V^(1/21). The comparison uses CODATA 2022 α = 1/137.035999177 after the solve.

| s | Initial J | Return time | Return slope | p | V / α²¹ |
|---:|---:|---:|---:|---:|---:|
| 0.99 | −0.0871421 | 1.253733 | +0.391948 | 0.00223357 | 1.594 × 10⁻¹¹ |
| 1.01 | −0.0906985 | 0.901064 | −0.893847 | 0.000711553 | 5.887 × 10⁻²² |

## Does the signal move its own read time?

The [cyclic symmetry](ROTOR27.md) survives the amplitude change. The relabeling g with digit permutation (0,3,1,2) advances the TIME ring by four edges and fixes every contrast. For ω = exp(2πi/3), the prepared field obeys gz = ωz. Equivariance and uniqueness preserve this relation even during free modulation. Thus the unperturbed projection onto the contrasts vanishes throughout.

Let X and Y embed the contrasts on B₀ and A₁ respectively. Write Φ for the flow and τ for the measured return time of the perturbed launch z + Xu. The nonzero return slope makes the crossing locally differentiable. Differentiating the read gives

$$
D_u\left[Y^T\Phi_{\tau(u)}(z+Xu)\right]_{u=0}
=Y^T D\Phi_{\tau(0)}(z)X
+Y^T\dot z(\tau(0)) D\tau(0).
$$

The second term vanishes since the projected background stays zero. In fact g/ω fixes the base trajectory, preserves J and acts on the inputs as multiplication by 1/ω. The linear variation of J must be invariant under this rotation, forcing it to vanish. The projected transfer commutes with the same rotation, making K complex linear. This supplies a 21 by 21 response. Forming its determinant remains an additional measurement.

## What if a phase reference supplies the tick?

For a standing vortex the common phase turns once in 2π/μ. The [six certified preparations](VORTEX17.md) at μ = 10, 12, 15, 20, 24 and 30 give one-turn geometric powers from 1.55 × 10⁻⁷ to 1.01 × 10⁻⁴. Taking further turns for μ = 10 illustrates how close a chosen clock can come.

| Phase turns | Time | p | V / α²¹ |
|---:|---:|---:|---:|
| 1 | 0.628319 | 0.000101016 | 9.240 × 10⁻⁴⁰ |
| 2 | 1.256637 | 0.00227216 | 2.284 × 10⁻¹¹ |
| 3 | 1.884956 | 0.00751524 | 1.855 |

The third value is within 3% of α per gain, yet the volume overshoots by 85.5%. Absolute phase needs a reference. Replacing H by H + δI rotates every trajectory and its differential by exp(−iδt). The phase period becomes 2π/|μ + δ| when μ + δ is nonzero. Every current and every fixed-time singular value stays unchanged. The standing field alone therefore gives no phase-invariant reason to choose that tick. Other relative clocks remain possible.

Run `OPENBLAS_NUM_THREADS=1 python -B time28.py`. The test halves the event search step cap from 0.02 to 0.01 and tightens integration tolerances. The measured return times agree within 10⁻⁸ and log₁₀ V within 10⁻⁷. As a separate check a complex superposition of all 21 inputs is applied with amplitudes ±10⁻⁵. Each nonlinear release triggers its own return. The centered difference agrees with the tangent prediction to relative error below 6 × 10⁻¹⁰ in both trials.
