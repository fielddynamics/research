# Does a circulating core select a common force?

**Two stationary circulating fields have the same total power and the same core current direction, yet their external link work has opposite signs.** Both six-axis models admit such a pair.

## Test

Use the actual two-cell resolved engine with a single intercell port 0, strength $\kappa=1$, unit contact strength and zero depth penalty. The two cells contain 268 complex coordinates in total. Work in the sector with phase advance $2\pi/3$ on each orbit of the axis permutation $X\to Y\to Z\to X$. This is a prepared handedness. Starting from distinct linear modes, solve the full nonlinear stationary equation $F(z)=\mu z$ with $Q=z^\dagger z=1$. The solution evolves by a shared phase, so the core currents persist on an exact stationary trajectory.

As in [the stationary work study](WORK29.md), change the intercell strength while keeping power fixed. Write $V=\partial H/\partial\kappa$. Along a smooth stationary branch, the profile adjustment contributes $2\operatorname{Re}(F^\dagger dz)=\mu\,dQ=0$ to the energy differential. Thus

$$
D=\partial_\kappa(E/Q)=z^\dagger Vz/Q.
$$

An imposed positive spatial gradient in this strength would give the force per unit power $-D\,\partial_x\kappa$ under this prescription. It supplies a sign test without choosing a positive mass scale.

## Four numerical stationary solutions

The indices count eigenvalues from zero within the chosen cyclic sector. The current and cycle norm use the first cell. The norm isolates the divergence-free part of the twelve core bond currents.

| Model | Index | Rate | Core power | Cycle norm | Current +X to +Y | Work slope |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Octahedron | 16 | −0.661703 | 0.229487 | 0.114744 | +0.033124 | −0.00175128 |
| Octahedron | 17 | −0.659053 | 0.228557 | 0.114279 | +0.032989 | +0.00088402 |
| Corner | 26 | 1.010732 | 0.263011 | 0.131506 | +0.038494 | −0.01078974 |
| Corner | 27 | 1.035441 | 0.251491 | 0.125746 | +0.035731 | +0.01215249 |

The full nonlinear equation residuals are below $3\times10^{-15}$ in this run. Re-solving at $\kappa=1\pm10^{-4}$ gives centered derivatives within $4\times10^{-12}$ of the link expectations. The JavaScript engine advances the states and their conjugates for two model time units. The shape speeds remain below $10^{-10}$ and the cycle norms agree to that tolerance at the endpoints. Conjugation reverses current while preserving the link expectation because $V$ is real symmetric.

These preparations provide numerical evidence for sustained circulation on stationary branches. Their stability and spontaneous formation remain open. The [oscillator and AQUAL construction](AQUAL23.md) obtains a constitutive response for a specified drive. No common sign for such a drive follows from this particular link work, and the calculation does not generate a spatial gradient or track a freely accelerating probe.

Run `OPENBLAS_NUM_THREADS=1 python -B force31.py` to reproduce the full-state tests, centered derivatives and JSON.
