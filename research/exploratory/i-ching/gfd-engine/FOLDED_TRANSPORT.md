# How much of the folded cube can cross a bond?

A resolved port transfers **at most 3/11 of the marked transverse power** to an initially empty cell. The trapped fraction is exact for this launch class at every time and coupling strength in the linear engine. The cap is approached in the weak-coupling limit. Reversing the winding reverses the receiver TIME current while preserving the transferred power.

Use two [refined cells](INTERFACE.md) joined on port 0 with vacancy and depth terms off. Let F be the [isometry from the four folded coordinates](FOLDED.md), H the single-cell Hamiltonian and κT the Hamiltonian block mapping source to receiver. T includes the hopping sign. Start with a unit state Fq in the source. Write ζ = exp(2πi/3).

| Input q, normalized | Energy | Fraction pinned on source | Rate σ | Receiver power at κ = 1, first weak-limit peak time |
|---|---:|---:|---:|---:|
| (1,1,1,1) | 1 | 0 | 1/12 | 0.901378 |
| (3,−1,−1,−1) | 5 | 4/13 | 13/48 | 0.456276 |
| (0,a,b,c), a+b+c=0 | 5 | 8/11 | 11/288 | 0.261368 |

Here “pinned” counts an exact stationary component supported entirely on the source. Further power may remain there. The last column samples the full Hamiltonian at t = π/(2κσ), which need not maximize transfer at κ = 1. The uniform port kills every column of F and transfers zero power at all times.

## Why there is a cap

Use the integer embedding G in folded.py. With D the orthogonal projector onto the **entire** six-dimensional energy-5 eigenspace, let Z project onto ker(T) intersected with range(D). Rational matrix arithmetic gives dimension three and the identity

    D Tᵀ D T x = σ² (x − Zx)

for each of the two energy-5 rows of the table, with x = Fq. The squared norm of Zx is the pinned fraction p. The program obtains Z by finding the kernel of D T on range(D), then verifying the stronger T Z = 0 and checking the resulting Gram matrices exactly. Thus (Zx,0) is an eigenstate of the pair at energy 5 regardless of κ. Unitary evolution conserves its squared overlap. At energy 1 the isolated sign is simple and its normalized T matrix element is 1/12, so no such pinned component exists.

In the limit κ → 0 with τ = κt fixed, the interaction picture retains only coupling between equal isolated energies. This follows by integrating each nonzero frequency difference by parts over bounded τ in the finite matrix evolution. On each active singular pair of D T D the remaining two-state Hamiltonian has off-diagonal σ. At energy 1 use the projector onto that eigenline instead. Therefore

    receiver power = (1 − p) sin²(στ) + O(κ).

At κ = 0.025 the three powers at their respective first weak-limit peak times are 0.999979, 0.691952 and 0.272720. The transverse ceiling 3/11 is about 0.272727. These times diverge as κ tends to zero. Setting κ exactly to zero gives no transfer.

## Early transfer and circulation

Let e₀ be the marked coordinate and U the projector onto the transverse plane q₀ = 0, q₁+q₂+q₃ = 0. Let P read normalized parent amplitudes and origins on the receiver. Direct compression gives

    Gᵀ T G       = 16 e₀ e₀ᵀ + (2/3) U
    Gᵀ Tᵀ T G    = (32/3) e₀ e₀ᵀ + (10/27) U
    Gᵀ Tᵀ Pᵀ P T G = (4/27) U.

For a unit transverse q, Fq = Gq/8. Since receiver amplitude begins as −iκtTFq, the leading coefficients of κ²t² in total receiver power, parent power and receiver folded power are 5/864, 1/432 and 1/9216, respectively. Only 3/160 of the initial transferred power lies in the receiver folded space. A model that keeps only the two four-dimensional sectors misses most of this initial exchange. Retaining all six degenerate energy-5 coordinates per cell is essential to the resonant calculation above.

For q = (0,1,ζ,ζ²)/√3 and κ = 1, direct Taylor expansion of the complete 264-component dynamics gives the receiver TetA TIME loop

    J_A0(t) = −(5√3/1296) t⁴ + O(t⁶).

The two senses of winding are related by exchanging labels 2 and 3. That reflection fixes port 0, reverses the loop orientation and sends the embedded state to its complex conjugate up to global sign. Thus their power curves agree and their TIME currents are opposite at all times. Time reversal makes this loop even in time for either choice. The current can change sign later.

| Time | Receiver power | Receiver A0 current |
|---:|---:|---:|
| 1 | 0.002600264 | −0.001172548 |
| 5 | 0.01922184 | 0.001892148 |
| 25 | 0.1616725 | 0.04179314 |
| 50 | 0.2539587 | 0.05795445 |

Run **python -B folded_transport.py**. The script checks the rational projection identities and the current coefficient, compares both windings in the JS engine against full eigendecomposition at seven times and tests four couplings at the weak-limit peak times. The results concern an open pair with one bond. Additional neighbors can couple to the pinned states.
