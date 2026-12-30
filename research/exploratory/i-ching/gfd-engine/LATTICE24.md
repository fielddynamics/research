# Do the local readings define a potential?

**The four views recover the chosen drive, yet the reconstructed drive fails a closed-path test.** This happens immediately after the [resolved oscillator](STATE24.md) is released into the diamond lattice. The result depends on which real record we assign to the oscillator and how we integrate it along a link.

## From the two chambers to a polar vector

On each contact pair use the [native conjugate drive](LAW24.md) $Y=z/(1-r)$, where $r=\|z\|/\sqrt2$. For this diagnostic extend $Y$ by zero on every unpaired address. Take the 64 real records $d=|Y_B|-|Y_A|$ componentwise. Opposite chambers have opposite face normals, so spatial inversion exchanges them and reverses this signed contrast. Magnitudes remove phase dependence. This choice discards information and is a hypothesis. A separate check uses $d=|z_B|^2-|z_A|^2$ on all addresses. Neither read uses the physical hopping currents.

Write $A_i$ for the four sign triples of positive product. [Proof 42](https://github.com/fielddynamics/research/blob/main/proofs/proof-42-from-the-hadamard-record-to-the-collective-drive/proof.tex) gives the fixed-frame map

$$
u=Ld=\frac18\sum_{i,c,s} A_i d_{ics}.
$$

Each $Q_i$ averages three simultaneous permutations of the address digits, fixing $i$ and cycling the other three labels. We build the four operators independently, verify $LQ_i=A_i A_i^T L/3$ for column vectors $A_i$ and recover $u=3\sum_i LQ_i d/4$ to within $4\times10^{-18}$ on the 41-site run. These are four views of one snapshot. No physical implementation of this averaging is assumed.

## One path with two different answers

A depth-two tree has no loops. At depth three the [actual lattice](LATTICE_SCALE.md) contains twelve hexagons through the root, counting reversal once. Their steps are $A_i,-A_j,A_k,-A_i,A_j,-A_k$ for distinct $i,j,k$. Each bond has length $\sqrt3$ and a nonzero block in the native Hamiltonian. Our first path runs through sites $0,1,5,18,12,3,0$.

For straight bonds with linearly interpolated $u$, the exact integral on $a\to b$ is $w_{ab}=(u_a+u_b)\cdot(X_b-X_a)/2$. A scalar difference must sum to zero around any loop. We verify the rule on a quadratic potential with mixed terms, whose linear gradient integrates exactly on every bond.

Only the root starts populated, at power 0.5268176211. Its equal chambers give zero initial contrast. The instantaneous root velocity is a pure phase change. An empty neighbor $b$ instead has $z_b(t)=-itH_{b0}z_0(0)+O(t^2)$, hence $|Y_b|'(0^+)=|H_{b0}z_0(0)|$ on the contact addresses. The remaining sites have zero first derivative. Applying the same reconstruction and link sum to these right derivatives gives **−0.0125439012** on the first path. This onset uses just the initial Hamiltonian action and persists at larger depths.

| Time | First loop sum | Largest absolute sum | First loop with power contrast |
|---|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 0.25 | −0.00263151 | 0.00500666 | −0.00005420 |
| 0.50 | −0.00642741 | 0.01107685 | −0.00017484 |
| 1 | −0.01234387 | 0.01571653 | −0.00068413 |

All twelve drive sums exceed $10^{-10}$ in magnitude at the three positive times shown. At time 1 the two three-step routes from site 0 to site 18 disagree by 0.01234387. Multiplying by a common nonzero calibration preserves the discrepancy.

## A limit on purely local rules

Suppose a common site-local vector rule must give exact link differences for **all independently allowed initial snapshots**. Change only the root state. This changes each hexagon sum by $(A_i-A_k)\cdot\delta u/2$. The twelve outer products of those difference vectors sum to $32I_3$. Thus all changes vanish only if $\delta u=0$. Under this interpolation a universally compatible local rule must be constant. A restricted family of correlated states, a nonlocal reconstruction or a different link rule could evade the argument. Arbitrary smooth continuum interpolation between the samples is outside this test.

Run `OPENBLAS_NUM_THREADS=1 python -B lattice24.py`. The script checks power and energy, the onset against a step of $10^{-6}$, and all twelve sampled sums. Changing relative tolerance from $2\times10^{-11}$ to $2\times10^{-10}$ changed them by at most $3.9\times10^{-13}$. Enlarging the ball from 41 to 83 sites changed them by at most $1.48\times10^{-8}$. The Proof 42 source used here has Git blob ID `54c0f694ee3e4abaef25871a26f520a3397be74d`.
