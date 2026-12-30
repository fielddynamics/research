# What reaches the next cells?

**Two initially empty neighbors of the center can jointly recover parity.** Even observers without a shared phase reference can compare their records. One receiver alone retains enough detail to distinguish all sixteen inputs with a time-specific library. That finding limits how much of the transmission can be described as a regenerated bit.

## From one center to a pair of sites

Use the [four-leaf launch](RELAY21.md) on 17 or 41 cells. The input words mark the first paired I Ching digit of the alternating Yang Hui shell. They enter cells 3 and 4 from the outer shell. On the smaller tree their only route to cells 1 and 2 passes through cell 0. On the larger lattice more paths are possible. This study measures the accumulated field in the receiving cells. The [port study](PORTS22.md) measures the instantaneous coupling that drives them.

Write $S=(01)$ and $U=(23)$ for permutations acting on all the tile labels. The spatial reflection for $S$ exchanges sites 1 and 2, whereas $U$ fixes each. Put their 128-tile records in the same labeling,

$$
x=z_{1,\mathrm{tiles}}/\sqrt6,\qquad y=S z_{2,\mathrm{tiles}}/\sqrt6,
\qquad p=(I+U)x/2,\quad q=(I+U)y/2.
$$

In these coordinates the full $S$ operation simply exchanges $x,y$. Consider three of the four joint symmetry sectors,

$$
A=\frac{\|p+q\|}{\sqrt2},\qquad
B=\frac{\|x+y-p-q\|}{\sqrt2},\qquad
C=\frac{\|p-q\|}{\sqrt2}.
$$

They correspond to $(++),(+-),(-+)$ respectively. For synchronized sources, each even word is invariant under at least one of the input permutations $S,U,SU$. The alternating orientation supplies a minus sign under either reflection and a plus sign under their product. These identities persist by equivariance.

| Symmetry fixing the input | Constraint at the receivers | Vanishing sectors |
|---|---|---|
| $S$ | $y=-x$ | $A,B$ |
| $U$ | $p=q=0$ | $A,C$ |
| $SU$ | $y=Ux$ | $B,C$ |

Thus **at most one** of the three amplitudes can be nonzero for an even word. The center rule $\min(A,B)$ extends directly. Taking the median of $A,B,C$ uses the same exact zeros and can recover a signal earlier when one channel is weak. Both choices require the two site phases in a common convention.

An alternative with independent unknown phases is

$$
D=\min_\theta\|p-e^{i\theta}q\|
 =\sqrt{\|p\|^2+\|q\|^2-2|p^\dagger q|}.
$$

For even inputs $p$ and $q$ are equal, opposite or both zero, so $D=0$. This comparison still requires coherence *within* each receiver and joint access to the projected vectors. Its normalization is a distance between two site records, whereas $A,B,C$ are norms of orthogonal components of the paired record. Equal numerical cutoffs therefore need not represent equal noise tolerances.

## Exact leading order

The center has a fifth-order signal. At both receiver sites the first possible amplitude appears three coordinate steps later. With $M=18H$ and $v=4z(0)$, the absolute path count $|M|^j|v|$ vanishes there through $j=7$ on both graphs. The contact force is diagonal along the orbit. A term involving this diagonal needs at least one more step to reach the receivers. The leading term is independent of contact strength.

Use the integer vectors at sites 1 and 2 of $M^8v$ in place of their fields, then divide by $4\cdot18^8\cdot8!$ and include the normalization above. The common propagation phase cancels. For every odd input the exact result is

$$
(A,B,C,D)=t^8(\sqrt K,\sqrt L,\sqrt K,\sqrt{2K})+O(t^9),
$$

$$
K=\frac{110963}{80996710233600},\qquad
L=\frac{27653}{26998903411200}.
$$

For $D$ the minimum over phase is Lipschitz in the two input vectors, so their ninth-order errors stay ninth order in the distance. The integer audit checks all sixteen words. The leading signal can arise through linear propagation alone.

## How much can each read recover?

The table shows the first sample where the score exceeds 0.010 on all odd words and stays at or below it on all even words. Each passing interval lasts through the final sample at 12. Times use a 0.05 grid. The last row instead uses the minimum distance across the 120 pairs of distinct input words in a single receiver, allowing an independent phase for every word.

| Read | 17 cells | 41 cells | 17 cells, second pair 90° ahead |
|---|---:|---:|---:|
| $\min(A,B)$ | 11.60 | 10.45 | None |
| Median of $A,B,C$ | 7.70 | 7.85 | None |
| Independent-phase distance $D$ | 10.30 | 9.30 | None |
| Single-site $\|p\|$ | None | None | None |
| Site 1, all sixteen full tile records | 6.95 | 6.95 | 7.60 |

At time 12 on 17 aligned cells the minimum odd median is 0.016740 and the minimum odd $D$ is 0.013585. Site 1 alone has minimum full-record separation 0.023180. On both aligned graphs every sampled interval spanning the odd values of $\|p\|$ also contains an even value. Even two cutoffs enclosing the odd values would fail. Other local measurements remain possible.

The quarter-cycle control changes the relative phase of the **senders**. Eliminating sensitivity to receiver reference phases cannot undo that preparation change. The full site still distinguishes every input in the offset experiment at late times, while the three joint rules fail. A measurement tailored to each observation time could infer parity by first recovering the original word. A physical mechanism for performing that lookup or relaunching a standard waveform remains to be derived.

Run **OPENBLAS_NUM_THREADS=1 python -B receiver22.py** to repeat the exact path calculation, symmetry checks and sampled tests.
