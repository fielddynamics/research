# Reading a retained inventory from one Stage VII preparation

[Plan](TASK.md) · [Python decoder](closure.py) · [Comparison](experiment.py) · [Independent solver](validate.py) · [Tests](test_closure.py) · [Raw errors](errors.csv) · [Summary](results.json) · [Validation](validation.json)

**Finding.** Four contrasts that disappear in one origin reading can be recovered from its initial rate of change. A literal cycle of the three prescribed labels is impossible for some inputs in this model. These are different questions. The rate result concerns a prepared simulation with a specified decoder, known geometry, shared phase reference and a fixed receiver probe.

## Reproduce

Use Python 3.12 with NumPy, SciPy and SymPy. Run the following inside this directory. The two experiment scripts regenerate the saved tables. Tests run in memory.

~~~sh
python -B test_closure.py
python -B experiment.py
python -B validate.py
~~~

A single example with 16 occupied cells, using three measurements of TetA and the shared centre, can be run from the same directory.

~~~python
import numpy as np
import closure as c

name, cells = next(c.cases())
initial = c.LEDGER @ cells
h = 0.001
state = c.prepare(initial)
local = c.evolve(state, [0,h,2*h])[:,c.LOCAL]
estimate = c.correct_three(local,h)
print(name, np.rint(estimate).astype(int))
print("Maximum error", np.max(np.abs(estimate-initial)))
~~~

## What is measured

Use the [earlier coordinate table](../graded-inventory/coordinates.csv), the [fixed probe](../inventory-read/README.md) and the original [Stage VII dynamics](../stage_vii.py) at gain parameter 1. Write $x=(A,c)$ with $A>0$ the number of occupied addresses and $c$ the 21 unnormalized sums of three Walsh coefficients. The 22 real numbers determine the rotation-averaged inventory only. Individual members of a rotation triple are indistinguishable. In particular the 64 singletons are not 64 distinct encoded records.

The code $E$ embeds $x$ in the real and imaginary parts of TetB, denoted $b$. The total occupies the real part of inner slot 12 (zero-based). Start the centre at zero and TetA at $a=C^{-T}e_{12}$ with $C=V_{AB}$, the invertible chamber cross block. Input amplitudes are unnormalized. No source resets, rotations, time-dependent masks or feedback act on the simulated trajectory.

Write $M$ for the 18 rows of $E^T$ that keep the total and 17 contrasts, and $\mathcal R$ for realification with all real parts first. The fixed receiver computes

$$
y=M\mathcal R\!\left(C^{-1}[i\dot a-(H_0\psi)_A]\right)
=g(u)M\mathcal R(b),\quad u=\operatorname{Re}(a^\dagger Cb),
\qquad g(u)=\frac{2u}{59/308+|u|}.
$$

The expression on the left uses TetA, its derivative and the centre. The fixed mask acts after undoing the cross block, never on the stored state. Although the calculation uses a local receiver, the 18 coordinates are designed linear combinations of the local signals. There is no evidence here that the physical system implements them.

## Why a universal turn fails

Take the first binary collision control $b_{\rm cells}=(1+W_1)/4$ from the graded table, where $W_1$ is the first triple sum of Walsh rows. Its record is $(16,48,0,\ldots,0)$. The contrast 48 occupies real edge $(0,1)$. Simultaneously swapping corners 2 and 3 in both chambers leaves the entire preparation fixed. The permutation commutes with both $H_0$ and $V$, so the scalar gain is unchanged. Uniqueness of the differential equation preserves this symmetry at every time.

The two visible real edges $(0,2)$ and $(0,3)$ must therefore agree, including after the fixed read. One prescribed phase advance requires $(48,0)$ on those two labels, and the reverse requires $(0,48)$. Neither is possible, even up to a nonzero common gain. The prescribed control still gives ranks 17, 20, 21 on the contrasts if an external operation advances the labels. This obstruction is specific to the stated preparation and read.

## Exact inverse using an initial slope

At preparation $u=A$. Thus $w=y_0=2A^2/(\chi+A)$, with $\chi=59/308$, gives

