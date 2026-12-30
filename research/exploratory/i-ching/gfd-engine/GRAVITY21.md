# Does registering parity create a gravitational source?

**Four synchronized leaves produce a four-input contrast in local energy.** The contrast redistributes energy across 17 cells and reverses its axial dipole between two observations. It adds zero total energy. A separate long-wave test on the stationary real background finds no common gravitational clock response to energy.

## Energy from the field

Use all four [two-input launches](REGISTRATION21.md) and all sixteen [four-leaf launches](tree21.py) separately. The marks flip signs on the 24 alternating Yang Hui addresses within each 64-tile I Ching register. Within each experiment all messages have identical starting energy at every site. The two experiments have different total energies even though both have power six.

With $F=Hz+N(z)$ and $i\dot z=F$, use the [Study 20](hold20.py) symmetric allocation of each bond to its endpoints. The energy of cell $i$ is

$$
E_i=\mathrm{Re}\,z_i^\dagger(Hz)_i+
4g\sum_{e\in i}[-\log(1-r_e)-r_e-r_e^2/2].
$$

The contact contribution has real gradient $2N_i$. Differentiating the complete expression gives a local conservation equation

$$
\dot E_i=\sum_j J_{j\to i},\qquad
J_{j\to i}=\mathrm{Im}\left(z_i^\dagger H_{ij}F_j-z_j^\dagger H_{ji}F_i\right).
$$

The current is antisymmetric. Summing over cells proves that every message keeps its launch energy. Hence $\delta E_i=\langle E_i\rangle_{\mathrm{odd}}-\langle E_i\rangle_{\mathrm{even}}$, the difference of averages over odd and even input parity, satisfies $\sum_i\delta E_i=0$ for all times. This holds independently of the registration read and leaves the common launch energy intact.

| Test at $t=12$ | Launch energy | $\sum_i\lvert\delta E_i\rvert$ | $\sum_i x_i\delta E_i$ | $\delta E_0$ | $\delta \dot E_0$ |
|---|---:|---:|---:|---:|---:|
| Two inputs | 19.940283 | 0.505814 | −0.048063 | +0.135085 | +0.082267 |
| Four inputs | 19.234958 | 0.000263516 | −0.000152273 | −0.000119558 | +0.000051627 |

At $t=10$ the corresponding axial moments are +0.033711 and +0.000010355. Local moments depend on bond allocation. The net energy constraint does not. For axial wave number $k$ the centered finite sum $\sum_i(e^{-ikx_i}-1)\delta E_i$ starts at order $k$ with coefficient $-i\sum_i x_i\delta E_i$. Centering removes integration drift. The quadrupole entry reports raw second moments. These Fourier samples describe a finite source distribution. They cannot measure propagating modes of wavelength larger than the lattice.

## A linear control isolates a four-way interaction

Each launch is affine in the independent signs $(-1)^{b_j}$. At $g=0$ the propagator is linear, so every local quadratic energy has degree at most two in these signs. Averaging against their fourfold product gives exactly zero. The matrix-exponential control yields a summed absolute contrast below $10^{-13}$. Two-way interference alone can produce the two-input contrast.

To isolate the dynamics from the nonlinear contact energy, repeat the test on ordinary cell power $P_i=z_i^\dagger z_i$. The same degree bound applies under linear evolution. It fails for the native dynamics at $t=12$. The four-input summed absolute power contrast is $0.000419939$ and the central cell alone gives $-0.000164074$. The linear control is below $10^{-11}$. This establishes a nonlinear four-input effect in the evolving field with a purely quadratic read. A single parity coefficient does not identify which messages are distinguishable in one trial, locate the interaction, or establish a permanent memory.

## Is there a gravitational channel?

Energy conservation alone cannot exclude gravity. A hypothetical Poisson response to a zero-net contrast with nonzero dipole could still have a dipolar far field. Test the response separately using the [Study 18 static energy susceptibility](GRAVITY18.md). Its periodic real carrier has power six per pair. The energy gradient drives the real amplitude sector with bounded static inverse. The soft global phase sector needs a separate phase reference. At $k=0.001$ the two signed clock sensitivities are −0.216799 and +0.204633. Halving $k$ from 0.002 quarters both $k^2 C_s(k)$ within relative error $4\times 10^{-5}$. The phase control instead has $k^2 u^T B^{-1}u\simeq9.96$.

No coupling from the evolving finite tree to that stationary background is assumed. The comparison tests a proposed energy mechanism. It gives neither a common $1/k^2$ lapse response on this branch nor an estimate of $G$. Probing a different background would require deriving the coupling and checking how independent clocks and freely propagating probes respond there.

Run **OPENBLAS_NUM_THREADS=1 python -B gravity21.py**. The audit checks every cell's incoming energy against a directional derivative, compares summed energies with the existing Hamiltonian budget, repeats the four-leaf run at tenfold tighter tolerance, and tests the linear control, low-frequency moments and static clock limits.
