# Can the resolved rotor source a long-range static field?

**The periodic carrier can transmit a phase disturbance with a $1/r$ kernel. The [resolved rotor](STATE24.md) has zero net coupling to this pole after averaging over relative phase.** Free evolution can generate a transient net source. An exact balance law limits its duration.

## A source from the native contact force

Use the real periodic carrier $z=\sqrt6\,u$ of [Study 18](GRAVITY18.md), with unit hopping, unit contact strength, two sites per period and $\|u\|=1$. Put the 132-component stationary rotor $a$ at power 0.5268176211 on site zero, so $x=(a,0)$. Write $N_e(p)=f_e(p)p_e$, $f_e=r_e/(1-r_e)$ on each contact. The time-independent part of the excess force for a frozen rotor profile is

$$
s=\langle N(z+e^{i\theta}x)-N(z)\rangle_\theta.
$$

The linear terms average to zero. This is a diagnostic for a prescribed relative rotation. Superposition does not solve the coupled nonlinear equations. The free test below releases that restriction.

The measured norms are $\|\mathrm{Re}\,s\|=0.05491310$ and $\|\mathrm{Im}\,s\|=0.01156327$. Reversing the rotor conjugates the force. On **each pair** the projection $z_e^T\mathrm{Im}\,s_e$ vanishes. Indeed $r_e^2$ depends on the phase only through $w=\mathrm{Re}(e^{i\theta} z_e^T x_e)$, while $z_e^T\mathrm{Im}(e^{i\theta}x_e)=-dw/d\theta$. The projected average integrates a total derivative around a full cycle. This cancellation holds for any regular single harmonic inserted on this real background.

## Stiffness and the source must be tested together

With $H(k)$ the resolved Bloch Hamiltonian and $\mu$ the carrier frequency, define $B(k)=H(k)+\mathrm{diag}(f(z)-\mu)$ and $A(k)=B(k)+D$, where $D_e=z_e z_e^T/[2r_e(1-r_e)^2]$ on contacts and zero elsewhere. At zero momentum $A$ has minimum eigenvalue 0.10009657. The phase matrix $B$ has a simple zero along $u$ with next eigenvalue 0.67872904. For comparison, on empty vacuum the minimum absolute eigenvalues of $H(0)$ and $H(0)-\omega_{\mathrm{rotor}} I$ are 0.01750135 and 0.08531674. Neither vacuum operator has a pole near zero momentum.

The phase eigenvalue is $\beta |k|^2+O(|k|^4)$. Computing all tensor entries using derivatives of the four hopping phases gives

$$
\beta\delta_{ij}=\tfrac12 u^\dagger H_{ij}u-
\mathrm{Re}\left[(H_i u)^\dagger B(0)^+ H_j u\right],
\quad \beta=0.1003951050 .
$$

The second term allows the internal amplitudes to adjust. The static linear response to the measured excess is $d=(-A^{-1}\mathrm{Re}\,s,-B^{-1}\mathrm{Im}\,s)$. Its possible phase residue is $-u(u^T\mathrm{Im}\,s)/\beta=0$. The control deliberately drives and reads the phase direction.

| Axial $k$ | $\|d_{\mathrm{amplitude}}\|$ | $\|d_{\mathrm{phase}}\|$ | $k^2\|d\|$ | $k^2 u^T B^{-1}u$ |
|---:|---:|---:|---:|---:|
| .1 | .237873 | .00079440 | .00237875 | 9.955214 |
| .01 | .240313 | .00079416 | .00002403 | 9.960591 |
| .002 | .240336 | .00079416 | .000000961 | 9.960643 |
| .001 | .240337 | .00079416 | .000000240 | 9.960645 |

## What if the children evolve freely?

In the rotating frame write the full solution as $z+v$ and let $R=N(z+v)-N(z)-N'(z)v$, with the real derivative. Then $i\dot v=Bv+[f(z+v)-f(z)](z+v)$. Hermiticity and the real contact multiplier imply

$$
\sum_{\mathrm{sites}} z^T\mathrm{Im}\,R
=\sum_e [f_e(z+v)-f_e(z)] z_e^T\mathrm{Im}\,v_e
=-\frac12\frac{d}{dt}\|v\|^2 .
$$

Here $z$ repeats over the lattice and the sums include all occupied cells. The identity uses periodic boundaries or convergent sums without boundary flux. The mean net phase source therefore vanishes for bounded perturbation power as averaging time tends to infinity. For an infinite lattice one also needs a localized mean source with a regular Fourier limit to infer the absence of a monopole. Escaping radiation, a compensating sink at infinity or a nonuniform order of limits requires separate analysis.

Start a 12-layer periodic slab at the carrier plus $a$ on layer zero. The transverse directions repeat uniformly. Under the full unforced equations the perturbation power changes from 0.52681762 to 0.54951492 by time 12. Independent integration of the projected source gives −0.01134865, with balance error below $2\times10^{-11}$ at the sampled times. This checks the identity during a nontrivial transient. This slab does not measure three-dimensional decay.

## What this tells us about G

[Proof 35](https://github.com/fielddynamics/research/blob/main/proofs/hadamard-gravity/README.md), identified in [the archive manifest](sources23.json), derives a serial intensity read $(17/13)\prod_{i=1}^{21} p_i$ with a transparent reference. Identifying it with a scalar matter coupling $g^2/\kappa$ and setting the geometric mean intensity to $\alpha$ gives the conditional $G_{\mathrm{tree}}=(17/13)\alpha^{21}\hbar c/m_e^2$. The [transfer audit](GRAVITY_UNITS.md) tests a different calibration using an arithmetic mean. Equalizing the two means requires equal positive intensities.

The control $1/\beta$ is a dimensionless susceptibility for a specified phase reference. The rotor supplies no net static charge for that mode under the conditions above. Neither the serial transmission premise nor a coupling to mass follows from this calculation. A [nonlinear AQUAL field](AQUAL23.md) with vanishing linear stiffness at zero drive would need a separate source and work derivation. No gravitational field equation, $G$ or $a_0$ enters the test.

Run **OPENBLAS_NUM_THREADS=1 python -B gravity24.py**. The audit compares 64 and 128 phase samples, checks the full engine force, reverses the rotation, verifies the stiffness tensor and small-momentum solves along three axes and $(1,2,3)$, and integrates the slab balance.
