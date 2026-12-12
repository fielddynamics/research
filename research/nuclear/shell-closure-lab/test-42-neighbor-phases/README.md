# Test 42 · Relative phase and many-frequency averages

[Task](TASK.md) · [Verifier](verify_phases.py) · [Phase grid](phases.csv) · [Time traces](transients.csv) · [Bounds](results.json) · [Full matrices](full.json) · [Filtered matrices](filtered.json)

## Inputs

Start the [Test 41 star](../test-41-tetrahedral-star/) with an empty receiver and one [eight-ring launch](../test-38-facing-ports/) in each neighbor. The common circular polarization is $z=(1,i,0)/\sqrt2$ in global coordinates. The four complex coefficients $c_j$ multiply this same polarization. The grid has equal initial powers, with phases in quarter turns, fixing the first phase to zero. Port order is $(-,-,+),(-,+,-),(+,-,-),(+,+,+)$. The Hamiltonian remains fixed. The score is evaluated **after** averaging the four layer intensities over time.

## Exact time averages

The general winding input has three complex components per neighbor. Embed the 12 columns of the Test 38 winding map, with the common normalization $1/\sqrt{192}$ taken outside the rational calculation. Let $B_i$ be the row of transfer moments at a particular tip for the $i$th power of the scaled star Hamiltonian. Work separately on the two disjoint frequency sets proved in Test 41.

If $Y_j$ is the row contributed by the full projector at distinct scaled frequency $\lambda_j$, then $B_i=\sum_j \lambda_j^i Y_j$. Stacking rows gives $B=VY$ with the square Vandermonde matrix $V_{ij}=\lambda_j^i$. The infinite-time mean removes terms between distinct frequencies only. Therefore its quadratic form for this tip is

$$Y^\dagger Y=B^\dagger(VV^T)^{-1}B.$$

The entries of $VV^T$ are power sums of the roots, computed exactly by Newton's identities from the saved Test 41 polynomials. The script adds the two sector contributions, averages the tip forms on each layer and divides by 192. The saved four 12-by-12 matrices per interface are rational. The verifier separately reconstructs the restricted mean by numerical eigendecomposition preserving coherence within each eigenspace.

## Results

| Interface | Synchronized step | Largest score in 64 phase cases | Upper bound for all complex coefficients |
|---|---:|---:|---:|
| Full | 0 | 2.350% | 25/41 ≈ 60.98% |
| Filtered | 0 | 0.427% | 1/2 = 50% |

The continuous bounds include unequal initial powers. The finite grid maxima are examples and do not establish the continuous maximum. Synchronous identical launches give zero mean step exactly. The first eight time units also show no step in the synchronized case to numerical precision.

For the four mean intensities $a,b,c,d$, define $J=(c+d-a-b)/2$, $u=b-a$, $v=d-c$, $U=u+v$. These quantities are quadratic forms in the launch coefficients. Exact elimination verifies $U$ positive definite, and $rU\pm J$ positive semidefinite, for $r=5/8$ or $1/2$ respectively. Consequently

$$S\le\frac{J^2}{J^2+U^2/4}\le\frac{4r^2}{1+4r^2}.$$

The signed mean TetB minus TetA core intensity is $a-3b+3c-d=2(J-U)$, strictly negative for every nonzero common-polarization launch in this receiver orientation. The chamber labels refer to the normal signs as in [Test 39](../test-39-released-field/). The receiver remains coupled here. Its isolated time-average theorem is a different experiment.

This leaves room for independently oriented fields. [Test 43](../test-43-polarization/) removes the common polarization restriction. Run **python verify_phases.py** after Test 41.
