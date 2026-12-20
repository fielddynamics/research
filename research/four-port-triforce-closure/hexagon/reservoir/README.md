# Does the 64-address field supply the AQUAL reservoir?

[Vacancy model](../vacancy/) · [Field work convention](../vacancy/aqual.md) · [v4 coordinates](../../v4/model.py) · [Statistical tests](ensembles.md)

**Result.** The closed field supplies a two-coordinate observable and seven mutually orthogonal copies under lossless transport. It does not select a probability measure or the energy per copy. A balanced Gaussian bath gives the desired exponential marginal exactly. Even under that assumption one must specify whether the field pays for a single pair, the mean per pair, or all seven.

## From 64 addresses to the dipole

Use the central-zero convention of `model.py`. For the 21 frequency representatives generated from $(1,0,0)$ by
$L(a,b,c)=(\omega c,a+c,b+c)$ over $\mathbb F_4$, set
$U_{xk}=4\mathbf1_{x\cdot k=0}-1$ and $N=U/\sqrt{192}$.
Then $N^TN=I_{21}$. A real address field $f$ has station amplitudes $y=N^Tf$.
The normalized trace Hadamard matrix is
$H_{xk}=(-1)^{\mathrm{Tr}_{4/2}(x\cdot k)}/8$.
The code lifts the frequency permutation $\Pi_L$ and the nested reflection to

$$
C_{64}=H\Pi_L H^T,\qquad S_{64}=I-2I_4\otimes(I_4-J)\otimes J,\qquad
J=\mathbf1\mathbf1^T/4.
$$

Their restrictions are the repository's $C,S$. The constant and the other 42 real coordinates outside the invariant sector cannot feed this probe through the tested steps. Each factor and its transpose preserve the 21-space.

Use the previously chosen three-station port $A=[e_0,e_7,e_{14}]$. The six rows of $D$ take ordered differences $pq,rq,rp,qp,qr,pr$ as in [port.py](../flux/port.py). The isometric dipole read is $DA^Ty/\sqrt6$ because $D^TD=6I-2\mathbf1\mathbf1^T$. Hence

$$
P=A(I-\mathbf1\mathbf1^T/3)A^T,\qquad
u=\tfrac12 y^TPy=\tfrac12 f^T G f,\qquad G=NPN^T .
$$

The factor $1/2$ gives mean one for unit covariance. This is a statistical unit. The physical work scale remains to be measured. The choice of triple and coupling to this observable are inputs.

## Which modes feed the port?

Let $d=(3,-1,-1,-1)^T$, $B=J+dd^T/12$, $K=I-B$. The closed Triforce bond is
$F=J+5(B-J)/9+2K/9$. Form the projector onto exactly $j$ circulating factors by summing products with $j$ copies of $K$ and $3-j$ of $B$. Write $Q_j$ for its restriction by $N$.

| $j$ | Full rank | Station rank | Eigenvalues on the dipole of $P Q_j P$ |
|---:|---:|---:|---|
|0|8|7|$1/3,7/9$|
|1|24|0|$0,0$|
|2|24|12|$2/9,2/3$|
|3|8|2|$0,0$|

Indeed the selected frequencies are $(1,0,0),(2,0,2),(2,2,0)$, so the three-circulation component vanishes there. Direct compression gives $A^T Q_2 A=\mathrm{diag}(0,2,2)/3$. The two centered directions $(0,1,-1)$ and $(2,-1,-1)$ give the listed eigenvalues. The bright block fills the deficits exactly. For independent isotropic Gaussian sectors, equal bright and two-circulation variances are necessary and sufficient for an isotropic nonzero dipole, with the three-circulation variance unconstrained at this instant.

## Closed evolution

Both $C_{64}$ and $C_{64} S_{64}$ return after 63 steps. On the station space $Y=C$ or $CS$ returns after 21. For the integer torsion seed $e_7+e_{14}-e_9-e_{15}-e_{18}$, both give nine readings of zero and twelve of $1/3$. Changing overall seed units rescales the nonzero value. No finite orbit samples a continuous exponential law.

