# Does transmission require the four-edge loop?

**The center and both downstream receivers retain a readable parity relation when the four square couplings are removed.** In the 17-cell experiment, the downstream comparison first clears its threshold slightly earlier after deletion. This establishes that these four links are dispensable for these particular measurements. It does not exclude a role for other loops.

## What changes in the intervention

Use the 16 synchronized four-leaf launches of [Study 21](RELAY21.md). At the center, tile indices 1 and 20 in A connect to 107 and 126 in B. Each of the four links has matrix element $-2$. Set just these entries and their transposes to zero. Keep every diagonal term, contact pair, exterior interface and initial field unchanged. This intervention changes the Hamiltonian. Both systems conserve power and their respective energies, and the energies agree at launch because the center starts empty.

Let $a=e_1+e_{20}$ and $b=e_{107}+e_{126}$, supported at the center. Then

$$
H_{\mathrm{open}}-H_{\mathrm{intact}}=2(ab^T+ba^T).
$$

Both vectors are invariant under the two lattice reflections $S=(01)$ and $U=(23)$. The change couples only the joint even sector. In linear evolution every other sector has exactly the same generator and initial data. Over all words and samples the maximum absolute change in a center tile after projecting away the joint even sector is $1.19\times10^{-15}$ in the linear control. It reaches $5.61\times10^{-4}$ with contact interactions. These are unnormalized field amplitudes. Nonlinear evolution can mix the sectors of a state without breaking the symmetries of the equations.

The orientation $1\to107\to20\to126\to1$ gives the intact loop current sum divided by total power

$$
C=\frac{4}{6}\operatorname{Im}\left[(z_1-z_{20})^*(z_{107}-z_{126})\right].
$$

This observable uses the two **differences**. The Hamiltonian contribution of the four edges uses the two **sums**. The difference expression can still be calculated after opening the square. It would then measure a correlation. The actual current on every removed edge is exactly zero because its coupling vanishes.

## The first arrivals

An integer walk count on the nonzero support of the two matrices gives identical counts to every center coordinate through step five, and to both receivers through step eight. The first walk counts that differ are at steps six and nine, respectively. Removing an edge can only decrease these unsigned counts. Hence no shortest arrival to the center at order five or to the downstream pair at order eight uses the square. A bounded diagonal contact term cannot contribute at a shortest arrival order. The leading propagation coefficients therefore survive deletion.

## Finite-time results

At each sampled time take the smallest odd-word score. The largest even-word score remains below $10^{-10}$. The read passes when the former exceeds 0.010. The center uses the smaller of the two Study 21 projection norms. Sites 1 and 2 use the [comparison allowing independent phases](RECEIVER22.md). The table gives the first passing time, the downstream score at time 12, and the central power averaged over odd words minus the average over even words at time 12.

| Contact force | Links | Center first | Downstream first | Downstream score | Central power contrast |
|---|---|---:|---:|---:|---:|
| On | Intact | 3.60 | 10.30 | 0.013585 | −0.000164074 |
| On | Removed | 3.60 | 10.05 | 0.013774 | −0.000165487 |
| Off | Intact | 3.55 | 8.00 | 0.015811 | Below $10^{-10}$ in magnitude |
| Off | Removed | 3.55 | 7.95 | 0.014507 | Below $10^{-10}$ in magnitude |

With the contact force, both tests pass at every sample from their first success through time 12. The intact linear downstream read passes from 8.00 through 8.40 and again from 8.85 through 12. These times are on a 0.05 grid. A threshold crossing depends on the field amplitude and the chosen threshold. Its earlier occurrence after deletion does not measure a faster causal speed.

The linear field permits both readouts, which involve nonlinear comparisons. A local power contrast across all four inputs vanishes in either linear control by the degree argument of [Study 21](GRAVITY21.md). Its persistence under nonlinear evolution after opening the loop establishes a four-input effect independent of those four links.

Run **OPENBLAS_NUM_THREADS=1 python -B ablation22.py**. The audit checks matrix support and reflection sectors, budgets at unit intervals, the linear matrix exponential, and the opened nonlinear solution at tenfold tighter integration tolerance.
