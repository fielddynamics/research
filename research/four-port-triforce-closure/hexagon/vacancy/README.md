# Where could the logarithmic vacancy cost come from?

**The six-vertex reflections alone do not fix a free energy.** They do identify a two-dimensional dipole subspace. With a specified statistical model, its two real amplitudes give the dimensionless free-energy cost

$$
\boxed{W(b)=-b-\ln(1-b),\qquad 0\le b<1.}
$$

The calculation below takes no logarithmic penalty, constitutive function or screening rate as input. It assumes a quadratic, equilibrated fluctuation reservoir and identifies the remaining shared capacity with a normalized **mean squared** fluctuation. An isolated fixed-energy ensemble on the same four active modes gives a different law. This distinction matters for any claim of microscopic uniqueness.

[Hexagonal geometry and AQUAL elimination](aqual.md) · [Dynamics, alternative mechanisms and falsification](alternatives.md) · [Earlier collective settlement proof](../../../../proofs/collective-tetrad-settlement/) · [Earlier load test](../carrier/kinetic.md)

## 1. What the reflections actually determine

Adopt the [six-site boundary](../hex-boundary/) and [port.py](../flux/port.py). With labels $pq,rq,rp,qp,qr,pr$, let $A,B$ pick the first and second labels, $D=A-B$, $R$ the one-site shift and $U=(BB^T-I)(AA^T-I)$. Define

$$
L=2I-R-R^T,\quad P=DD^T/6,\quad
C=I-(I+R^2+R^4)/3,\quad Q=C-P.
$$

$P,Q$ are orthogonal rank-two projectors with $LP=P$ and $LQ=3Q$. They comprise the four-dimensional active space of $C$. We restrict to that space here. These angular harmonics differ from the three-dimensional parallel and perpendicular derivatives of the field. Two real dipole coordinates are available even though a complex traveling wave would have additional quadratures.

The exact identities $U^3=I$, $PUP=PU^2P=-P/2$ and

$$
\frac13\sum_{j=0}^2 (U^j)^T P U^j=\frac C2
$$

give dipole power fractions $1,1/4,1/4,1$ from a pure dipole launch. The mean fraction is $1/2$ for every nonzero active launch. A single trajectory repeats after at most three steps. Neither the mean fraction nor the deterministic trajectory provides a continuously variable capacity or samples a thermal ensemble.

A second direct test uses the generating function of closed walks. With weight $b$ per step,

$$
-\ln\det(I-bU)=\sum_{j\ge1}\frac{b^j}{j}\operatorname{tr}(U^j)
=-2\ln(1-b^3).
$$

Its first term is $2b^3$. The proposed cost starts at $b^2/2$. This common loop-counting prescription fails even after multiplication by a constant. It is one candidate calculation, not a ban on nonlinear interface models.

## 2. State counting before specifying a cost

Use real orthonormal dipole coordinates $z_1,z_2$ in units of baseline root-mean-square amplitude. Let $u=(z_1^2+z_2^2)/2$. The energy convention is equal quadratic weight per whitened coordinate. In particular, a Laplacian-only Hamiltonian giving modes unequal stiffness would need a separate dynamical justification for whitening. Here squared norm is the invariant of the reflection map.

To generate reference fluctuations without positing the desired density, include $N-1$ more pairs and give the $2N$ real coordinates uniform surface measure on the sphere of squared radius $2N$. Uniformity is a statistical assumption beyond invariance under $U$. In polar coordinates for each pair, $dz_1 dz_2=du\,d\theta$. Integrating all angles leaves uniform measure on the simplex $\sum_i u_i=N$. The remaining volume at fixed $u_1=u$ is proportional to $(N-u)^{N-2}$. Thus

$$
p_N(u)=\frac{N-1}{N}(1-u/N)^{N-2},\quad 0\le u\le N,\quad N\ge2.
$$

The mean is 1 and the variance is $(N-1)/(N+1)$. The large-reservoir limit is $p_0(u)=e^{-u}$ on $u\ge0$ (subscript 0 denotes the unloaded reference). The same law follows from two independent standard Gaussian amplitudes in a canonical ensemble. Exponential power here means the squared radius of a real Gaussian pair. A six-site hexagon does not supply infinitely many independent modes.

## 3. Minimum work at prescribed mean vacancy

Identify the remaining capacity with $v=\mathbb E[u]=1-b$, restricting to depletion $0<v\le1$. This identification is on the ensemble mean. Individual values of $u$ may exceed one. If the microscopic vacancy must lie in $[0,1]$ on every trial, this mechanism cannot apply directly. A variable bounded by one with baseline mean one has no baseline variance.

