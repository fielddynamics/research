# Test 62 · A local intensity comparison restrains chamber drift

**Completed · Exact linear drift test at one parameter point and finite nonlinear simulations**

[Task](TASK.md) · [Verifier](verify_lock.py) · [Exact ranks](ranks.csv) · [Spectra](spectra.csv) · [Trajectories summary](simulation.csv) · [PDF](intensity-lock.pdf)

![Two boundary interactions under the same perturbation](intensity-lock.png)

## Hypothesis and model choices

[The filtered return](../test-61-phase-drift/) preserves each exchange weight. The [directional registration study](../../../hadamard-null-cone-vortex-flywheel/closure-audit/research-loop/REPORT.md) already considered the squared difference of address intensities. Can that term couple the two exchange sectors and remove the linear drift of chamber occupation?

Use the [inherited maps](../../../hadamard-null-cone-vortex-flywheel/closure-audit/research-loop/experiments/internal_beat.py) on **all 33 amplitudes**. Each chamber gives 16 addresses with centres on the diagonal. Apply the two-contrast projector $(I-\mathbf1\mathbf1^T/4)^{\otimes2}$ to each chamber, giving $a=U\psi$ and $b=V\psi$. Here $V$ denotes a read matrix, distinct from the Stage VII interaction. Add the following term to Test 60's Hamiltonian.

$$H_I=\lambda\sum_i(|a_i|^2-|b_i|^2)^2.$$

The full graph extension, the combined interactions and $\lambda=1$ are hypotheses. The control uses $\lambda=0$. We use no scalar reference in the primary test. Including the original shared pilot adds $2\sum_i|p_i|^2|a_i-b_i|^2$. That term gives a perpendicular equation residual of 0.022047 for the unchanged quarter turn under all four orientations. It would require recalculating the state.

The reference-free term vanishes with its gradient at the equal-intensity quarter turn and the synchronized state. It preserves exchange as a discrete symmetry, while independent phase rotations of the even and odd components generally change it. This allows the exchange weights to vary. Along the pure $Y$ orientation with fixed total norm, write $w$ for a normalized chamber profile and $s_i$ for its projected amplitudes. Then $H_I=\lambda(N_A-N_B)^2\sum_i|s_i|^4$. The coefficient is strictly positive for the nonzero read. This gives a direct penalty for chamber imbalance inside that restricted family.

## Exact linear test at $\rho=21$, $t=1$ and the native axis pair

Work in the rotating frame. Remove total norm and common phase by orthogonally projecting away the real representations of $\psi$ and $i\psi$. Call the projected Jacobian $M$, and $\ell$ the first derivative of chamber A's norm share on this space. At equal intensities the added Hamiltonian gradient linearizes to $4\lambda\sum_i d_i d_i^T$ in real coordinates before multiplication by the symplectic matrix, where $d_i$ is the real representation of $a_i U_i^T-b_i V_i^T$. The code constructs the full rational matrix using $\sqrt{384}\,\psi$ with Gaussian integer entries.

| $\lambda$ | rank $M$ | rank $M^2$ | rank $M^3$ | rank of $M^2$ with row $\ell M$ appended |
|---|---:|---:|---:|---:|
| 0 | 35 | 34 | 34 | 35 |
| 1 | 46 | 44 | 44 | 44 |

The equal square and cube ranks mean zero-eigenvalue chains have length at most two. A vector $v$ with $M^2v=0$ evolves as $v+sMv$. A linearly growing chamber signal requires $\ell Mv\ne0$. Appending the row raises the rank exactly when such a vector exists. **The intensity term removes this linear drift in the chamber share.** Two other independent growing directions at zero frequency remain in the state at unit coefficient. A measurement of chamber share alone misses them. This calculation addresses the zero-frequency part of the linearized evolution.

## Which measurements see the two remaining directions?

Repeat the same exact rank test with the derivative of a vector of intensity measurements in place of the single row. The [rank increases](observability.csv) at unit coefficient count the independent growing slopes each measurement can resolve.

| Intensity read | Independent slopes detected |
|---|---:|
| All original site intensities | 2 of 2 |
| Two-contrast intensities in each chamber read separately | 0 of 2 |
| Two-contrast amplitudes subtracted before squaring | 2 of 2 |

The last read retains the interference term in $|a_i-b_i|^2=|a_i|^2+|b_i|^2-2\mathrm{Re}(\bar a_i b_i)$. This identifies a specific missing measurement. Feeding a coherent signal back as a force would also require checking that it leaves the desired state stationary. The nonzero pilot residual above illustrates that problem.

## Nonlinear check

Prepare the positive $\epsilon=0.001$ solution of Test 61 separately at each return strength. At each strength run the identical initial state with both laws. Compare 801 samples over 200 model time units. The return-only baseline uses the analytic beat. The added term uses the full nonlinear equations with DOP853 at two tolerances. Maximum differences between numerical runs are below $10^{-7}$ in norm share. Energy and norm variations are below $2\times10^{-8}$ and $2\times10^{-9}$ respectively.

| $\rho$ | Maximum shift from 50%, return only | With intensity comparison |
|---:|---:|---:|
| 17 | 3.252 percentage points | 0.138 percentage points |
| 21 | 5.502 percentage points | 0.180 percentage points |
| 30 | 14.692 percentage points | 0.298 percentage points |

The [numerical Jacobian checks](spectra.csv) use four orientations, centred finite differences and a growth cutoff of $10^{-6}$. The combined model has exponential growth at 0, 13 and 40 and none detected at 17, 21 and 30. In particular, 40 was inside the earlier no-growth window. Changing the interaction changes its boundaries.

## Conclusion

The tested term gives a restoring response for the chamber observable. The remaining neutral directions, the limited integration time and the assumed coefficients prevent a claim of full nonlinear stability. Both corrections vanish at the reference states, so the trial energy difference remains 104.235 keV. This mechanism cannot supply the missing 8.595 keV. A further test could compare the force from a coherent read with a reference chosen by a separate dynamical equation.

Run `python -B test-62-intensity-lock/verify_lock.py --plot` from the lab. The experiments use no nuclear data to set the interaction strengths. The selected strengths were already inspected during the return scan.
