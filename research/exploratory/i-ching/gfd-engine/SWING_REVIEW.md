# Three samples suffice for the chamber, with a clock condition

**Independent audit.** The [single-frequency theorem](SWING.md) passes an alternative exact test. At the *first* ray return time $T$ of a moving isolated linear cell with zero depth penalty, measure the chamber A fraction at times $t,t+T/3,t+2T/3$. For every starting phase, the population variance of these three readings equals $D^2/8$. This is a conditional measurement. The three samples alone do not give the unknown period.

The [I Ching density-register study](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/DENSITY_REGISTER_AND_THREE_SNAPSHOT_THEOREM.md) considers three independently variable columns and a rotational average on eight core amplitudes. Here the three states are time samples of one field. They need not be independent. A two-mode trajectory has snapshot rank at most two regardless of how many times one samples it.

## Independent certificate

Read every entry of the Hamiltonian from the JavaScript engine. For each pair of distinct nonlinear irreducible factors of the characteristic polynomial of $2H$, form the polynomial whose roots are all cross sums of their roots. Within each factor use the distinct unordered index pairs. The verifier computes each polynomial directly over the integers. If $u_k,v_k$ are the two lists of root power sums with zeroth entries the degrees, the cross sums have moments

$$ w_n=\sum_{j=0}^n {n\choose j}u_j v_{n-j}. $$

For the same factor replace this by $(w_n-2^n u_n)/2$ to remove diagonal pairs and duplicates. Newton's identities reconstruct the coefficients. All 36 polynomials, up to degree 99, are irreducible over the rationals. Therefore their roots are distinct and conjugate. This proves transitivity on cross pairs and on unordered pairs within each factor. Unordered pairs suffice because the covariance in the [spectral argument](SWING.md) is symmetric. Exact rational nullspaces also confirm that among energies 1, 2, 5 and 6, only the 1-to-5 chamber block is nonzero between different energies.

If precisely two energies are occupied, a nonconstant chamber signal has frequency index 1 in the first period. For three or more energies only the four rational levels are available. Every subset containing 1 and 5 and at least one other level has gap gcd 1, so the chamber frequency index is 4. A three-point uniform average kills both the first and second harmonics of either index since neither index is divisible by three. This integrates both the signal and its square. Sampling over three returns instead repeats the same ray and reports zero variance.

## A second detector changes the winner

For a unit field define the full density $\rho=zz^\dagger$ and its fluctuation $V_\rho=\langle\|\rho-\bar\rho\|_{\mathrm{HS}}^2\rangle$. Use the whole field here to test the effect of the read. Let $K$ be the integer frequency label with probabilities equal to the powers in distinct occupied energies. The cycle average removes all cross terms, giving

$$ V_\rho=1-\sum_k p_k^2=\Pr(K\ne K'),\qquad L=2\pi\sqrt{v},\quad v=\operatorname{Var}(K) $$

for an independent copy $K'$. In any finite autonomous linear unitary system, $V_\rho/L\le 1/(2\pi)$ for moving periodic rays. Indeed, for $d=K-K'$ the indicator of nonzero difference is at most $d^2$, giving $V_\rho\le 2v$. This suffices for $v\le 1/4$. For $1/4<v<1$ use the sharper integer bound

$$ 1_{d\ne0}\le d^2/4+3\,1_{d\text{ odd}}/4. $$

Opposite parity has probability at most one half, so $V_\rho\le v/2+3/8<\sqrt v$. For $v\ge1$ use $V_\rho<1$. Equality at $v=1/4$ requires two adjacent labels with equal weights. **Every balanced eigenpair ties on its first cycle**, including the pair at energies 1 and 2 whose chamber swing is zero. Thus a squared fluctuation measured on the full density does not single out the Pascal exchange.

## Engine controls

The table uses equal weights on the listed energies. The energy-5 direction is the signed partner of the energy-1 mode. A 48-point reference integrates all relevant harmonics of these trials exactly in ideal arithmetic.

| Energies | Window | $8\operatorname{Var}(a)$, 48 / 3 samples | $V_\rho$, 48 / 3 samples |
|---|---|---|---|
| 1, 5 | First return | 1 / 1 | 0.5 / 0.5 |
| 1, 2 | First return | 0 / 0 | 0.5 / 0.5 |
| 1, 2, 5, 6 | First return | 0.25 / 0.25 | 0.75 / 0.625 |
| 1, 5 | Three returns | 1 / 0 | 0.5 / 0 |

In the third trial the temporal read aliases energies 2 and 5. Their difference is a multiple of three. The full density retains an unwanted coherence while chamber A sees none of that cross block. These tests give no sampling guarantee under intercell coupling, nonlinear contact or an arbitrary time window.

Run `OPENBLAS_NUM_THREADS=1 python -B swing_review.py` with Node, NumPy, SciPy and SymPy.
