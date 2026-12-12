# Test 14 · Opposite particle and vacancy circulation

**Completed. The phases produce the same static energy. The net gate current averages to zero.**

[Plan](../PROTOCOL_11_15.md) · [Verifier](verify_circulation.py) · [Continuity](continuity.csv) · [Masses](masses.csv) · [Corners](corners.csv) · [Differences](differences.csv) · [Scores](results.json)

## Hypothesis and derivation

Let an occupied amplitude turn forward and a vacancy turn backward. For the Test 09 third turns, $3\phi=0$ modulo $2\pi$. Consequently

$$(e^{-i\phi}\sqrt{1-f},e^{i\phi}\sqrt f)
=e^{-i\phi}(\sqrt{1-f},e^{-i\phi}\sqrt f).$$

The two-species product is the conjugate of the original state times a global phase. Every real symmetric energy has the same expectation. The instantaneous gate current $J=i[H,P_g]$ changes sign. Swapping the particle and vacancy amplitudes instead permutes the gate from 11 to 00 and can change the energy. These checks include all 663 even-even inputs.

For closed evolution $i\dot\psi=H\psi$, the expected current is the time derivative of the gate occupation. Hence

$$\left|\frac1T\int_0^T\langle J\rangle dt\right|=
\frac{|\langle P_g\rangle_T-\langle P_g\rangle_0|}{T}\le 1/T.$$

This holds even with degeneracies. It constrains net flux into one gate. A circulating current around a loop can have zero net inflow.

## Observations

Direct time evolution on the full Stage IX and three fixed Stage VII cells checks the derivative, compression and bound. The largest absolute Stage IX initial rate is 1.02452 per cell time unit. At 1,000 time units the largest absolute mean is 0.000535. The binding proxy multiplies the initial current by $CH/\|J\|_2$ using the compressed gate generator. This choice is exploratory.

| MAE, MeV | Tin, 4 | Changes, 415 | Asymmetry, 357 |
|---|---:|---:|---:|
| Energy with opposite phases | 0.83161 | 0.28442 | 0.22583 |
| Current | 0.73520 | 0.28470 | 0.22385 |
| Reversed current | 0.79846 | 0.29219 | 0.24530 |
| Constant | 0.21999 | 0.28467 | 0.21925 |

At N = 80 the current predicts −0.0496 and +0.1868 MeV for the tin residuals. For the two opposite lead corners it gives −0.1681 and zero. Averaging the four current assignments gives zero by cancellation of each oriented edge.

## Summary

A phase reversal alone cannot improve this static energy. Neither current orientation passes the planned joint comparison. The calculation assumes closed evolution and makes no inference about an externally driven system. Run `python test-14-circulation/verify_circulation.py` after Tests 11–13.
