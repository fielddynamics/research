# Test 13 · Isolating the mixed proton–neutron signal

**Completed. Exact cancellation and a complete basis on the evaluated grid. The new mass trials miss the transfer criterion.**

[Plan](../PROTOCOL_11_15.md) · [Verifier](verify_asymmetry.py) · [400 comparisons](asymmetry.csv) · [Three additional contrasts](completion.csv) · [Corner uncertainties](corner-errors.csv) · [Scores](results.json)

## Hypothesis

An opposite-corner difference should isolate joint structure without dependence on the SST bulk curve. For binding $B$ define

$$R_{ij}=B(Z+i,N+j)-B(Z+i,N)-B(Z,N+j)+B(Z,N),\qquad \mathcal A=R_{-2,2}-R_{2,-2}.$$

The center cancels. The other six coefficients sum to zero separately at every $Z,N$ and $A=Z+N$. Thus **any** $u(Z)+v(N)+w(A)$ disappears exactly. This includes additive shell penalties and the reference shift. A mixed Coulomb or pairing term can survive. The statistic alone cannot identify its microscopic cause.

## Finding · Which information survives?

Write $x,y$ for shifts by two in the two inventories. Multiplying the stencil by $xy$ gives $(x-1)(y-1)(x-y)$. On a full $m$ by $n$ grid with both dimensions at least three, the interior translates have rank $(m-2)(n-2)$. A dependence would multiply this nonzero polynomial by another polynomial to give zero. The kernel has dimension $2m+2n-4$. The row, column and sum-diagonal functions span exactly that dimension. Their $m+n+(m+n-1)$ coefficients have three redundancies, since a zero sum forces the diagonal function to have zero second differences and leaves two independent constant shifts and one slope.

The evaluated grid is irregular. The 663 even-even nuclei give **400** independent nearest comparisons. As a follow-up after observing the rank deficit, enumerate all 591 complete six-point comparisons at even widths. Only three more are required.

| Center $(Z,N)$ | Step | Observed MeV | Independent σ |
|---|---:|---:|---:|
| (60,90) | 4 | −1.68785 | 0.00870 |
| (88,130) | 4 | −0.97734 | 0.05427 |
| (50,64) | 6 | +0.51523 | 0.31743 |

These are the first extra independent rows in width then coordinate order. Selection uses availability alone. For the full contrast matrix $D$ and the indicator matrix $U$ for rows, columns and diagonals, the verifier checks $DU=0$ over integers. Elimination modulo the prime 1009 certifies rank lower bounds 403 and 260. They sum to 663, forcing equality over the rationals. **The 403 rows detect every deviation from the additive class on this grid.** This is linear independence. Overlapping masses induce statistical dependence.

## Observations

Only the original unit-step comparisons enter the scores. Of 400, 357 avoid equal inventories and the nine development masses in every contributing term. The matched transfer set also requires both reference tables and $4\le A\le208$ on all six masses.

| Mean absolute error, MeV | Transfer, 357 | Matched transfer, 303 |
|---|---:|---:|
| Smooth charge | 0.23323 | 0.22462 |
| Constant three-quarter | **0.21925** | **0.21343** |
| Directional | 0.22968 | 0.22130 |
| Three faces | 0.22583 | 0.21845 |
| Dynamic | 0.24296 | 0.23237 |
| FRDM2012 | incomplete | 0.30849 |
| HFB14 | incomplete | 0.33567 |

Tin gives +0.391845 MeV and lead −0.139390. After subtracting Test 02 these become +0.368333 and −0.148127. For each combined coefficient vector $a$, the independent estimate is $\|a\sigma\|_2$ and an upper bound on the standard deviation allowing any correlations is $\|a\sigma\|_1$. These are 0.06435 and 0.09370 for tin, 0.03702 and 0.05659 for lead. The N = 80 tin corners separately have independent uncertainties of 0.02342 and 0.00521. Both opposite lead residuals are negative even allowing one upper-bound standard deviation. Baseline uncertainty is excluded.

## Summary

The leading result is the complete set of contrasts. The constant sharing control leads on this specific transfer observable. That ranking says little about absolute binding or prediction of new measurements. Run `python test-13-mixed-asymmetry/verify_asymmetry.py` after Tests 11–12.
