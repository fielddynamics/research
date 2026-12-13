# Test 93 · What survives when occupied slots interact?

[Proof 32](../../../../proofs/shell-reflection-obstruction/) · [Test design](TASK.md) · [Derivation in Python](two_shells.py) · [Plot](two-shells.pdf) · [14 checks](checks.txt) · [All scores](scores.csv)

**Finding.** A new cubic term separates silicon-28 and sulfur-32 algebraically. Its coefficient learned from other elements supplies only 0.000256 MeV of the 2.099223 MeV separation required after the fixed symmetry contribution. On the 1,732 standard Test 86 targets, mean absolute error increases from 0.311398 to 0.313969 MeV.

**A stronger test.** After comparing several alternatives on the original six targets, a projected bilinear term plus a raw cubic term looked promising. Even with the best choice of coefficients, the six-target maximum error of 0.191288 MeV grows to 0.705332 MeV when one common pair of coefficients must serve both shells. Allowing all seven symmetry classes of frequencies to carry independent signed weights still leaves a sharp error floor of 0.235917 MeV. This result concerns the specific linear combination in §3, with the symmetry coefficient fixed at 23.29 MeV.

[![Pair residuals and the frozen six-target fit](two-shells.png)](two-shells.pdf)

## 1 · Making the occupied background visible

In [Test 92](../test-92-cube-reflection/) the energy term was bilinear in the proton and neutron prefix vectors. Its mixed difference selects one matrix entry. Here $b_p$ occupies the first $p$ pair slots, numbered from zero, and $L=K-\mathrm{diag}(K_{ii})$ sets the diagonal of the symmetric response matrix to zero. A shared slot interacts with the other occupied slots of both species,

$$C(p,q)=\tfrac12(b_p\odot b_q)^T L(b_p+b_q).$$

The sign and magnitude of its MeV coefficient are empirical. The primary choice uses $K=Y^T(Q-P)Y$, where $Y$ is the earlier [cube transfer](../../../hadamard-null-cone-vortex-flywheel/closure-audit/electron-hadamard/CUBE_READ.md) at time $3\pi/2$, $Q$ averages the simultaneous turn and $P$ retains the uniform component. The raw and flat controls use $Y^TY$ and $Q-P$. The count control gives every off-diagonal entry weight $1/64$. The π control reorders the projected matrix by first visits as in Test 92. This ordering uses all 64 addresses.

**Lemma.** Within one sector, take the backward mixed difference of $C$ with unit step in both pair counts. For $p=q=i+1$ the result is $\sum_{j<i}K_{ij}$. For $p\ne q$ it is $K_{p-1,q-1}/2$.

**Proof.** The shared prefix ends at $\min(p,q)$. For $p<q$, increasing the longer prefix changes the second factor only. Increasing the shorter prefix then selects one row. Symmetry covers $p>q$. For $p=q=i+1$, write $b_p=b_i+e_i$. The two equal corners differ by twice the old-slot sum. Each mixed corner contributes half that sum above the old corner. Subtraction leaves the claimed single sum. This verifies all 4,096 entries for each kernel before sector resets. In the forecast, odd counts and sector resets follow Test 86 exactly.

For Si and S the new slots are 6 and 7. Swapping two nonzero symbols swaps 012 with 013 and preserves the set of earlier slots 0 through 5. In the standard layout, the earlier background terms therefore cancel between these two steps. The difference is precisely $-K_{76}$, about −0.005644416 for the projected kernel. The extra background breaks the equality from Test 92. Its held-out slope of −0.045363 MeV yields +0.000256 MeV. Matching this one contrast in isolation would require about −371.91 MeV per unit. The π layout has a different background and gives +0.054730 MeV with its own held-out slope.

## 2 · What fitting the first six answers permits

Order the reflected pairs as Ne–Ca, Mg–Ar, Si–S. For each pair subtract the symmetry contribution from the observed difference of the two four-corner contrasts. Call the three residuals $d$. With a freely chosen common correction for each reflected pair, its two errors can be centered at opposite signs by choosing the midpoint. For a matrix of additional directions $X$ the exact optimum is

$$E_*=\tfrac12\min_\beta\|d-X\beta\|_\infty.$$

For one nonzero direction $v$, the bounds for a given error define three intervals for its slope. Pairwise intersection suffices for joint intersection. This gives the maximum of $|v_i d_j-v_j d_i|/[2(|v_i|+|v_j|)]$. For two independent directions use their cross product $w$ and the sharp expression $|w^Td|/(2\|w\|_1)$ from Proof 32. The [rational certificate](certificate.py) encloses each entry using the cube's Taylor bounds. With the signs fixed, each ratio of multiaffine functions is monotone or constant in one coordinate at a time, so checking all box corners suffices. A separate linear program checks the optima.

| Fixed symmetry and free pair midpoints | Best worst-case error on six, MeV |
|---|---:|
| Original shell reflection | 1.280584 |
| Projected bilinear alone, Test 92 | 1.049611 |
| Projected cubic alone | 0.901394 |
| Raw cubic alone | 0.842450 |
| Uniform count cubic alone | 0.661245 |
| Projected bilinear plus raw cubic | 0.191288 |

[All slope combinations and error intervals](bounds.csv). The two-term comparison was exploratory, prompted by the single-term results. The six-target coefficients −244.168 and −194.677 MeV use the answers. In contrast, Test 86's held-out band containing Si and S fits +1.408 and −2.385 MeV respectively. The unweighted count control also beats the primary cubic on this six-target optimization. Fitting capacity and transfer to other elements are separate tests.

## 3 · Two-shell theorem

Use the ten even $Z=N$ targets from Ne-20 to Ni-56, Test 86's original prefix order and the fixed symmetry contribution. Keep all three original reflected pairs, adding Ti-44 minus Ni-56 and Cr-48 minus Fe-52. This gives five residuals in MeV.

