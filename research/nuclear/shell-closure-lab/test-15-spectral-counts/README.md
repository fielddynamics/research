# Test 15 · Where 13, 17 and 21 actually occur

**Completed. A signed trace recovers the polynomial. The full operators do not yield the proposed spectral ladder.**

[Plan](../PROTOCOL_11_15.md) · [Verifier](verify_counts.py) · [Exact characteristic polynomials and tests](results.json) · [Occupancy comparisons](transitions.csv)

## Hypothesis

The three values of $1+4s+16$ might enter the cell as degeneracies, frequencies, separations or ratios. Check the full Stage VII unit-gain and Stage IX matrices and all five four-coordinate views per cell. Use their native dimensionless units. The matrices have no supplied conversion to MeV.

## Finding 1 · Three different counts

On the 64 addresses use the simultaneous rotation of the three digits, fixing zero and cycling the other three values. Let $Q=(I+R+R^2)/3$ and $E_k$ average aligned blocks of size $k$. Set $D_1=Q(E_{16}-E_{64}),D_2=Q(E_4-E_{16}),D_3=Q(I-E_4)$. Integer arithmetic after clearing the common denominator 192 verifies orthogonality, idempotence and ranks 1, 4, 16.

| $s$ | Trace of $D_1+sD_2+D_3$ | Rank | Positive | Negative |
|---:|---:|---:|---:|---:|
| −1 | 13 | 21 | 17 | 4 |
| 0 | 17 | 17 | 17 | 0 |
| +1 | 21 | 21 | 21 | 0 |

The minus sector has 21 active directions. Its 13 is a difference of dimensions. There is also an independent 13 in Stage VII. Cycling the three lateral vertices fixes one tile per chamber and permutes each remaining set of 15 tiles in triples. This gives 12 invariant tile amplitudes plus a scalar origin. Stage IX adds a further invariant polar direction. The three rotation sectors have dimensions (13,10,10) and (14,11,11). The code verifies the rotation commutes with the native Hamiltonian. An invariant sector can contain many energies.

## Finding 2 · A projected 13 disappears in the full spectrum

In Test 11 the Stage IX opposite-face view has squared splitting $(a+2b-d)^2+12c^2=1+12=13$. The follow-up squared-gap test finds **no** pair at distance $\sqrt{13}$ anywhere in the full Stage IX spectrum. Projection changes the spectrum when the selected coordinates couple to omitted ones.

The verifier factors each rational characteristic polynomial and uses its square-free part $p$ to test common roots with $p(x+k)$ for gaps. For ratios it removes the zero root and checks $p(\pm rx)$ with $r$ equal to 13, 17, 21 or any larger-to-smaller pairwise ratio. For squared gaps it checks the rational product $p(x+\sqrt k)p(x-\sqrt k)$. The recorded degrees count participating roots, so the projected pair gives two. None of the twelve spectra has a proposed multiplicity, frequency magnitude, literal gap or ratio. Full-cell multiplicities are 1, 3 and 5.

## Occupancy check and conclusion

As an exploratory test, take 13, 17 and 21 as pair indices. None is a Test 03 shell endpoint or width. At each index compare the even-even gap above Test 02 with the mean at the two adjacent pair counts, excluding triplets touching equal inventories. Positive excesses occur in 0/2, 3/4 and 2/4 neutron cases and 1/4, 1/7 and 0/9 proton cases. The samples are small. A block count such as $13\times16=208$ still requires an independent stopping rule.

The polynomial is established here as a counting identity under the stated projectors. No tested conversion predicts a new transition or energy scale. Run `python test-15-spectral-counts/verify_counts.py` with NumPy and SymPy.