$$A=\frac{w+\sqrt{w^2+8\chi w}}4.$$

Let $q=y/y_0$. The common gain cancels locally. Define $J$ by the real representation of $-i(H_0)_{BB}$, and $K=MJE$. At preparation the centre term vanishes. The cross drive is purely imaginary in slot 12, outside the read. Writing $v=M\mathcal R(b)$ gives $\dot v(0)=Kx$.

Let $x_v$ be the vector with visible entries $Aq(0)$ and zeros elsewhere. Let $h$ hold the four missing coordinates with indices 1, 7, 17 and 18. Write $D$ for the corresponding columns of $K$. Exact rational multiplication in the tests gives

$$D_{0,:}=0,\qquad D^TD=\operatorname{diag}(2,1,2,2).$$

Hence $\dot v_0=(Kx_v)_0$ is known and

$$
h=(D^TD)^{-1}D^T\left[A\dot q+q(Kx_v)_0-Kx_v\right].
$$

The initial value supplies 18 real coordinates. Its slope supplies the remaining four. The internal TetB term is responsible for this extra rank. Removing it leaves the initial normalized slope insensitive to all four. The empty state has zero gain and the ratio decoder rejects it. The theorem uses complex phase-resolved data and exact derivatives. It establishes local observability for this encoding, without proving stable inversion from noisy measurements.

## Sampling and controls

The initial comparison used the same 197 inputs as the earlier experiment. The four 16-cell controls have identical initial readings. The remaining trials cover the full block, 64 singletons and 128 seeded binary inventories. The exact-derivative comparison used the native Jacobian as a simulator reference. Maximum error was below $10^{-12}$ in the original unnormalized units.

Each finite-data trial passes if all 22 errors are strictly below 0.5, sufficient to recover the integer record by rounding. The counts are per preparation. For the three-response method the simulator supplies local velocities. All other finite methods use only sampled local complex amplitudes of TetA and the centre. The three-position estimate differentiates a quadratic interpolant twice. The five-position control uses a fourth-degree interpolant. Time is dimensionless.

| Input to decoder | Step 0.002 | Step 0.001 | Step 0.0005 |
|---|---:|---:|---:|
| Three response readings with velocities | 197 | 197 | 197 |
| Three local snapshots, direct | 12 | 45 | 64 |
| Three local snapshots, corrected | 195 | 197 | 197 |
| Five local snapshots, direct | 197 | 197 | 197 |

**Exploratory additions.** The five-snapshot control and two correction iterations were added after seeing the large three-snapshot truncation errors. For the correction let $F_h(x)$ be the raw three-snapshot estimate on a synthetic trajectory started with trial record $x$, and let $m$ be the raw estimate from the measured samples. Start $x_0=m$ and iterate $x_{k+1}=x_k+m-F_h(x_k)$ twice. Only the decoder runs the extra simulations. It knows the forward model and uses no true input values. These iterations have no general convergence guarantee.

A second evaluation used RK45 for data generation and DOP853 for the correction at step 0.001. Four draws per occupancy count 1 through 64 give 256 trials, including repeated full blocks. These are inventory trials, unrelated to the 256 three-input Boolean functions. This checks solver dependence within the same equations.

| RK45 observations | Passed / 256 | Worst absolute coordinate error |
|---|---:|---:|
| Direct | 5 | 9.959 |
| Corrected | 256 | 0.073 |
| Corrected, noise SD $10^{-8}$ | 256 | 0.283 |
| Corrected, noise SD $10^{-7}$ | 13 | 2.881 |

Noise is additive Gaussian on each measured real and imaginary part, including the initial snapshot. The validation uses one paired seeded draw per trial scaled to both levels. Estimating a second derivative magnifies amplitude noise roughly as $1/h^2$. The counts are illustrative and cannot establish a hardware noise tolerance or robustness to model mismatch.

The result supports a specific alternative to a literal three-step phase advance. A field trajectory can expose initially hidden contrasts through local changes, given a prepared receiver and a suitable observer. The simulation establishes neither a physical closure time nor nuclear or gravitational energy normalization.
