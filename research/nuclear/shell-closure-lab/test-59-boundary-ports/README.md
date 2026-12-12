# Test 59 · The receiver is aligned with the unstable drive

**Completed · Exact matrix identities and direct 33-site checks**

[Question](TASK.md) · [Verifier](verify_boundary.py) · [Numerical residuals](ports.csv)

## Hypothesis and inputs

Can the existing two boundary ports sustain the [Test 58 quarter turn](../test-58-quadrature-stability/)? Use the [published port matrices and receiver](../../../hadamard-null-cone-vortex-flywheel/closure-audit/solve_closure.py) and the [prescribed drive](../../../hadamard-null-cone-vortex-flywheel/closure-audit/REPORT.md) without changing their entries. The normalized state has identical chamber profiles $Y=(1,3,0)^T/\sqrt{24}$ with relative phase $\pi/2$.

## Prescribed drive

Both ports send the incident pattern $r=(1,1,1,6)^T$ into a pattern uniform on the outer three tiles. The centre of $Y$ is empty and its outer row sums vanish. Consequently any such nonzero source is orthogonal to the entire quarter-turn family. Its force cannot be absorbed by changing the common frequency. The perpendicular residuals for unit incident orientation are 4.51028 and 4.74146 in model units. This excludes keeping the exact state under that drive. It leaves deformed forced states open.

## A conservative return hypothesis

As a separate model, pair corresponding tiles of the two chambers on each face. Let $D_i\psi$ be their four-component difference. Use

$$H_\rho=H_{\rm VII}+\rho\psi^\dagger K\psi,\qquad
K=\sum_i D_i^T W D_i.$$

This wiring and the dimensionless feedback strength $\rho$ are additional assumptions. The filtered matrix is $W=rr^T/54$, so the correction is a nonnegative square at $\rho\ge0$. The full matrix is indefinite. Both commute with exchange and vanish on the synchronized state. On $Y$ the full port acts with eigenvalue $-2/9$ on each outer contrast, shifting only the odd part of the state. The residual after allowing a common frequency shift is $2|\rho|/9$. The filtered port annihilates $Y$ and leaves both stationary energies unchanged.

## Why the filtered port still matters

In the orthonormal basis of outer uniform amplitude and local centre, $F=[(1,1,1,0)^T/\sqrt3,(0,0,0,1)^T]$. The [Test 58](../test-58-quadrature-stability/) transverse force vector is $b=(-\sqrt2/3,-2\sqrt6/3)^T$. Direct multiplication yields

$$ F^T W_{\rm filtered} F=\tfrac14bb^T.$$

This is exact alignment with the vector producing the unstable rank-one term. The growing eigenvector itself also depends on the bare frequencies. The filtered receiver is silent on the stationary state yet sensitive to the disturbance. [Test 60](../test-60-return-window/) checks whether the response is strong enough.

Run `python -B test-59-boundary-ports/verify_boundary.py` from the lab. The program verifies the complete action on both exchange embeddings and checks four orientations. No nuclear masses enter.
