# A signed Pascal shell crosses the link while both cores stay empty

Use two resolved cells, one bond, unit contact strength and zero depth penalty. Launch cell one alone at power six. The receiver is cell two, initially empty. Its power is the integral of the signed link current into the cell. Its internal polarization sums the magnitudes of the vector polarizations of its 32 four-child Hadamard reads. Its core circulation is the Euclidean norm of the divergence-free component of the twelve octahedral edge currents.

## Exact cancellation across a connected pair

Pair corresponding lower and upper I Ching bits to obtain the three four-valued digits $(c,u,k)$ and set $f=c\oplus u\oplus k$. The reflected Yang Hui tests pick 24 distinct-digit words. Set $B_{fcu}=\varepsilon_{cukf}/2$ in the first cell with zero on repeats. This is the transfer launch. It has twelve pairs of opposite signs and vanishing four-child sums.

The port label stays fixed under permutations of the other three labels. These six permutations preserve the local Hamiltonian, resolved overlap and nonlinear contact pairs. The launch transforms by the permutation sign. Phase covariance and uniqueness imply that the field retains this property for the whole regular trajectory. Every positive axial vertex is fixed by a transposition, and the same is true of every negative one. A transposition fixing a coordinate forces its value to equal its own negative. All six core amplitudes in each cell therefore vanish. This holds for both octahedral models. The same conclusion for the four Origin amplitudes follows by the injective six-axis lift. The script checks generators for each possible link label. The argument applies to a single bond with this symmetry.

## Changing one four-child group

Exchange B012 and B013 in the first cell. Their amplitudes have opposite signs. Every tile occupation and every complex parent sum stays unchanged at launch. Port 0 preserves the transposition exchanging labels 2 and 3, under which the swapped field is odd. In the oct model only the antisymmetric Y and Z vector combination survives in the core. It is a complex multiple of one real pattern, so each core edge current vanishes. In the corner model the extra even-axis contrast can also be odd under this transposition. The two patterns can support circulation. Changing to port 2 removes the same symmetry restriction.

## Receiver at model time 1

| Launch | Core | Port | Received power | Polarization | Core power | Core circulation |
|---|---|---:|---:|---:|---:|---:|
| A001 | oct | 0 | 0.006918 | 0.000513 | 0.000507 | 0.00000184 |
| A001 | corner | 0 | 0.006948 | 0.000718 | 0.000524 | 0.00001789 |
| A001 | corner | 2 | 0.102821 | 0.039074 | 0.001007 | 0.00007290 |
| Signed shell | oct or corner | 0 | 0.241519 | 0.015328 | 0 | 0 |
| Swap | oct | 0 | 0.147764 | 0.020300 | 0.000149 | 0 |
| Swap | corner | 0 | 0.148120 | 0.019822 | 0.000456 | 0.00009207 |
| Swap | oct | 2 | 0.183034 | 0.041981 | 0.000194 | 0.00004148 |

The port 0 swap gives a test of the two proposed core laws by changing just the signs within one parent. With the corner law, the receiver TIME A loop is below $10^{-15}$ at time 1 while the core circulates. A nonzero receiver current can develop locally from transmitted amplitudes. The measurements do not identify a transported conserved vortex.

Run `node pair31.js` to emit JSON. We sampled times 0 to 2 at intervals of 1/240. Setting the link strength to zero left the receiver exactly empty for all three corner launches. All rows had total power drift below $3\times10^{-14}$ and absolute energy drift below $7\times10^{-10}$. Simpson integration of link flux recovered receiver power at time 2 within $4\times10^{-10}$. Cut controls used two solver steps per interval. Halving the solver step in the three linked corner runs at port 0 changed the time 1 receiver measurements by less than $10^{-13}$.
