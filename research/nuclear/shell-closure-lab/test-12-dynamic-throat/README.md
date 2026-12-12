# Test 12 · Dynamic throat and the omitted modes

**Completed. The sign changes. The primary trial misses lead and tin.**

[Plan](../PROTOCOL_11_15.md) · [Verifier](verify_throat.py) · [Poles](poles.csv) · [Cell modes](modes.csv) · [PDF](impedance.pdf) · [Masses](masses.csv) · [Corners](corners.csv) · [Differences](differences.csv) · [Scores](results.json)

## Hypothesis

The fourth face might change sign with frequency and explain both negative opposite corners at lead. Use the Stage IX basis of [Test 11](../test-11-three-faces/) and the bare lateral uniform frequency $z=a+2b=-2.5$. Frequencies are dimensionless. The drive choice has no independent isotope calibration.

## Derivation

Eliminating the isolated gate adds $c^2\mathbf1\mathbf1^T/(z-d)$ to the lateral matrix. Only the uniform mode sees this term. With $W$ an orthonormal complement of all four columns of $F$, first compute

$$K=F^THF+F^THW(zI-W^THW)^{-1}W^THF.$$

Then $L=K_{LL}+K_{Lg}K_{gL}/(z-K_{gg})$. Its gate term still acts only on the uniform mode. The other omitted coordinates also affect the two contrast modes. Direct elimination from 36 to three and projection of the resolvent independently check the result at regular points. A pole of an eliminated block need not be a cell resonance. The pole table separates the summed residues of the uniform and contrast channels.

![Lateral coupling relative to its bare value](impedance.png)

## Observations

At −2.5 the isolated edge is −0.5 − 1 = **−1.5**. Including all modes gives a gate contribution of +2.5942 and a total edge of **+7.4832**. A nearby contrast pole lies at −2.4062. At each of the seven threefold cell eigenvalues the three projected eigenvectors span the lateral space. Thus $L(z)X=zX$ implies $L(z)=zI$ there. The effective off-diagonal response vanishes even when an intermediate gate term is large.

At any regular real frequency the three equal edges have a single value $t$. Remove the diagonal, pad with a zero gate and apply Test 11's normalization. The lateral block becomes $-\operatorname{sgn}(t)(\mathbf1\mathbf1^T-I)/2$ for nonzero $t$. Both signs and all assignments are tabulated. The zero case equals zero sharing. This exhausts the fixed common-frequency trial, assuming threefold symmetry and the specified normalization.

For gate 11 the full calculation predicts **+0.1494, −0.2609 MeV** for the opposite lead corners. Reversing the edge reverses both. Gate 10 gets both signs with −0.0354 and −0.4572, breaks species exchange and misses the measured −0.8238 and −0.6756. The primary tin and transfer MAEs are 0.71375 and 0.29114 MeV. Both fail against the constant control.

## Summary

Eliminating the gate in isolation is unreliable here. A real, normalized, common-frequency response has insufficient freedom at the primary assignment. A physical drive, damping and conversion to binding remain open. Run `python test-12-dynamic-throat/verify_throat.py --plot` from the lab root.
