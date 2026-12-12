# Test 10 · Do other third-turn assignments rescue the opposite corners?

**Post hoc mathematical diagnostic · Central-value mismatch, experimentally inconclusive**

[Integer certificates](certificates.csv) · [Uncertainty and result](witness.json) · [Python](verify_third_turn.py)

## Hypothesis

Relax the full tetrahedral permutation symmetry of [Test 09](../test-09-tetrahedral-phase/). Keep only proton–neutron exchange symmetry of the quadratic readout. Could other assignments of the three rotation characters then reproduce tin? This is a complementary test. Test 09 permits arbitrary phases with stronger response symmetry. Here the response is less restricted but phases are third turns.

## Method

Keep the same product inputs and divide each experimental residual by its fixed $CH$ as in [Test 08](../test-08-exchange-bound/). Allow the four individual neighboring shells to select their phases independently from $1,\omega,\omega^2$ with $\omega=e^{2\pi i/3}$. Even neighbors with the same shell index can now receive different phases. Removing one common phase by applying the same diagonal basis change on both species preserves exchange symmetry. This leaves $3^3=27$ assignments.

Let $p_{ij}$ be the normalized response of corner $ij$, with minus for a hole and plus for a particle, proton first. Assume a single Hermitian readout $0\le E\le I$ commuting with the swap $S$. Define the rejected weight $q_{ij}=1-p_{ij}$. After examining the four known residuals, a numerical search for separating linear combinations suggested the following simple integer test. Its selection was data-guided. The bound below is checked independently of that search.

$$T=q_{+-}-q_{--}-2q_{-+}=p_{--}+2p_{-+}-p_{+-}-2.$$

### Conditional proof

For the three normalized product-state projectors $\rho$ set

$$V=\rho_{+-}-\rho_{--}-2\rho_{-+},\qquad W=(V+SVS)/2.$$

Then $T=\operatorname{tr}[(I-E)W]$. For any one assignment, the largest possible value of $T$ equals the sum of the positive eigenvalues of $W$. The orthogonal projection onto those eigenvectors commutes with the swap and realizes that maximum as the rejection operator.

There is at most one positive eigenvalue. On the symmetric subspace the positive term is rank at most one. On the antisymmetric line every product input has squared weight at most $1/2$. The $-+$ input has middle amplitudes of moduli $\sqrt{(10/11)(21/22)}>0.9$ and $\sqrt{(1/11)(1/22)}<0.1$. Its antisymmetric weight exceeds $(0.9-0.1)^2/2=0.32$, so its doubled negative contribution dominates.

**Certificate.** For every assignment the verifier truncates real and imaginary components to multiples of $1/D$ with $D=10^7$, using integer square roots of rational quantities. Each vector changes in norm by less than $4/D$. The operator norm error of $W$ is bounded by $4(2+4/D)(4/D)<0.00000321$. Swap averaging cannot increase the bound. In Gaussian integer arithmetic the script verifies all four leading principal minors of $2D^2(0.2973 I-W_{\rm truncated})$ are positive. Sylvester's criterion and the error bound give

$$T<0.29731$$

for the exact model in all 27 cases. The CSV records the four integer minors for each case. The floating-point diagonalization is a cross-check.

## Observations

| Quantity | Dimensionless value |
|---|---:|
| Largest eigenvalue found across assignments | 0.297271 |
| Certified upper bound | 0.297310 |
| Required by AME2020 central values | 0.316804 |
| Excess above certified bound | 0.019494 |
| Standard deviation assuming independent masses | 0.136578 |
| Upper bound on standard deviation allowing correlations | 0.208090 |
| Required after increasing Cd-132 mass excess by one reported uncertainty | 0.198002 |

The measurement calculation combines signed coefficients on each shared mass before propagating [AME2020 uncertainties](../data/ame2020-tin-uncertainties.csv). The coefficient of the Cd-132 term is doubled in this diagnostic. No baseline or model uncertainty is included.

## Findings

No reassignment of the third turns fits these three central values exactly within the defined class, even allowing the best exchange-symmetric readout for each assignment. The empirical excess is only about 0.14 of the independent-mass uncertainty estimate. The inequality is a mathematical statement. The measurements do not establish a significant violation. Passing the inequality would also be insufficient to establish a fit to every corner.

## Summary

Changing the phase labels alone has no exact central-value solution here. This test cannot exclude the broader exchange-symmetric model experimentally. The [N = 80 check in Test 09](../test-09-tetrahedral-phase/) is particularly useful because it avoids Cd-132 entirely, at the expense of a stronger symmetry assumption.

## Reproduction

From the lab root run **python test-10-third-turn-bound/verify_third_turn.py** after Test 09. NumPy provides the secondary numerical eigenspectrum. The integer certificate uses Python's standard library.
