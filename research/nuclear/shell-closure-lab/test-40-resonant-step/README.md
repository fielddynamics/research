# Test 40 · Can a continuing neighbor maintain the step?

[Task](TASK.md) · [Verifier](verify_resonance.py) · [Ratios](frequencies.csv) · [Pair modes](modes.csv) · [Rational functions](resonance.json) · [One-page figure](transfer.pdf)

## Result

There are three dimensionless frequencies where an appropriately prescribed single-port drive produces an exact two-level **amplitude** profile. Each also gives a two-level intensity profile. At every solution an autonomous mirrored neighbor supplies the wrong central-to-lateral ratio. Rescaling that bond cannot restore self-consistency in either exchange sector.

The analysis uses the [Test 38 interfaces](../test-38-facing-ports/) and the [Test 35 single-profile hypothesis](../test-35-native-midpoint/). These are forcing frequencies away from the poles of the driven subspace. They have no demonstrated conversion to nuclear energy.

## Derivation

Drive the receiving port opposite [111] with three equal lateral components $l$ and central component $c$ multiplying $e^{-ixt}$. Let $B$ embed $(l,c)$ into the four tiles. Solve for the harmonic particular solution $(xI-H)^{-1}B(l,c)^T$ in the 12-dimensional invariant span reached by $B$. A conservative system can retain homogeneous oscillations. The calculation makes no assumption that these decay. Let $G$ map the input to the four layer amplitudes ordered from height −3 to +3.

An ideal step has equal values within each half. With $C$ formed by subtracting the first row of $G$ from the second and the third from the fourth, the verifier finds

$$\det C=\frac{(x-2)(x^3-4x^2-x+8)}
{(x-3)(x^3-7x+2)(x^4+2x^3-19x^2-4x+32)}.$$

The root 2 gives a constant profile. At the remaining roots the required ratio is

$$r=c/l=\frac{2(x-2)}{(x-1)(x+2)}.$$

Polynomial remainder checks establish equality within each half and unequal intensity across the halves. The full port maps incident lateral and central amplitudes through the two-by-two matrix with rows $(4,1)/9$ and $(3,6)/9$. Its invertibility makes any of these drives possible if the incident signal is prescribed.

| Signed frequency | Required effective c/l | Required incident ratio | Returned effective c/l |
|---:|---:|---:|---:|
| −1.323404 | +4.228235 | +7.852589 | −5.053835 |
| +1.642074 | −0.306119 | −0.669901 | +0.795023 |
| +3.681331 | +0.220741 | −0.366316 | −0.033267 |

## Self-consistency test

For a pair of identical cells with definite symmetry under interchange and inversion, the partner's incident signal equals the mirrored output up to a common sign. Apply the full interface to the local port amplitudes of the forced solution with $l=1,c=r$. Denote the resulting lateral and central entries by $a,b$. The numerator of $b-ra$ is coprime to the irreducible cubic above. The denominator and the numerator of $a$ are coprime as well. A common multiplier, including a sign or phase, leaves the ratio unchanged. Thus no scalar coupling makes these three forced solutions autonomous in those sectors. As a separate check, neither sector of either unit-strength kernel has any of these frequencies in its exact spectrum.

For the filtered interface the ratio is fixed at 6. The two within-half differences have no common numerator root for amplitudes or for intensities. Numerical evaluation at isolated real stationary points of the rational shape score and at infinity gives maxima of 97.2495% for amplitudes and 89.2220% for intensities, at different frequencies. The [mode table](modes.csv) also gives the scores for the 12 axial modes per exchange sector and interface at unit strength.

## Scope and next test

These results concern a single incident direction with equal lateral forcing and a single frequency. They do not exclude an intensity-only solution with unequal phases, a non-axial signal through the full interface, multiple neighbors or a nonlinear persistent state. The relevant next test is whether a second independent path can supply the required relative phase from the coupled equations without prescribing it. Even success would establish a sustained profile during coupling. [Test 39](../test-39-released-field/) still governs the isolated linear cell afterward.

Run **python verify_resonance.py --plot** after Tests 38 and 39.
