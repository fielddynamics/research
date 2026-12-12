# Test 38 · Can one field generate parity in a neighbor?

[Task](TASK.md) · [Verifier](verify_ports.py) · [Traces](series.csv) · [Summary](summary.csv) · [Final receiver states](states.csv) · [Fine scan](refined.json) · [Figure](../test-40-resonant-step/transfer.pdf)

## Finding

**Yes, even if the incoming parity amplitude starts at zero.** The winding state generates the receiving parity signal through a facing port. The signal appears before the receiving Origin responds. This distinguishes the mechanism from exclusive forcing through the Origin, which [Test 35](../test-35-native-midpoint/) excludes for an ideal step. The field model describes occupation transfer. It does not implement the registration of an entire captured cell required by [Stage X](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/BOUND_FIELD_CAPTURE.md).

## Inputs and proof

Use the [native lattice](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/verify_unified_flower.py) and [optical port conventions](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/verify_optical_ports.py). A port $F_s$ selects the three lateral tiles around apex $s$ and the central triangle with normal $s$. Use unit hopping, reverse blocks given by transposition, and the two published interfaces

$$H_{21}=-F_{-s}WF_s^T,\qquad
W=\frac{1}{9}\begin{pmatrix}0&2&2&1\\2&0&2&1\\2&2&0&1\\1&1&1&6\end{pmatrix}
\quad\text{or}\quad W_c=vv^T/54,\quad v=(1,1,1,6)^T.$$

Write $P$ for the core parity signs $p_s=s_xs_ys_z$ padded with zeros and $d=P^Ty/8$ for the receiver amplitude. Its exact equation for sender $x$ and receiver $y$ is

$$i\dot d=3d+\frac{p_s}{72}v^TF_s^Tx.$$

Both kernels have the same last row. A normalized incoming parity eigenvector therefore couples to the corresponding normalized receiver mode with matrix element $+1/12$. More interestingly, the standard launch has no core component. Use $x(0)=Rz/\sqrt{192}$ with lateral rows $s+3t$ of $R$ for apex $s$ and excluded corner $t$ in the same tetrahedron. Then $R^TR=192I$ and each lateral triplet sums to zero. Initially $y=0$. Exact multiplication gives $v^TF_s^THR=56s^T$. Consequently

$$d(t)=-\frac{7p_s}{18\sqrt{192}}(s\cdot z)t^2+O(t^3),\qquad
y_{\mathrm{Origin,scalar}}(t)=\frac{28i}{27\sqrt{192}}(s\cdot z)t^3+O(t^4).$$

No receiver Origin coordinate appears at orders zero through two. The same result holds for each direct neighbor at leading order in the periodic network. For a single bond, the threefold rotation about $s$ commutes with the Hamiltonian, leaves parity invariant, and rotates the three columns of $R$. Averaging the source over these rotations projects it onto $s$. A transverse $z$ therefore gives zero parity at every time on that bond. Equal simultaneous incidence with the same polarization from all four active directions cancels the leading term since the four directions sum to zero.

## Numerical comparison

The fixed circular launch is $z=(1,i,0)/\sqrt{2}$. Normalize the total squared norm to one. Compare an isolated pair with a periodic 54-cell network (1,944 complex coordinates). The table reports the same [111] neighbor at dimensionless time 8. Each simulation checks conservation of norm and energy. The parity column is $8|d|^2$, the share of initial norm projected onto this one receiver mode.

| System | Interface | Receiver norm squared | Parity power |
|---|---|---:|---:|
| Pair | Full | 9.967% | 1.133% |
| Pair | Filtered | 6.002% | 1.196% |
| Network | Full | 7.947% | 0.961% |
| Network | Filtered | 5.077% | 0.931% |

The [Test 34 score](../test-34-four-gains/) is applied conditionally to mean core **intensities** at the four heights. It is invariant to overall amplitude. In a second calculation with a dense eigendecomposition and 40,001 equally spaced times, the full pair peaks at 99.5195% near time 0.6608, below the oxygen and germanium central scores. Only about 0.0084 of 8 time units exceed 99% on this grid. The squared variation there is just 0.00201% of its largest value in the run. These are sampled diagnostics. No time or intensity is calibrated to MeV. The columns in the saved CSV files are rounded to ten decimal places.

Run **python verify_ports.py**. [Test 39](../test-39-released-field/) determines what can remain after disconnection.
