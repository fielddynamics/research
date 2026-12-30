# What survives the nonlinear signed exchange?

**The contact changes the response of an existing probe. It emits zero direct force into the lowest periodic mode.** Both statements hold at finite contact strength on the signed Pascal subspace of the periodic pair at zero crystal momentum. No prescribed scalar source or detector rectification enters the time evolution.

## Four complex amplitudes close exactly

Use the 24 alternating entries of the [I Ching and Yang Hui register](SWING.md) in one column per chamber. In the order A₀, B₀, A₁, B₁, let $X$ place these columns in the 264-dimensional periodic pair, with all origins zero. Then $X^\dagger X=24I$. Sum the four bonds coherently, with unit strength, depth term zero and no external phases. Direct integer multiplication gives $HX=XK$, where

$$
K=\begin{pmatrix}
3&-2&0&b\\
-2&3&0&0\\
0&0&3&-2\\
b&0&-2&3
\end{pmatrix},\qquad b=\begin{cases}
2/3 & \text{resolved},\\
0 & \text{uniform}.
\end{cases}
$$

Each active contact consists of two opposite signs. For $z=Xc$ and $r_j=|c_j|$, the radius in chamber $j$ is $r_j$ on each of its twelve pairs. Write $f(r)=r/(1-r)$. The contact gradient is exactly $N(z)=gX\operatorname{diag}(f(r_j))c$. The dynamics therefore stay on these four columns, and total power $Q=24\sum r_j^2$ is conserved. At $Q=6$ every radius is at most $1/2$. A single resolved bond instead of all four can mix in additional directions, as seen in [the open pair](EXCHANGE_PORTS.md).

## Which signal can be constant?

Take the real normalized lowest eigenvector $u$ of the *linear* periodic pair. It is a fixed reference direction for a probe. The [lowest mode](GRAVITY_POLE.md) is simple and invariant under simultaneous tetrahedral relabeling at zero momentum. In particular its entries match across each complementary contact pair, by the transposition exchanging those faces while keeping channel and child fixed. Thus

$$u^\dagger z=u^\dagger Hz=u^\dagger N(z)=0.$$

This cancellation is pointwise in time, stronger than a zero time average. Changing the rotating frame, extracting harmonics or averaging the same projected amplitude cannot restore a source. A mechanism converting a density or a contact energy into a new force would require its own dynamics.

Now perturb the field by $\epsilon\xi u$ for any complex $\xi$ and small real $\epsilon$. The first variation of each nonzero pair radius vanishes because its two amplitudes have opposite signs. At an empty pair the contact force has zero derivative. For $\sigma_j$ equal to the sum of $u_i^2$ over the 24 signed positions in chamber $j$,

$$
u^\dagger DN(z)[\xi u]=d(t)\xi,\qquad
d(t)=g\sum_j\sigma_j f(r_j).
$$

This is a real, positive diagonal term in the variational equation. The projected probe starts with an instantaneous frequency shift. Multiplication by unequal contact factors also scatters the probe into other modes. This formula alone gives neither its subsequent phase nor a dressed band eigenvalue.

At $Q=6$ use $4r^2\le f(r)\le 2r$ on $[0,1/2]$. The first inequality follows from $r(1-r)\le1/4$. Cauchy–Schwarz gives the uniform bounds

$$ g\min_j\sigma_j\le d(t)\le g\|\sigma\|_2.$$

Every finite-time average satisfies them, even without a common period. The lower bound depends on power and holds on steady states as well. Persistent probe response requires no fluctuating exchange.

## Live checks

Start in B₀ at radius 1/2 and set $g=1$. On each lattice the 129 samples run from 0 to 4. The maximum absolute projected nonlinear force stays below $10^{-15}$.

| Four-bond geometry | $\sigma$ in A₀ and B₁ | $\sigma$ in B₀ and A₁ | Sampled minimum $d$ | Sampled maximum $d$ |
|---|---:|---:|---:|---:|
| Resolved | 0.11962216 | 0.10003174 | 0.10003174 | 0.14779720 |
| Uniform | 0.11111634 | 0.10199813 | 0.10199813 | 0.11954306 |

A separate isolated-cell comparison contracts the site-0 contact derivative against the same resolved reference $u$ without renormalizing its site restriction. For the [native full transfer](NATIVE_CLOCK.md) at power 6 and unit contact strength, the first transfer takes 0.787905770 time units. Integrating with the conserved scalar speed gives mean $d=0.1185302935$. A balanced signed mode at the same power gives 0.1201327110. The **additional** mean probe shift is negative here, even though the total shift stays positive.

The mean [contact energy](RESPONSE_LAW.md) on the exchanging trajectory exceeds the balanced value by 0.6541868105. The diagonal and hopping contributions must be included in the conserved energy. The positive contact excess and the negative shift difference compare two distinct measurements. The contact cost is a scalar on the configuration space. The evolution couples its gradient, which has the same alternating signs as the input.

Run `OPENBLAS_NUM_THREADS=1 python -B rectify.py`. The verifier checks the integer matrix reduction, live JavaScript trajectories against an independently integrated four-amplitude system, and isolated conservation quadrature against Simpson integration with the first transfer as a panel boundary. The periodic runs have relative energy spread below $3\times10^{-9}$. All these tests use the zero-momentum coherent pair or an explicitly isolated launch. They do not exclude other sources, nonuniform mode mixing or responses at finite momentum.
