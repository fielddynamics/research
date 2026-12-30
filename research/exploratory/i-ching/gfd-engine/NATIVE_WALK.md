# Can occupancy alone follow the octal addresses?

**A single isolated linear cell cannot concentrate all its power successively on the prescribed addresses, even at arbitrary observation times.** Here a vertex pair (a,b) labels one tile in each chamber of the 132-amplitude model. Its occupancy is their summed power. Origin power counts in the normalization. We use the [octal digit schedule](VERTEX_READ.md) solely to score this experiment, after constructing bounds for every address pair.

## Symmetry at the first transition

The first two digits are both 1. They specify 3→4 and 4→5, with paired words 122 and 301. A simultaneous label swap 0↔3 fixes the first word and exchanges 301 with 031. Such swaps preserve H and the contact pairs when the vector origin is transformed by the corresponding tetrahedral orthogonal map. Thus an initially localized 122 launch gives identical powers on 301 and 031 at all times. A unique largest power at 301 is impossible. The tie persists with the symmetric contact and depth terms. The script checks four combinations of those controls in the live solver.

Across the 331 successive changes on the archived walk, 200 requested destinations have at least one companion under permutations fixing the source. Even if an external rule requires the next lower trigram to equal the previous upper trigram, 78 ties remain. This count assumes restarting from each localized source. An evolving superposition need not retain that stabilizer.

## A uniform upper bound with no restart

Set contact and depth strengths to zero. The unitary evolution commutes with chamber swap accompanied by reversal of the vector origin. In each sector s=±1 a tile is the unit column eᵢˢ with its two entries proportional to (1,s). For a launch on eᵢˢ, the entire trajectory lies in the span of successive powers of H on that vector. Projection of eⱼˢ onto this span bounds squared transition amplitude from above for all times.

The script calculates these projections exactly by integer Lanczos recurrence with 2H, verifying orthogonality and termination. The five orbit representatives cover all addresses under tetrahedral permutations. Over all 4,032 distinct ordered pairs both sector bounds are below 0.967. For 122→301 the bound is below 0.326. Orthogonality of the sectors allows any initial chamber ratio.

More strongly choose arbitrary times tₖ, arbitrary normalized initial state and any list of addresses iₖ. Within a sector form the matrix of columns exp(iHtₖ)eᵢₖˢ. The sum of the requested occupancies is at most the largest eigenvalue of its Gram matrix. Each Gram entry is a transition over a time difference, so its absolute value is bounded by the square root of the projection bound above. Reciprocity allows taking the smaller bound between directions. Round the amplitude bounds upward to millionths to form a nonnegative matrix A. With mⱼ the number of occurrences of address j, its repeated-index majorant acts on address-constant vectors by A diag(m). For any positive vector z its largest eigenvalue is bounded by the largest component ratio (A diag(m)z)ᵢ / zᵢ. The script uses integer power iteration to choose z and exact rational comparisons. Taking the larger sector bound gives the following limits.

| Schedule | Exact upper bound on mean power, rounded up | Numerical spectral estimate of upper bound |
|---|---:|---:|
| All 332 archived samples | 0.581782 | 0.398956 |
| Any first visit to each of 64 tiles | 0.582309 | 0.400748 |

The numerical column substitutes the sum of absolute spectral projector entries for the amplitude bound. It agrees with the independent Lanczos projection calculation for the corresponding reachable spaces. Neither column is an achieved power. Bounds apply even to adaptive observation times without interventions. They permit low-power encodings, sign detectors and winner rules on general launches. They do not exclude driven or nonlinear traversal.

Run `OPENBLAS_NUM_THREADS=1 python -B native_walk.py`.
