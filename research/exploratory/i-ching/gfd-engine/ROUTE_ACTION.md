# Which I Ching route closes most closely?

**All six tie on linear energy, real-time action and projective speed.** A different question does distinguish the BBP route 1456. Which launch stays closest to its starting ray for a sufficiently short time? With 4, 2, 1 as amplitudes, the answer depends on the coherence between chambers.

## Exact ties

Use the [six paths from Heaven to Earth](CORE_TEAM.md). For each permutation $(a,b,c)$ of $(1,2,4)$ turn off lines $c,a,b$. The dual route is $(a,b,a+b,7-a)$. Each successive ordered pair labels a hexagram. Pair the corresponding trigram lines bottom first into three base-four digits $i,j,k$. The engine address is $(i\oplus j\oplus k,i,j)$. The three addresses lie in the [Yang Hui shell](UNIFICATION.md) with coefficient 105. All have the same sign within each route.

Let $X$ embed the three addresses in both chambers of one isolated fine cell, $\omega=0$. Direct integer multiplication gives

$$X^*HX=I_6,\qquad X^*H^2X=18I_6.$$

Thus at $g=0$, **every** unit launch on any one of these six-dimensional supports has energy 1 and constant projective speed $\sqrt{17}$, by conservation of both moments. All have [zero action on the trajectory](STATIONARY.md). Even at positive $g$ the initial energy ties at matching intensities because the six tiles belong to distinct contact pairs. For equal amplitudes along a route, the six launches are related by permutations of tetrahedral labels with matching orthogonal origin transformations. These preserve $H$ and the contact pairs. All symmetry-invariant return measurements then tie for the entire evolution.

Conversely, the [shortest complete exchange](TRANSFER_OPT.md) uses the signed profile on all 24 tiles. Its projection onto any one route has power fraction $3/24=1/8$. The signs identify an orientation class of three routes. Neither power nor sign singles out 1456. The six disjoint triples cover 18 of the 24 signed tiles.

## A conditional selection by short-time return

Take amplitudes $w=(4,2,1)/\sqrt{21}$ from the numbers of lost subsets of remaining solid lines, as in the six-path construction. Using these counts as amplitudes is a choice. Launch $z=X(uw,vw)$ with complex $|u|^2+|v|^2=1$. Define $x=2\operatorname{Re}(\bar u v)$ and $m_j=z^*H^jz$. The linear return fidelity obeys

$$|z^* e^{-itH} z|^2
=1-17t^2+\frac{m_4-4m_3+3\cdot18^2}{12}t^4+O(t^6).$$

The first distinguishing coefficient is determined by the score $21(m_4-4m_3)=A+B x$.

| Route | A | B | Strict maximum for |
|---|---:|---:|---|
| 1236 | 15522 | 172 | −1 ≤ x < 0 |
| 1456 | 15378 | 460 | 3/5 < x ≤ 1 |
| 2135 | 15522 | 188 | 0 < x < 1/2 |
| 2465 | 15378 | 428 | never |
| 4153 | 15426 | 380 | 1/2 < x < 3/5 |
| 4263 | 15426 | 332 | never |

At the three interior breakpoints the leading scores tie. For each fixed coherence away from the ties, the strict winner persists for all sufficiently small positive times by analyticity. The calculation gives no common duration over the open intervals. At $x=1$, the route with greatest retention is 1456. At $x=0$, including a single-chamber launch, 1236 and 2135 tie for the highest fourth-order coefficient.

**Optimizing coherence as well as route.** All six slopes are positive. The fourth-order objective over the entire normalized chamber pair therefore selects $x=1$, which requires $u=v$ up to their common normalization and phase. Its unique route is 1456 with score 15838. The next best score is 15806. This removes the need to specify chamber coherence in advance if optimizing this coefficient. The linear energy is identical across the whole search.

This selects one route given a preparation family and a retention criterion. It does not generate the signed BBP deposits, their clock, or an infinite digit traversal. Compare the [oriented current test](MIRROR.md), which depends on the sign convention for circulation.

Run `python -B route_action.py` for the exact projections, symmetry checks, score envelopes and 24 independent JavaScript trajectories. At time 0.01 the engine gives 1236, 2135, 4153 and 1456 at the respective sample coherences −1, 0.25, 0.55 and 1.
