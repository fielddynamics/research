# Test 19 · Valence distance across odd and even inventories

**Completed. The frozen distance rule passes both comparisons in all three parity groups. Most of the recovery improvement is concentrated at low Z.**

[Protocol](PROTOCOL.md) · [Verifier](verify_parity.py) · [Six-mass comparisons](comparisons.csv) · [Missing-mass predictions](recovery.csv) · [Regional diagnostics](regions.csv) · [All scores](results.json) · [Figure PDF](parity-transfer.pdf)

## Hypothesis

Tests 17–18 suggested that the distance to the nearer shell boundary may predict sharing better than the earlier parabolic load. Keep that shape and the five coefficients trained on even-even nuclei and test separate sets with odd Z, odd N or both. The nuclei here are disjoint from Tests 16–18. Earlier lab work used some of these masses. This is a retrospective test.

## Method and algebra

In a shell of width $L$ pairs let $k$ be the number filled and $d=\min(k,L-k)$. The parabolic load is exactly $k(L-k)/L=d(1-d/L)$. Switching to $d$ leaves empty and full shells unchanged. It doubles the load at exact half filling and gives the curve a corner there. This distinguishes mid-shell behavior without moving any boundaries.

For proton and neutron loads $u,v$ use $H=uv/(u+v)$, zero if both vanish. This is the minimum of $u t^2+v(1-t)^2$ over a common read $0\le t\le1$. The binding increment above Test 02 is $\beta H$. The constant control uses parabolic loads with $\beta=3C/4$, where $C=17m_ec^2/4$. The frozen valence trial uses distances with coefficients 1.66680, 2.04339, 1.55092, 1.55092 and 1.31842 MeV per pair, in Test 17 band order. No odd-inventory mass enters a fit. As a separate control, use distance with the same $3C/4$ coefficient as the parabolic model.

Average over adjacent integer pair counts for an odd species, after computing sharing. The comparisons use the center's band. For a missing mass use the target's band for all terms, and average all five-neighbor estimates as in Test 18. Each six-point equation subtracts one opposite rectangle from the other. Its center is unused.

![Parity transfer by proton and neutron parity](parity-transfer.png)

## Observations

| Trial | 1,084 six-mass differences | 1,810 local recoveries |
|---|---:|---:|
| Zero | 0.44585 | 0.38747 |
| Constant parabolic | 0.42134 | 0.36609 |
| Frozen valence | 0.40979 | **0.35340** |
| Fixed coefficient valence | **0.40885** | 0.35565 |
| Valence, boundaries one pair earlier | 0.42004 | 0.35924 |
| Valence, boundaries one pair later | 0.42400 | 0.36092 |

All entries are mean absolute errors in MeV. The frozen rule reduces pooled error by 2.74% and 3.47% relative to the constant parabolic rule. It also lowers both pooled RMSEs. For odd–odd nuclei alone the later shift does slightly better than the original endpoints on both MAEs. The pooled preference does not uniquely select the shell boundaries.

## Post-score checks

The frozen rule improves 1,008 local estimates, worsens 793 and ties 9 to within $10^{-8}$ MeV. The mean gain is 12.69 keV and the median gain 0.26 keV. At $Z\le20$ the mean gain is 62.50 keV. For $Z>40$ it falls to 0.46 keV. At $41\le Z\le60$ mean error increases by 0.73 keV. Overlapping measurements make the errors dependent.

For stand-alone binding, add each increment to the identical Test 03 zinc-offset baseline without further adjustment. On 1,541 odd-inventory nuclei covered by both reference tables and within $4\le A\le208$, the mean absolute percentage errors are 0.9584% for constant sharing, 0.9361% for fixed valence and 0.9246% for frozen valence. FRDM2012 and HFB14 give 0.0787% and 0.0955%. Over all 1,885 odd-inventory nuclei the frozen result is 2.5731%. These are additional diagnostics. They use no neighboring observations for interpolation.

## Summary and reproduction

This supports the distance shape as a useful empirical candidate. Keeping the same coefficient also improves both pooled scores. The data do not identify a unique microscopic geometry, and the assumed endpoints still enter as inputs. The previous model remains unchanged. Run `python test-19-parity-transfer/verify_parity.py --plot` after Test 18.
