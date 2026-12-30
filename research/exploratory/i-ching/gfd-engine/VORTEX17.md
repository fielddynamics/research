# A persistent nonlinear TIME circulation

**The resolved lattice supports a stationary current with pronounced power contrast between its two sublattices.** It persists freely once prepared. This establishes existence. The preparation selects an orientation. Nothing in this test shows that an unbiased launch selects it or that the state attracts nearby solutions.

## Building the state

Use the full 264 complex amplitudes of the periodic primitive pair, with all four resolved links at unit coupling, zero momentum, zero depth penalty and contact strength one. A site has 64 addresses in each chamber and four Field Origin components. Each address pairs corresponding I Ching trigram bits into digits $i,j,k$, giving face $f=i\oplus j\oplus k$. The [Chinese Pascal support](UNIFICATION.md) on three distinct digits has 24 words. Select the cyclic triplet 123, 231, 312 on face zero. Their GFD addresses B012, B023, B031 carry the same negative permutation sign. Each has the opposite sign on the other member of its contact. In zero-based indices of the first site the three pairs are $(70,118),(75,91),(77,109)$.

Write $H$ for the full linear matrix. Seek $z(t)=e^{-i\mu t}z$ with

$$
F(z)=(H-\mu I)z+f(z)z=0,\qquad
f_p=\frac{r_p}{1-r_p},\qquad r_p=\|z_p\|/\sqrt{2}
$$

on contact pairs, with zero shift off them. Start Newton iteration by placing opposite amplitudes on the two members of each selected pair, multiplying successive pairs by a third root of unity. An isolated pair has diagonal 1 and coupling $-2$, so the antisymmetric seed uses $r=(\mu-3)/(\mu-2)$. All other coordinates start at zero and then adjust freely. This construction uses the common rotation rate as a solution parameter. It adds no time-dependent drive. The earlier [isolated linear TIME vortex](SWIRL.md) has a different winding.

| $\mu$ | Site 0 power | Site 1 power | Maximum contact radius | TIME current sum |
|---:|---:|---:|---:|---:|
| 10 | 4.93594 | 0.00244060 | 0.857751 | −0.0889114 |
| 12 | 5.12022 | 0.00100455 | 0.891517 | −0.0499652 |
| 15 | 5.29180 | 0.00037386 | 0.919283 | −0.0249731 |
| 20 | 5.45991 | 0.00011307 | 0.943015 | −0.0103665 |
| 24 | 5.54459 | 0.00005423 | 0.953759 | −0.0059708 |
| 30 | 5.63053 | 0.00002233 | 0.963901 | −0.0030498 |

On the twelve TIME edges of chamber B at site zero, every current $-2H_{ij}\operatorname{Im}(\bar z_i z_j)$ is negative and the principal phase increments sum to $-10\pi$. Complex conjugation gives the opposite orientation at identical density. The winding counts phase turns on an internal discrete loop in the real hopping convention. The two-sublattice pattern repeats throughout space. This experiment contains no localized body and gives no evidence on its own for an external gravitational source.

## Integer existence check

Run **OPENBLAS_NUM_THREADS=1 python -B vortex17.py**. It first approximates each root and fixes the phase by setting the imaginary part of coordinate 70 to zero. Remove the matching imaginary equation. On this slice it follows from the others because $\operatorname{Im}(z^\dagger F)=0$ and $\operatorname{Re} z_{70}>1/2$. Use the projected real Jacobian $J$ in 528 coordinates, with identity on the removed coordinate. The iteration preserves the slice.

The certificate treats the linear coefficients as exact multiples of $1/36$ from the native tables. Floating-point iteration only proposes a center and a preconditioner. Round the latter to $R/2^{48}=P$ and the center to $X/2^{90}$, then sharpen the center once using integer arithmetic. On the phase slice the fixed point map is $x\mapsto x-P F(x)$. All following bounds use the maximum vector norm and its induced matrix norm.

* With $A=2^{90}$, floor the scaled radii by integer square root. They lie between $2/A$ and 0.965 in physical units. The contact Jacobian on four real components $v$ is $fI+vv^T/[2r(1-r)^2]$. Rounding $r$ downward changes $f$ by at most $10^3/A$. For the second term use $|v_i v_j|\le 2r^2$ and the rounded radius at least $2r/3$. Differentiating its denominator factor bounds the change in each entry by $10^5/A$. Including final integer floors, $10^6/A$ bounds the row error and the force error at the center. These margins enter the preconditioned tests.
* In a box of radius $10^{-12}$, $r<0.966$. The Jacobian is Lipschitz with constant below $10^6$ there. Indeed, write the contact block as $fI+r f' ee^T$ for the radial unit vector $e$. In Euclidean norm the derivative is bounded by $(4 f'+r f'')/\sqrt{2}$, using $\|de\|\le\|dv\|/\|v\|$. The bound extends by continuity through zero. Converting both input and output norms on a four-component block costs at most a factor four.
* Exact integer products verify $\|P F\|<10^{-12}/4$ at the sharpened center, $\|I-PJ\|<1/8$ there, and $10^{-12}\,10^6\|P\|<1/8$. Thus the map contracts the box into itself with constant below $1/4$. The preconditioner is invertible on the slice. Each box contains an exact solution.
* The edge imaginary products are below $-10^{-8}$ throughout the centers and retain their sign across each box. The line $\operatorname{Re} z+\operatorname{Im} z=0$ misses every vertex by a strict margin. Counting positive-to-negative crossings along the clockwise increments gives five turns.

As an independent numerical check, the live JavaScript engine evolving the two endpoint preparations for one model time unit matches their rotating fields within $6.0\times10^{-11}$ in Euclidean norm. Exact persistence of the prepared solutions alone does not establish their dynamical stability.
