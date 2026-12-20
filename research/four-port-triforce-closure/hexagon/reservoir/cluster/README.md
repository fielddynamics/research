# Microscopic reservoir checks for Chapter 7

[Singer redistribution and equilibrium](singer.md) · [Geometric coupling and feedback memory](duality.md) · [One-cell reservoir](../)

[Chamber exchange and the full-rank obstruction](exchange.md) · Run `python exchange.py` for the reversible completion, sign search and chapter checks.

The cluster calculations below compare prescribed equilibrium measures and driven networks. The geometric completion constructs a closed pair of chambers. The Singer study tests whether feedback in that pair can supply the stationary AQUAL law.

Run `python check.py`, `python relax.py`, `python dilation.py`, `python singer.py` and finally `python audit.py` from this folder with Python 3, SymPy, SciPy and NumPy. The accompanying model.py is the [repository model](https://github.com/fielddynamics/research/blob/ced25c5a6abaaab6fc0a54751cb1b08398b74df2/research/four-port-triforce-closure/v4/model.py). All computations use deterministic enumeration, formulas or linear algebra. The distribution of scalar energy, the covariance of amplitudes and the damping of their means are distinct tests.

## 1. What a fixed energy assumption predicts

Choose one rank-two dipole on stations 0,7,14, with axes $(0,1,-1)/\sqrt2$ and $(2,-1,-1)/\sqrt6$. Let $u$ be half its squared length divided by the baseline mean of that half-square. For a **uniform** sphere of $n$ real modes set $N=n/2$. Two independent squared Gaussian sums before radial normalization give $u/N\sim\mathrm{Beta}(1,N-1)$. This benchmark requires a common energy shell and uniform sampling. The assumed probability measure has no derivation from the dissipative transfer alone.

$$
p_N(u)=(1-1/N)(1-u/N)^{N-2},\quad 0<u<N,\qquad
D_{\rm KL}(p_N\Vert e^{-u})=\ln(1-1/N)+1/(N-1).
$$

The KL follows from $\langle u\rangle=1$ and $\langle\ln(1-u/N)\rangle=-1/(N-1)$. Units are nats. At unit entropy-to-work scale the static tilt gives

$$
Z={}_1F_1(1;N;-Nx),\quad b=1+\partial_x\ln Z,\quad
H_\perp=b/x,\qquad H_\parallel=b'=\mathrm{Var}_x(u).
$$

These are susceptibilities of the corrective vector for a radial load. The Hessian of the residual field energy has eigenvalues $1-H_i$. At zero both corrective values are $(N-1)/(N+1)$, strictly below one for finite $N$. The numerical derivative check in check.py includes the four-mode Langevin benchmark. See sphere.csv. For 1–3 cells use $n=21k$ in the station subspace. The $63k$ control requires access to all nonconstant modes. The tensor hierarchy is already included in one cell. The same $n=63$ describes either three idealized station cells or one fully accessible nonconstant cell.

## 2. Actual swap dynamics

The local rates are $\gamma_c=\ln(9/5)/4$ and $\gamma_l=\ln(3645/16)/12$. The jump generator on means is $\sum\gamma_{ij}(\tau_{ij}-I)$, whose unit-time exponential is the reflected bond. With $a=\ln(9/5)$ and $d=\ln(9/2)$ the bright contrast amplitude rates are $a,2a,3a$, the paired rates $2d,2d+a$ and triple rate $3d$. These are first moments only.

For random unitary jumps, an outer product evolves by conjugation. For one digit its vectorized generator is
$\sum\gamma_{ij}(\tau_{ij}\otimes\tau_{ij}-I_{16})$.
Use the Kronecker sum of three such generators after pairing each digit with its copy. This is the 18-channel Lindblad calculation for the local bond with no interleaved Singer steps. Individual jumps can leave the invariant subspace. The seed is the Chapter 5 signed station vector $v$ from model.py, embedded as $Uv/\sqrt{192}$, and divided by $\sqrt5$ for unit total energy in relax.py.

In relaxation.csv each observable is $\sum_i c_i e^{-r_i t}$, computed by symmetric eigendecomposition, grouping rates to ten decimals and omitting coefficients below $10^{-11}$. The full projectors select tensor factors by count of local circulating components. The invariant rows further project into the 21 stations. Slowest visible nonzero rates there are 1.17557333 (bright), 1.76335999 (paired) and 1.17557333 (triple). This seed exhibits no common rapid decay of both circulating sectors. These rates depend on the observable and preparation.

Independently, the positive Poisson rates generate all of $S_4^3$ with uniform stationary weights. Enumerating $24^3$ permutations gives jump.csv in the unscaled integer station seed convention. The six atomic energies include a zero with probability $1/9$. Hence even after mean normalization the KL to a continuous exponential is infinite. This conclusion concerns the specified finite orbit. It does not exclude an externally randomized initial ensemble.

## 3. A coupled network sensitivity test

No microscopic intercell scattering matrix was supplied. Use an explicit reciprocal averaging family
$A=[(1-g)I_k+g\mathbf1\mathbf1^T/k]\otimes T$
for $g=0,1/4,1/2,1$ with duplicates removed for one cell. Here $T=CM$ or $CSM$ with $M$ the restricted reflected tensor and $S$ the grade sign. This mixing damps relative cell amplitudes. Any passive mixing of norm at most one still gives $\|A\|_2\le5/9$. Hence every undriven finite-second-moment stationary contrast law is zero. Normalizing its energy by the mean is undefined.

As controls introduce independent-in-time Gaussian forcing with covariance $Q$ equal to identity, the block circulating projector or $I-AA^T$. Solve $\Sigma=A\Sigma A^T+Q$. The last choice telescopes to identity. The covariance participation count in real pairs is
$N_{\rm PR}=(\mathrm{tr}\,\Sigma)^2/(2\mathrm{tr}\,\Sigma^2)$.
This counts occupied covariance directions. It need not equal the sphere parameter inferred from a marginal.

Let $e_i$ be the two covariance eigenvalues on the first cell's dipole, $w_i=e_i/\sum e_i$ and $\delta=|w_1-w_2|$. Then $u=\sum w_i Z_i^2$ for independent unit normals. Polar integration gives

$$
p(u)=\frac{e^{-u/(1-\delta^2)}}{\sqrt{1-\delta^2}}I_0\left(\frac{\delta u}{1-\delta^2}\right),
\qquad Z(x)=\prod_i (1+2xw_i)^{-1/2}.
$$

The code integrates $e^{-u}(r\ln r-r+1)$ for $r=p(u)e^u$ to 120 with a small-log expansion. KL values near machine precision should be read as negligible. Only the balanced control has the analytic identity here. Unit-load susceptibilities are from a static tilt of this marginal, with no assumption that a loaded Markov process dynamically realizes that tilt.

See networks.csv for 54 cases and covariances.npz for all full matrices, keyed by step, cell count, mixing percentage and drive. For example `CM_3_50_circulation`. The first cell represents every cell by exchange symmetry. With circulation-only drive at half mixing the participation count grows from 7.003 to 21.005 while KL changes from 0.006428 to 0.006437. More occupied directions do not ensure an exponential port.

## 4. Field normalization

For one exponential pair the entropy cost is $W(b)=-b-\ln(1-b)$. The minimum of $W-xb$ is $-x+\ln(1+x)$. Thus $\mathcal E=x^2/2-x+\ln(1+x)$ and $F(y)=2\mathcal E(\sqrt y)$ gives $F'(y)=\mathcal E'(x)/x=x/(1+x)$ at $y=x^2>0$. The factor two follows from this derivative convention. The number of independently constrained pairs instead multiplies the entropy term relative to work. A scalar amplitude model with a single real pair, two active hexagonal pairs or seven stationary Singer pairs must specify the corresponding work normalization independently. The finite-cell results support a conditional equilibrium model and do not select a physical temperature, carrier or coupling to $g/a_0$.
