# Does the hourglass current survive localization?

**The cropped vortex starts with a circulating TIME loop and balanced flow from A through the Origin to B. Both features change within 0.015 model time units.** The [periodic parent](VORTEX17.md) maintains them at a common rotation rate.

Following [the route audit](THROAT18.md), identify the two chambers with A and B, the throat with the four Field Origin coordinates O, and swirl with the twelve oriented B TIME edges in [SWIRL](SWIRL.md). These are candidate internal observables. No continuum velocity field or spatial mass flux follows from that identification. The separate direct A–B bonds remain active.

For a real hopping matrix use $J_{X\to Y}=-2\operatorname{Im}(z_X^\dagger H_{XY}z_Y)$. Record the inlet $J_{A\to O}$ and outlet $J_{O\to B}$ separately. Their difference is $d\|z_O\|^2/dt$ since O has no intersite bonds. Two positive currents indicate simultaneous entry and exit. Unequal currents imply storage or depletion.

## Preparations

Start with the full two-site zero-momentum carrier at $\mu=10$. Its stationary residual is below $4\times10^{-13}$. For the local launch retain only site zero, pin coordinate 70 positive real and rescale to the [rotor](STATE24.md) power 0.5268176211. Leave all other sites empty. Removing the second sublattice and changing the contact radii both affect the dynamics. The periodic frequency labels the parent only. This launch is also distinct from the signed high-frequency branch in [localized17.py](localized17.py).

| Initial state | Site 0 power | Inlet | Outlet | Direct A to B | TIME sum |
|---|---:|---:|---:|---:|---:|
| Periodic carrier | 4.93594 | 2.78928e−5 | 2.78928e−5 | 4.53290e−4 | −0.0889114 |
| Local vortex | 0.526818 | 2.97702e−6 | 2.97702e−6 | 4.83801e−5 | −0.00948961 |
| Matched rotor | 0.526818 | 0 | 0 | ≈0 | +0.0626618 |

Each polar Origin component carries 9.92341e−7 in the local vortex and the scalar contribution is negligible. All twelve TIME edges are negative with winding −5. Conjugation reverses the currents and winding at fixed density. The rotor's TIME edges have mixed signs. Its own four-edge ring carries a sum of −0.159580. After release even the rotor develops Origin flow, with inlet 0.00678126 and outlet 0.00622803 at time 1.

## Unforced release

Use the native resolved lattice on open diamond balls. At time 0.01 the local vortex has mixed TIME edge signs and winding −2. The first downward zero of the smaller throat current occurs at 0.0149747276 on both depth 2 and depth 3 balls. At time 0.05 the inlet is +4.12465e−6 and the outlet −6.29947e−5, so both chambers feed O. At time 1 all TIME edges are again negative while the outlet remains negative.

On depth 2, 100 of 1,201 samples from 0 through 12 in steps of 0.01 have both currents above $10^{-12}$ and every TIME edge below $-10^{-12}$. This count permits changing winding and temporary storage. It measures recurrence on a finite ball. It cannot exclude a different stationary localized solution or determine an external acceleration law.

Run `OPENBLAS_NUM_THREADS=1 python -B throat25.py`. DOP853 uses relative tolerances $2\times10^{-10}$ on depth 2 through time 12 and $2\times10^{-11}$ on depth 3 through time 1. Sampled total power and energy ranges stay below $6\times10^{-11}$. The checks include the Origin power balance and conjugation symmetry.
