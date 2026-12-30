# Does the field synchronize two senders?

**Perfect alignment and perfect opposition both persist for equal messages.** A launch with a quarter-cycle offset fails the agreement test at all three receiving sites on both tested lattice sizes. The field supplies no evidence of universal phase correction in this experiment.

## A read for phase and visibility

The I Ching six-line register identifies a tile by three paired digits. On the 24 alternating Yang Hui words, let the first sender reverse its signs at first digit 1 when its bit is set. The second sender uses digit 0. This keeps the two launch powers equal. Give the second sender a phase offset $\phi$. Both senders evolve freely with the rest of the network.

For the diagnostic only, undo the two sign marks on the instantaneous 128 tiles of each sender. Call these tile vectors $x,y$ and write $S$ for the tile permutation swapping labels 0 and 1. Define

$$
C=\frac{x^\dagger(-Sy)}{\|x\|\,\|y\|}.
$$

The minus sign compensates the reversal of the alternating orientation. Initially $C=e^{i\phi}$. The phase is relative and invariant under a shared change of rotating frame. The visibility $|C|$ quantifies agreement of normalized shapes up to a phase. When visibility is small, a momentary angle near zero provides weak evidence for alignment. This observer uses the known input bits. The receiving cells get no such information.

## Two invariant cases

Let $R$ be the simultaneous reflection of space, tile labels and polar Origin components. This exchanges the senders and fixes cells 0, 3 and 13. For the full solution $z$ at all regular times,

$$
R z_{ab}(t;\phi)=-e^{i\phi}z_{ba}(t;-\phi).
$$

The identity follows by checking the initialization and applying uniqueness, reflection symmetry and overall phase symmetry of the Hamiltonian flow. For equal inputs at zero offset the field is reflection odd. At a half turn it is reflection even. Thus $C=1$ and $C=-1$ respectively whenever both reads have nonzero norm. The second case rules out any claim that these dynamics drive **every** preparation to a common phase.

## An exact phase dependence of the linear agreement read

For the linear control, at any fixed time and mirror-fixed receiver let $u_a$ be the reflection-even tile projection due to arm 1 alone, divided by $\sqrt{6}$. The corresponding single-arm response from arm 2 is its negative for the same bit. The measured amplitude is $Y_{ab}=\|u_a-e^{i\phi}u_b\|$. Expanding yields

$$
Y_{01}^2+Y_{10}^2-Y_{00}^2-Y_{11}^2
=2\cos(\phi)\,\|u_0-u_1\|^2.
$$

When $\cos\phi\le0$, the unequal amplitudes cannot both exceed both equal amplitudes. This holds for any threshold, including one chosen after observing the samples. In the nonlinear run at $90^\circ$, the absolute left-hand side reaches 0.004511 at the center. The nonlinear interaction breaks the exact cosine law. The tested threshold ordering still fails.

## Numerical test

At each receiver calculate $G=\min(Y_{01},Y_{10})-\max(Y_{00},Y_{11})$. A positive gap allows a threshold with larger amplitudes denoting unequal bits at that time. For norm error $\epsilon$, a sufficient margin is $G>2\epsilon$. Each maximum below is taken independently over 241 samples from 0 through 12 at interval 0.05. Zero includes the initial empty read.

| Launch offset | Final angle of $C$ for 00 | Mean real part for 00 over 8–12 | Max gap at 0 | Max gap at 3 | Max gap at 13 |
|---|---:|---:|---:|---:|---:|
| 0° | 0° | 1.00000 | 0.179152 | 0.054019 | 0.037696 |
| 45° | 37.25° | 0.66662 | 0.042877 | 0.020114 | 0.004504 |
| 90° | 93.14° | −0.07045 | 0 | 0 | 0 |
| 180° | 180° | −1.00000 | 0 | 0 | 0 |

These data use 17 cells, unit resolved hopping, unit contact strength and zero depth penalty. At 45° the last receiver never achieves the sufficient 0.010 margin for $\epsilon=0.005$. The historical [Study 20](HOLD20.md) threshold of 0.05 correctly classifies all four messages at 229, 55 and 0 respective sample times in the synchronized case. At 45° those counts fall to 4, 18 and 0. The counts test a fixed threshold with no noise.

On 41 cells, the 90° launch again gives maximum gaps of zero at all three sites, while the final angle for 00 changes to 110.97°. This boundary sensitivity cautions against treating the precise final angle as a universal rate. These finite samples cannot exclude restricted locking regimes, transient corrections between samples or a different locally available phase reference.

Run **OPENBLAS_NUM_THREADS=1 python -B phase21.py**. The script also reflects the 45° run to −45°, checks the invariant phase sectors and verifies the cosine identity on the linear controls.
