# Does the TIME winding route the 21 contrasts?

**The preferred direction changes with read time and survives reversal of the current.** At unit time even an optimally chosen 21-cycle could carry at most 15.24% of projected power on either circulating background. The prepared winding supplies no serial mechanism for the determinant in this test.

## Reverse the carrier and exchange the endpoints

Use the [standing vortex](VORTEX17.md) at μ = 10 and its complex conjugate, with windings −5 and +5. Use the [same cyclic projection](ROTOR27.md) and the [Singer frame](singer27.py) Q at B₀ and A₁. Evolve all 42 launch quadratures under the full 528-dimensional real generator, projecting only at the detector. The combined digit and phase rotation makes the projected map complex linear. The measured conjugate block has Frobenius norm below 5 × 10⁻¹⁵.

Write G(z) = J S(z), where S is the symmetric real Hessian and J maps (x,y) to (y,−x). Complex conjugation R maps (x,y) to (x,−y). Since S(conj z) = R S(z) R and RJ = −JR, the quadrature swap W = RJ obeys

    G(conj z) = W G(z)ᵀ W.

Exponentiation preserves this identity. The real embedding of Q on both quadratures intertwines the swaps. On a complex-linear block the swap acts as i times conjugation, turning the real adjoint into the complex transpose. Thus at every time

    K(conj z, B₀ ← A₁) = K(z, A₁ ← B₀)ᵀ.

Numerical errors in this relation stay below 2 × 10⁻¹⁴ in Frobenius norm. The identity exchanges the endpoints. At fixed endpoints the two sites still have vastly different carrier densities after current reversal.

## Which edges carry power?

Sum |Kᵢⱼ|² over i = j + s modulo 21 and divide by ‖K‖²_F. Forward and reverse use steps +1 and −1. The best step maximizes this share among the 12 steps coprime to 21. The last column bounds **every** ordering in this frame by maximizing assignment weight with diagonal entries forbidden. Allowing several disjoint cycles makes this an upper bound.

| Time | Winding | Forward | Reverse | Best step | Best share | Any cycle ≤ |
|---|---:|---:|---:|---:|---:|---:|
| π/5 | −5 | 4.407% | 4.131% | 5 | 6.235% | 15.48% |
| π/5 | +5 | 4.407% | 4.132% | 5 | 6.238% | 15.48% |
| π/4 | −5 | 3.944% | 5.081% | 5 | 6.398% | 16.76% |
| π/4 | +5 | 3.944% | 5.081% | 5 | 6.401% | 16.77% |
| 1 | −5 | 3.701% | 4.935% | 19 | 6.023% | 15.24% |
| 1 | +5 | 3.699% | 4.935% | 19 | 6.022% | 15.24% |
| 1 | Vacuum | 4.533% | 4.533% | 5, 16 | 4.721% | 20.62% |

## Short-time obstruction

Let B = 36 Qᵀ H[A₁,B₀] Q. Contacts act within chambers and miss every row and column of the direct link at their respective ends. Consequently the first two transfer coefficients coincide with those of the co-rotating vacuum. The first is −iB/36 and the second is real. Integer arithmetic with √192 Q gives a symmetric B with 233 nonzero entries. Both prescribed directions carry 33/854 of leading power. Since even a single diagonal amplitude has a nonzero first derivative, analyticity excludes an exact 21-cycle times a diagonal except possibly at isolated times.

Let D(t) denote forward power minus reverse power before normalization. The quadratic term vanishes by symmetry and the cubic term by relative phase. Time reversal gives D(conj z,t) = D(z,−t) at fixed endpoints. Numerically the generator powers give

    D(t) = 0.2333279306 t⁴ ± 0.00001503114 t⁵ + O(t⁶),

with plus for winding −5. The first observed bias is even under current reversal.

## Blocking a return

As a separate control, feed the measured output back to B₀ in the same labels after each hop. For each j zero column j at every hop and compare the squared Frobenius norm of the 21st power with its unblocked value. Exact integer powers of B give a nonzero coefficient at order 42 for every blocked power, with minimum leading ratio 0.00065852. At time one the minimum ratios are 0.001579 and 0.001560 for winding −5 and +5. The forced shift C gives zero in all 21 trials, as would a determinant with a missing column. This feedback requires external reinjection. These tests leave open a separate collective detector or a different carrier.

Run `OPENBLAS_NUM_THREADS=1 python -B winding28.py` for both directions, vacuum, the forced control and a dense exponential cross-check at time one.