For a fixed-temperature canonical model with unchanged reference Hamiltonian, the excess free energy measured in units of $k_BT$ is the relative entropy $D_{\rm KL}(p\Vert p_0)$. The same quantity is a statistical rate function without assuming a literal temperature. For the finite fixed-energy example below only the latter interpretation is needed. Minimize this cost over distributions with mean $v$. Introduce a nonnegative multiplier $t$ and form

$$
Z(t)=\int_0^\infty e^{-tu}p_0(u)\,du=\frac1{1+t},
\qquad p_t=Z(t)^{-1}e^{-tu}p_0.
$$

The mean is $-\partial_t\ln Z=1/(1+t)$, hence $t=1/v-1$. For any competing distribution of the same mean,

$$
D_{\rm KL}(p\Vert p_0)=D_{\rm KL}(p\Vert p_t)-tv-\ln Z(t).
$$

Nonnegativity gives the unique minimum at $p=p_t$. Substituting the computed multiplier gives

$$
\boxed{I(v)=v-1-\ln v,\quad W(b)=I(1-b)=-b-\ln(1-b).}
$$

The linear term is the change in mean quadratic energy, and the logarithm comes from the change in fluctuation volume. No tangent subtraction has to be fitted. The coefficient is per two real quadratic coordinates in the stated free-energy units. Equating that scale to the normalized field work requires a physical calibration.

## 4. What is necessary within this mechanism?

The converse is a useful check. Within exponential tilting of a nonnegative statistic with baseline mean one, $I'(v)=-t$. If $I(v)=v-1-\ln v$ throughout $0<v\le1$, then $v(t)=1/(1+t)$. With $Z(0)=1$ this forces $Z(t)=1/(1+t)$ for all $t\ge0$. Uniqueness of the Laplace transform forces an exponential baseline distribution. Gaussian coordinates are sufficient but not necessary for that radial law.

A separate prediction is $\operatorname{Var}_t(u)=-dv/dt=v^2$. The coefficient of variation is one at every load. This is a stronger test of the model than fitting one mean at the crossover. The multiplier is a conjugate force, not intrinsically the measured acceleration.

## 5. Check with a finite bath

For finite $N$ compute $Z_N(t)=\int_0^N e^{-tu}p_N(u)\,du$, $v_N=-\partial_t\ln Z_N$ and $I_N(v_N)=-tv_N-\ln Z_N$. Independent numerical quadrature and uniform-sphere sampling give the following. Monte Carlo estimates use importance weighting, 120,000 independent baseline draws for each size, a fixed seed and five loads. They check the calculation, not physical equilibration.

| Real pairs $N$ | $b_N(1)$ from quadrature | Sample estimate | Load at $b=1/2$ | Cost at $b=1/2$ |
|---:|---:|---:|---:|---:|
| 2 | 0.31304 | 0.31268 | 1.79676 | 0.40864 |
| 3 | 0.39070 | 0.39209 | 1.44402 | 0.30940 |
| 8 | 0.46554 | 0.46590 | 1.13793 | 0.22819 |
| 24 | 0.48925 | 0.48925 | 1.04301 | 0.20396 |
| 128 | 0.49804 | 0.49522 | 1.00786 | 0.19511 |
| Infinite | 0.50000 | — | 1 | 0.19315 |

See [all 35 cases](reservoir.csv) and [sampling log](reservoir.txt). The numerical sizes are illustrative. There is no identification of $N$ with the number of stations, addresses or ports.

## Reproduce

Run in this directory with assertions enabled. Tested with Python 3.12, SymPy 1.14, NumPy 2.3.5 and SciPy 1.17. The geometry and dynamics scripts import the existing hexagonal port model. The sampling script regenerates the CSV.

```sh
python geometry.py > geometry.txt
python thermodynamics.py > thermodynamics.txt
python dynamics.py > dynamics.txt
python reservoir.py > reservoir.txt
```

| Verification | Program | Results |
|---|---|---|
| Ring projectors, closed walks, frame and harmonics | [geometry.py](geometry.py) | [output](geometry.txt) |
| Large-bath marginal, minimum work, closed counterexample, AQUAL | [thermodynamics.py](thermodynamics.py) | [output](thermodynamics.txt) |
| Phase, stationarity and blocked trials | [dynamics.py](dynamics.py) | [output](dynamics.txt) |
| Finite bath quadrature and Monte Carlo | [reservoir.py](reservoir.py) | [output](reservoir.txt) |

[Testing the 64-address reservoir](../reservoir/) connects the dipole to the circulating tensor modes and compares the single-pair cost with a stationary Singer ensemble.
