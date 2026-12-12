# Test 60 · A bounded interval suppresses exponential growth

**Completed · Exact root counts and full numerical linearization**

[Question](TASK.md) · [Verifier](verify_window.py) · [Interval certificate](intervals.csv) · [42 comparisons](feedback.csv)

## Hypothesis

Does returning the filtered difference of the four registered faces remove the growing mode? Use the extra conservative term of [Test 59](../test-59-boundary-ports/) at unit norm. The parameter $\rho$ multiplies the mismatch energy, with the factor $1/54$ already in the port. Nothing in the original one-cell dynamics fixes $\rho$. The unchanged graph corresponds to zero.

## Method

Take $L,b$ from [Test 58](../test-58-quadrature-stability/). In the frame of the original parity phases, let the real and imaginary transverse profiles now vary independently in both parities. The filtered return acts only on the odd profile, with twice the single-face coefficient. At fixed parity norms this gives

$$M=\mathrm{diag}(L,L+\rho bb^T/2),\qquad v=(b,-b)^T/\sqrt2,\qquad k=(1+t)/(t\chi).$$

Here $v$ denotes a four-component column formed by stacking $b$ and $-b$. The squared growth rates are the roots in $h$ of

$$p(h,\rho)=\det[hI_4+M(M+kvv^T)].$$

The overlap derivative is supported on these profiles and the two carrier directions. The carrier norms are constants. Their phases may drift and do not feed back into this block. The other coordinates evolve under a Hermitian linear generator because the return, bare graph and vertex preserve the selected orientation sector. Checking the full 66-real-coordinate Jacobian tests this reduction independently.

## Observations

At $t=1$, $p(0,\rho)$ has roots $1863/229$ and $320829093/7132663$. The discriminant in $h$ has just two real roots in $\rho$. SymPy isolates each in a rational interval of width at most $10^{-12}$. A squared rate can cross zero or leave the real axis only at these four boundaries. Exact real root counts at rational interior samples give the following classification for nonnegative strengths.

| Open interval, rounded limits | Squared rates | Consequence |
|---|---|---|
| 0 to 8.13537 | 1 positive, 3 negative | Exponential growth |
| 8.13537 to 8.45535 | 2 positive, 2 negative | Exponential growth |
| 8.45535 to 16.81850 | 2 nonreal, 2 negative | Oscillatory growth |
| **16.81850 to 44.98027** | **4 negative** | **No exponential growth** |
| Above 44.98027 | 1 positive, 3 negative | Exponential growth |

Repeated roots and zero rates at the endpoints are excluded from the open interval claim. At $\rho=0$ the growth rate is 14.7444. One normalized return at $\rho=1$ gives 14.5548. The upper limit matters because a sufficiently large return brings growth back.

The numbers 13, 17 and 21 from the coupling polynomial were inspected **after** the interval was found. With these numbers substituted directly as strengths, 13 gives growth and 17 and 21 fall inside. The first integer inside the window is 17. Every integer from 17 through 44 works equally well for this binary criterion. There is no derivation equating a polynomial count to $\rho$. Even the binary result depends on the gain law, as the [sensitivity table](feedback.csv) illustrates.

## Energy and scope

The added operator annihilates both $Y$ at quadrature and the synchronized $X$. Their unchanged difference at $t=1$ is 0.0479958916 model units for **every** $\rho$. The [prior trial conversion](../test-56-chamber-phase/) still gives 104.234864 keV against 112.829570 keV. No return strength can correct the discrepancy through this term. A response invisible at both stationary points can still change their linear stability.

[The nonlinear phase test](../test-61-phase-drift/) checks what happens to small perturbations of the conserved parity weights. Run `python -B test-60-return-window/verify_window.py` from the lab.
