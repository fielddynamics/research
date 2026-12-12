# Test 11 · Three filling faces and a fourth gate

**Completed. The doublet survives compression. The mass trial fails.**

[Plan](../PROTOCOL_11_15.md) · [Verifier](verify_faces.py) · [Blocks](blocks.csv) · [Mass predictions](masses.csv) · [Differences](differences.csv) · [Corners](corners.csv) · [Scores](results.json)

## Hypothesis and derivation

A distinguished fourth face might resolve the two sides of tin. In Stage IX, take the three faces of A and the remaining face of B. Each column of $F$ has four entries of 1/2. Compare the fourth face on A, one face with three corners and a central tile, and the regrouping into rings about vertices. For the latter, swap the two tile indices on outer tiles and switch chambers for the center. Stage VII uses the same geometric indexing with its opposite inner partner, also checked at zero and the archived parity crossing. These are fixed linear operators.

For a Hermitian matrix commuting with the lateral cycle, the lateral row is $(a,b,\bar b)$ and the gate column is $(c,c,c,d)^T$, with $a,d$ real. The rotating modes have eigenvalues $a-\Re b\pm\sqrt3\Im b$. The uniform mode and gate form a two by two block with diagonals $s=a+2\Re b,d$ and coupling $\sqrt3c$. Its eigenvalues are

$$\lambda_\pm=(s+d\pm\sqrt{(s-d)^2+12|c|^2})/2.$$

The native real matrices give a doublet. The test checks all eight choices of chamber and vertex per view. Stage IX gives $(a,b,c,d)=(-1.5,-0.5,-1,-1.5)$ across chambers, $(-1.5,-0.5,-0.5,-1.5)$ on one chamber and $(0,0,-1,0)$ on one face. The primary compressed spectrum is $-2\pm\sqrt{13}/2,-1,-1$. Its leakage $\|HF-F(F^THF)\|_2=3.512$ excludes treating these as isolated cell modes.

## Trial and observations

For $M=F^THF$ use $B=(\operatorname{diag}M-M)/\|\operatorname{diag}M-M\|_2$. Add $CHz^\dagger Bz$ to the Test 03 zinc-offset model, with the Test 09 drive and Test 07 sharing scale. Unequal $b,c$ allow a separate gate interference term, outside full tetrahedral symmetry. Signed $B$ also escapes the positivity assumption in Tests 09–10. With real couplings, only gates 00 and 11 preserve species exchange when $b\ne c$. The cell supplies no unique occupation label. The primary choice is 11.

| Mean absolute error in MeV | Gate 11 | Directional | Constant | Zero sharing |
|---|---:|---:|---:|---:|
| Four tin corners | 0.83161 | 0.20099 | 0.21999 | 0.76683 |
| 415 transfer changes | 0.28442 | 0.28819 | 0.28467 | 0.28759 |

The N = 80 tin pair alone requires +0.9562 and +0.6373 MeV above Test 02. Predictions are −0.1764 and −0.1605. The opposite lead corners require −0.8238 and −0.6756. Predictions are −0.1057 and +0.3399. All four assignments miss tin. The small transfer improvement over the constant has no established statistical significance.

## Summary

Keep the symmetry reduction. Reject the proposed mass conversion under the joint criteria. All errors use AME2020 central values. The archived differences are absolute observables, while the corner table subtracts Test 02 from both data and predictions. Blank cells mean unavailable references. Run `python test-11-three-faces/verify_faces.py` from the lab root.
