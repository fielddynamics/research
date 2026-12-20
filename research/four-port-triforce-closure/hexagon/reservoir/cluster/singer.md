# Does Singer redistribution give the AQUAL equilibrium?

**A local disturbance can reach nearly all 21 stations without producing the required stationary response.** In the output-transport model every localized complementary launch occupies 20.878 to 20.994 effective visible stations in the long-time average. The unit-load correction is 0.487698 in the stationary Gaussian variational test, compared with the AQUAL target 0.5. These two tests concern different quantities. The first measures spatial spread. The second measures the cost of changing a stationary ensemble.

[Cluster study](README.md) · [Geometric completion and memory](duality.md) · [Code](singer.py) · [Recorded output](singer.txt)

## 1. Controlled experiment

Use the same central-zero stations as the [single-cell calculation](../). The visible chamber A and unresolved chamber B each have 21 real coordinates. With $M$ the reflected tensor restricted to stations and $D=\sqrt{I-M^2}$, use

$$
O=\begin{pmatrix}Y M&Y D R\\D&-M R\end{pmatrix},
\qquad Y\in\{I,S,C,CS\},\qquad R=Y^T\ \text{or}\ I.
$$

$C$ advances the Singer cycle and $S=I-2D_2$ gives the four grade signs. The canonical completion rotates the hidden input by $Y^T$. Output transport applies $Y$ only to the visible output. Both preserve total squared norm, have visible block $YM$ and generate the same one-step complementary covariance for isotropic input. They implement different feedback when B is reused. No noise, reset, temperature fit or independent phase randomization is used in the trajectory experiment.

Launch each of the 21 unit vectors and the normalized torsion vector $(e_7+e_{14}-e_9-e_{15}-e_{18})/\sqrt5$ in B, with A empty. For each seed divide the time-averaged visible station energies by their sum to get $p_i$. The participation number $1/\sum p_i^2$ has maximum 21. It measures the uniformity of the visible share and ignores the amount retained in B. [spread.csv](spread.csv) also reports the visible and dipole shares of total energy.

| Transport | Feedback | Localized launch range | Torsion launch |
|---|---|---:|---:|
| $I$ | either | 1.000–1.001 | 5.002 |
| $S$ | canonical | 1.000–1.001 | 5.002 |
| $S$ | output | 1.000–2.455 | 5.699 |
| $C$ | canonical | 4.328–14.101 | 14.111 |
| $C$ | output | 20.943–20.997 | 20.951 |
| $CS$ | canonical | 4.125–14.711 | 16.260 |
| $CS$ | output | 20.878–20.994 | 20.890 |

The strong redistribution in output transport already occurs without grade signs. This result depends on feedback. A single 21-step pass need not approximate the long-time average.

### Direct time series

Let $H$ have the two centered orthonormal dipole axes on visible stations 0, 7 and 14, with zeros in chamber B. Set $P=HH^T$. For a direct orbit $z_j=O^j z_0$, take $u_j=z_j^TPz_j$ divided by its empirical mean. A unit exponential would have variance one and $1-\sum u_j e^{-u_j}/\sum e^{-u_j}=1/2$. This reweighting is a diagnostic on a fixed trajectory. It does not simulate a loaded field.

| $CS$ model | B seed | Variance at 131072 steps | Unit tilt correction |
|---|---|---:|---:|
| canonical | 0 | 2.783004 | 0.836057 |
| canonical | torsion | 1.201614 | 0.530562 |
| output | 0 | 0.895999 | 0.485119 |
| output | torsion | 0.917250 | 0.488571 |

See [trajectories.csv](trajectories.csv) for four observation lengths and [stations.csv](stations.csv) for the final spatial distributions. For any one fixed finite-energy orbit with positive limiting mean, the limiting normalized energy has bounded support. Exact exponential statistics on that orbit are impossible. Orthogonality also preserves the distance between any two initial states. An ensemble prepared with a Gaussian radial distribution is a separate hypothesis.

## 2. An equilibrium test that includes memory

Grant the favorable prior $z\sim{\cal N}(0,I_{42})$ and the mean-vacancy identification $\mathbb E u=1-b$ where $u=z^TPz/2$. At one instant $u$ is exactly exponential for every wiring. Now require that the **changed** ensemble also be stationary under the same closed $O$. This is a specific hypothesis for a static load. A load that changes $O$ or exchanges energy with an environment would require another calculation.

Define the orbit average
$$
G=\lim_{n\to\infty}\frac1n\sum_{j=0}^{n-1}(O^j)^T P O^j
 =\sum_{\zeta}\Pi_\zeta P\Pi_\zeta ,
