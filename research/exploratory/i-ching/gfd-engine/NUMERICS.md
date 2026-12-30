# Numerical checks

The engine uses double precision and leaves both energy and total squared amplitude free to drift. The measured drift is a solver diagnostic. These checks exercise the finite equations and give no physical calibration.

## Integration

For linear runs the solver evaluates the degree 17 Taylor polynomial of the matrix exponential by Horner recurrence. Each substep has $|h|\max_i\sum_j|H_{ij}|\leq0.8$. For real symmetric $H$ this bounds the exact arithmetic operator error per substep by $0.8^{18}/18!$, below $3\times10^{-18}$. Floating point roundoff also accumulates.

With a positive vacancy coupling the engine integrates the full complex equation using Fehlberg's 13-stage embedded Runge–Kutta pair of orders seven and eight. It accepts the eighth-order solution when the estimated local difference in Euclidean norm is at most $2\times10^{-13}$ times the state norm at the start of the call. The nonlinear step is capped at 1/120 model unit to resolve rapid changes as a pair approaches zero. It also limits the linear step as above and the nonlinear phase estimate at every stage and endpoint to $|h|gr/(1-r)\leq0.6$. A trial reaching $r\geq1$ is discarded before evaluating the singular force. A failed call restores the incoming amplitudes and time if progress becomes unrepresentable or trials exceed $\lceil512+1200|\Delta t|\rceil$.

These are local safeguards. Sampled radii cannot certify a continuous path and the local error estimate gives no rigorous bound on global error. This explicit adaptive method sacrifices the geometric properties of a symmetric splitting. For long runs, check both invariants and repeat with finer output spacing. The engine stores no adaptive history between calls. Resuming a version 2 state with the same subsequent steps reproduces the solver trajectory under the same build. Different step sequences can differ slightly.

## Reproduce

Run `node test.js`, `node solver_test.js` and `node simulate.js experiment.json`. The optional `python -B compare.py /path/to/research-checkout` cross-check uses the research matrices and SciPy DOP853. The four reference amplitudes in the standalone solver test use that same problem at time 2.

| Test | Measured absolute error |
| --- | ---: |
| Pulse with $g=\omega=1$ at time 2, maximum complex error over all amplitudes against DOP853 | 7.14e−13 |
| Same pulse after evolving back to zero | 1.43e−15 |
| 17 cells with $g=\omega=1$ and bias 0.125, energy drift after ten 0.1 steps | 3.55e−15 |
| Two cells with maximum couplings, opposite seed, bias 0.5 and phase 180°, reversal over $\pi$ | 3.98e−13 |
| Stress case, one 0.1 step against 100 steps of 0.001 | 8.46e−13 |
| Stress case, energy drift after 0.1 | 4.84e−11 |

The stress case scales the opposite seed by 1.8 with phase 37° and $g=1$. Its final maximum radius is 0.98487. The previous fixed splitting produced a 0.259 subdivision discrepancy and 0.066 energy drift here. At scale 1.98 the solver rejects the requested step and the test verifies exact rollback. This indicates a numerical resolution limit.

On this Node host the 17-cell test took roughly 3–5 ms for each 0.1 linear step and 26–30 ms for each nonlinear step, excluding rendering. The earlier nonlinear solver took about 75 ms. Timings vary with runtime, hardware and state. Near-capacity states can be much slower.