| Pair | Required residual | Six-target fit carried forward |
|---|---:|---:|
| Ne–Ca | 2.561168 | 2.178592 |
| Mg–Ar | 1.624620 | 1.242045 |
| Si–S | 2.099223 | 2.481798 |
| Ti–Ni | 1.050705 | −1.223486 |
| Cr–Fe | 0.030441 | −2.817540 |

[Pair data](pairs.csv). Freezing both six-target slopes forces an error of at least 1.423991 MeV on one of Cr or Fe even with a freely chosen midpoint. Fitting both slopes to all five pairs instead gives a sharp optimum in [0.705331836, 0.705331849] MeV. Pairs 1, 2 and 5 provide the lower certificate. A single feasible slope pair provides the upper certificate. The AME2020 records overlap at shell boundaries and the model design has seen these data. This is a retrospective challenge.

### Allowing independent spectral weights

Consider the following larger model family.

1. An arbitrary common correction within each reflected pair.
2. A projected bilinear response and a raw occupied-background cubic response, with independent real Walsh multipliers for the two terms.
3. Each multiplier is constant under permuting the three digit positions and simultaneously permuting the three nonzero digit labels. The same rule applies to both shells.

The resulting seven classes include the uniform word, one nonzero symbol occurring one, two or three times, two types and a zero, two types with one repeated, and three distinct types. The actual cube ties three of those weights together. Allowing seven independent signed weights for each term enlarges the family.

**Claim.** For the five predicted residual differences $x$, every such rule satisfies

$$-x_1-2x_2+4x_3+2x_4+x_5=0.$$

**Proof.** Let $H$ be the unnormalized 64-point Walsh matrix and $H_S$ its columns in class $S$. For each class form $H_S H_S^T$. For the projected bilinear term apply $3Q$ and take the diagonal. For the raw cubic term take the strict lower row sums from §1. At the ten positions 4 through 13, take the five reflected differences of both vectors. This constructs two integer matrices with seven columns each, scaled by 192 and 64 respectively. The constant projection drops out of bilinear differences. Both matrices are [printed in full](two_shells.txt). Left multiplication by $w=(-1,-2,4,2,1)$ gives zero on every column. The concatenated matrix has exact rank four, so its column space is the entire hyperplane $w^\perp$.

With tabulated masses, $w^Td=4.718333702358462$ MeV. Each pair discrepancy is bounded by twice the largest individual error. Thus

$$E_*\ge \frac{|w^Td|}{2\|w\|_1}
=\frac{2786364548674081}{11810799000000000}
\ \mathrm{MeV}\approx 0.235916685\ \mathrm{MeV}.$$

Equality follows by setting each pair discrepancy equal to $2E_*$ times the sign of its weight. The residual after this subtraction lies in the column space. The verifier solves for a witness over the rationals. If each input mass changes by at most its quoted standard uncertainty, the triangle inequality bounds the change in this optimum by 0.002597975 MeV. This is a deterministic sensitivity bound.

**Scope.** This theorem allows adjustments to all 14 multiplier coefficients in the specified two terms. It excludes neither alternative address orders nor projected cubic interactions, other nonlinear terms, a free symmetry coefficient, or shell-dependent weights. The original PDF's signed-model theorem has different premises. For any candidate extra contribution $u$ to the five residuals, reaching 0.2 MeV requires $|4.71833370236-w^Tu|\le4$ MeV. A nonzero dot product is necessary. Predictive use also requires an independent coefficient and a benchmark.

## 4 · Forecasts on other elements

The primary evaluation exactly reuses [Test 86](../test-86-three-neighbor/) masks, steps, symmetry coefficient, training-only Wigner fit, odd-count averaging and three measured neighbors. Fit the sharing and additional coefficients jointly by absolute loss within training folds. The separate [Test 91](../test-91-boundary-transfer/) check uses 1,915 AME2016 training squares, estimates the base coefficients from the earlier data, and scores the same 46 later targets with three earlier neighbors. Only three of the 46 have the original lower-left square. These tests reuse inspected data, and the forecasts share input masses.

| Total binding MAE, MeV | Step two, 1,732 | Through A = 192, 1,410 | All shapes, 1,957 | Later evaluation, 46 |
|---|---:|---:|---:|---:|
| Shell sharing | 0.311398 | 0.343689 | 0.403327 | 0.433718 |
| Add projected cubic | 0.313969 | 0.343977 | 0.405413 | 0.432845 |
| Add π first-visit cubic | 0.313303 | 0.343862 | 0.404811 | 0.436236 |
| Add projected bilinear and raw cubic | 0.323480 | 0.345792 | 0.413795 | 0.429100 |
| Add inverse-mass Wigner control | 0.310289 | 0.342580 | 0.402675 | 0.433948 |

The projected cubic improved 852 of 1,732 forecasts and worsened 880. The inverse-mass control adds a slope on $-|N-Z|/A$ before differencing. It slightly improves the full benchmark but worsens the six-target and later-evaluation errors. Retain the shell-sharing reference. No tested oscillator extension improved both broad comparisons.

[Forecast errors](errors.csv) · [Six cases](six.csv) · [Earlier-mass transfer](transfer.csv) · [Fitted coefficients](fits.csv) · [Full scores](scores.csv) · [Plan](TASK.md)

## Reproduce

Use Python with NumPy, SciPy, SymPy and Matplotlib. From this directory run

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B background.py
python3 -B certificate.py
python3 -B two_shells.py
python3 -B -m unittest discover -v
python3 -B plot.py
~~~

The scripts use repository inputs from Tests 86, 91, 92, the cube study and Proof 32. The original 40 proof checks remain separate from the 14 follow-up tests.