$$
where the orthogonal spectral projectors group equal eigenvalues of $O$ over the complex numbers. This follows by averaging the geometric series for each pair of phases. In particular $G$ is positive semidefinite, commutes with $O$ and has trace two. The code uses complex Schur decomposition, retains equal-phase blocks and checks separation of the numerical phase clusters. The same calculation on $O^T$ with a seed outer product gives the long-time energies in Section 1. The trace pairing of both calculations is checked for every launch.

Any stationary law with finite second moments gives identical means to $u$ and $\bar u=z^TGz/2$. Tilting the standard Gaussian by $\exp(-t\bar u)$ gives a stationary law with covariance $(I+tG)^{-1}$. It minimizes relative entropy at that mean, since subtracting its cost from any feasible cost leaves a nonnegative KL divergence to the tilt. If $w_i$ are the eigenvalues of $G$,

$$
Z(t)=\prod_i(1+t w_i)^{-1/2},\qquad
I(b)=\sup_{t\ge0}\left[-t(1-b)+\tfrac12\sum_i\ln(1+t w_i)\right].
$$

Use the previous work convention $\mathcal E=x^2/2-xb+\eta I(b)$, so $t=x/\eta$. Consequently

$$
b(x)=1-\tfrac12\sum_i\frac{w_i}{1+xw_i/\eta},\quad
H_\perp=b(x)/x,\quad H_\parallel=b'(x)=\frac1{2\eta}\sum_i\frac{w_i^2}{(1+xw_i/\eta)^2}.
$$

Calibrating **only** $b'(0)=1$ forces $\eta=\mathrm{tr}(G^2)/2$. This is also the infinite-time mean of the Gaussian dipole energy autocorrelation, since the lag-$j$ correlation is $\mathrm{tr}(P(O^j)^T P O^j)/2$ and $\mathrm{tr}(PG)=\mathrm{tr}(G^2)$. Thus memory determines the scale required for the zero-load match in this model. It does not establish that physical field work has this scale.

### Exact criterion and sign of the error

Draw a positive weight $w_i$ with probability $w_i/2$ and write $r=w_i/\eta$. Then $\mathbb E r=1$. The response satisfies the exact gap identity

$$
\boxed{\frac{x}{1+x}-b(x)
=\frac{x^2}{(1+x)^2}\mathbb E\frac{(r-1)^2}{1+xr}\ge0.}
$$

Expand $1/(1+xr)$ about $r=1$ with its exact rational remainder. The linear term averages to zero. Equality at any positive load holds precisely when all nonzero $w_i$ are equal, equivalently $G^2=\eta G$. In that case $I=W/\eta$ for $W=-b-\ln(1-b)$. The isolated 21-station lossless shift gives $G^2=G/7$ as a positive control. Equal spatial occupation alone says nothing about this spectral criterion.

In the small-load limit the residual field current is
$x-b(x)=[\sum_i w_i^3/(2\eta^2)]x^2+O(x^3)$. Its leading coefficient is 1.195146 for canonical $CS$ and 1.082673 for output $CS$, versus 1 for AQUAL. Even after the linear term is cancelled, the cubic energy coefficient differs.

| Transport | Feedback | $1/\eta$ | $b(1)=H_\perp(1)$ | $H_\parallel(1)$ |
|---|---|---:|---:|---:|
| $C$ | canonical | 16.571 | 0.477710 | 0.238299 |
| $C$ | output | 17.003 | 0.488393 | 0.242583 |
| $CS$ | canonical | 16.278 | 0.474546 | 0.235422 |
| $CS$ | output | 16.711 | 0.487698 | 0.242110 |
| Isolated $CS$ on 21 stations | no B | 7 | 0.500000 | 0.250000 |

These are numerical evaluations of the exact criterion. The effective pair count $1/\eta$ is continuous. Proximity to 17 in one case is insufficient to identify it with the reflection trace. See [weights](weights.csv), [stationarity](stationarity.csv) and [response curves](response.csv).

### Two invisible modes in output transport

For $Y=C$ or $CS$, take $a=\sum_{j=0}^{20}Y^je_0$. Then $Ya=a$ and its entries at 0, 7, 14 agree. For either $\sigma=\pm1$,

$$
z_\sigma=\binom{a}{(\sigma I+M)^{-1}Da},\qquad O z_\sigma=\sigma z_\sigma .
$$

This follows from $D^2=I-M^2$ and $R=I$. The dipole annihilates both modes forever. The code checks both vectors and finds numerical rank 40 for $G$ in these cases. This also supplies explicit counterexamples to universal equilibration.

**Chapter 7 conclusion.** The tested lossless redistribution supports approximate port balance in one wiring. Exact AQUAL equilibrium still requires a mechanism selecting the loaded ensemble or altering its dynamics. The flat nonzero spectrum test provides a criterion for further stationary Gaussian models without fitting a finite-load curve.