For $T=CSM$, $M=N^TF^{\otimes3}N$, one has $T^TT=M^2$. Every nonconstant tensor has at least one contrast factor, so $\|T\|_2=5/9$ (attained by a single central contrast). Thus $\mathbb E\|T^ny\|^2\le(25/81)^n\mathbb E\|y\|^2$. The only stationary distribution of finite second moment on contrasts is concentrated at zero. Keeping the global mean cannot replenish them.

## Why seven enters the free energy

For either lossless $Y$, define $P_i=(Y^i)^TPY^i$. Translation by seven cycles the triple. For $CS$ each successive seven-station block beginning at 0, 7 or 14 has an even number of negative signs (the four negatives occur at 1, 4, 14, 16). Thus $P_{i+7}=P_i$. The first seven supports are disjoint triples. Consequently

$$
R=\sum_{i=0}^6 P_i,\qquad R^2=R,\qquad
\mathrm{rank}(R)=14,\qquad
\bar u=\frac1{21}\sum_{i=0}^{20}\frac{y^TP_i y}{2}=\frac{y^TRy}{14}.
$$

This rank-14 space differs from $Q_2+Q_3$. Its overlap $\mathrm{tr}(R Q_0)$ with the bright sector is $116/27$ for $C$ and $40/9$ for $CS$. The result concerns station transport. The separate six-site boundary evolution in [the vacancy study](../vacancy/) mixes dipole and quadrupole. Multiplying their respective costs would require a joint state space and dynamics.

Take the standard Gaussian prior on stations. Impose a mean $v=1-b$ on $u$. For a single probe the minimum relative entropy is $W(b)=v-1-\ln v$. **If the changed law must remain invariant under $Y$**, the same mean must hold for $\bar u$. The exponential tilt by $\bar u$ itself is invariant, so it solves the constrained problem. For $k=1$ or $7$ let $R_k=P$ or $R$ respectively. The tilted covariance is $\Sigma=I+(v-1)R_k$ and

$$
\min D_{\rm KL}=\tfrac12(\mathrm{tr}\,\Sigma-21-\ln\det\Sigma)
=k(v-1-\ln v)=kW(b).
$$

Optimality among all laws follows by subtracting the KL to the tilted law. The log density ratio is affine in the constrained observable, so the remainder is the nonnegative KL to the optimizer. Equivalently $\bar u$ has gamma shape seven and rate seven. This static cost does not give the path cost of changing a driven v4 stationary state.

## The AQUAL normalization test

Adopt the [collective work and capacity assumptions](../vacancy/aqual.md). Let $\eta$ convert one unit of total relative entropy to dimensionless field energy, $x=|\nabla\Phi|/a_0$, and take the aligned scalar correction $b$. With $h=k\eta$,

$$
\mathcal E=\tfrac12x^2-xb+hW(b),\quad
b_*=\frac{x}{h+x},\quad
\mathcal E_*=\tfrac12x^2-x+h\ln(1+x/h),\quad
\frac{\mathcal E_*'}x=1-\frac1{h+x}.
$$

The deep-field linear current cancels only at $h=1$. Then $\mathcal E_*'=x^2/(1+x)$ and $\mathcal E_*\sim x^3/3$. A single Gaussian pair requires $\eta=1$. A **total** stationary seven-pair cost requires $\eta=1/7$. Averaging the entropy per pair gives the desired coefficient if work is also normalized in those units. Geometry alone supplies no conversion between entropy and field work. For example, taking $\eta=1$ with total stationary cost leaves a linear current coefficient $6/7$. An independent microscopic derivation must fix that conversion and the relation $\mathbb E u=1-b$.

## Reproduce

From this directory with Python 3, SymPy, NumPy and SciPy, run with assertions enabled.

```sh
python verify.py
python drive.py
```

Compare [exact output](exact.txt) and [numerical output](numerical.txt). The scripts import the repository model and six-port differences. The [ensemble calculations](ensembles.md) give the controls and their assumptions.

## Follow-up experiments

[Cluster controls](cluster/) · [Dual-chamber coupling and memory](cluster/duality.md) · [Singer redistribution and the stationary AQUAL criterion](cluster/singer.md)
