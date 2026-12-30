# What the two chambers must share

In the isolated [resolved cell](MODEL.md), every tile can keep exactly the same power forever while the field changes shape. The missing measurement is the relative phase rate. This test uses zero depth penalty, regular contact radii and the native force $F=Hz+N_g(z)$ in $i\dot z=F(z)$. Closure here means a fixed ray, $F=\mu z$ for one real $\mu$. Periodic returns allow additional solutions.

## Inversion and the four Origin components

Write $z=(A,B,o,v)$ with scalar $o$ and three-vector $v$. Spatial inversion sends it to $(B,A,o,-v)$. The even sector is $((A+B)/\sqrt2,o)$ of dimension 65. The odd sector is $((A-B)/\sqrt2,v)$ of dimension 67. Let $D=H_{AA}$, $C=H_{AB}$, $d_i=[f_i=c_i]$ and $T_f$ denote the tetrahedral vertex row. In these orthonormal coordinates the two linear blocks are

$$
H_\pm=\begin{pmatrix}D\pm C & W_\pm\\W_\pm^T&0\end{pmatrix},
\qquad W_{+,i}=-d_i/\sqrt2,\quad W_{-,i}=d_i T_{f_i}/\sqrt2.
$$

The contact force commutes with inversion as a nonlinear map. For each pair, let $k_A,k_B$ be the respective real shifts $gr/(1-r)$. In the transformed surface coordinates the diagonal shift is $(k_A+k_B)/2$ and the off-diagonal shift is $(k_A-k_B)/2$. Each pure sector stays invariant. A mixed field generally couples them, so project the force **after** evaluating it at the entire field.

Let $x_j,F_j$ denote matched blocks of the field and its force. For a populated block define $P_j=\|x_j\|^2$, $\mu_j=\Re(x_j^\dagger F_j)/P_j$, $E_j=\|F_j-\mu_j x_j\|^2$. For an empty block take $E_j=\|F_j\|^2$. Completing the square gives

$$
\min_{\mu\in\mathbb R}\|F-\mu z\|^2
=\sum_j E_j+\frac{1}{P}\sum_{j<k}P_j P_k(\mu_j-\mu_k)^2,
\qquad P=\sum_j P_j .
$$

Only populated blocks enter the second sum. Each local residual must vanish and every populated block must agree on frequency. This applies to the two inversion sectors and equally to a split into A, B and the Origin. Discarding a force on an empty component would miss leakage. Below $\rho$ denotes the square root of this minimum divided by $\sqrt P$.

## Constant powers with an evolving relative phase

Use the signed [Yang Hui pattern](NATIVE.md) and the base pattern $h_i=[f_i=c_i](1+2[f_i=u_i])$. For $X=(\chi,\chi,0_4)$ and $Y=(h,-h,0_4)$ integer multiplication gives $HX=X$, $HY=2Y$, and squared norms 48 and 96. The supports are disjoint. All contacts are on X, so the following is an exact solution of total power six for every initial relative phase $\phi$.

$$
z(t)=\tfrac14 X e^{-i(1+g/3)t}+\tfrac{\sqrt2}{8}Y e^{i\phi-2it}.
$$

Each component has constant modulus. Every current divergence and the net interchamber flux vanish throughout. At $g=1$, the two rates are $4/3$ and $2$, with best common rate $5/3$ and $\rho=1/3$. At $\phi=0$ every edge current also vanishes initially. The relative phase turns by a full cycle in $3\pi$. Thus an exact return and constant powers coexist with a moving ray.

At $g=3$ the two rates coincide for any $\phi$. With $\phi=\pi/2$ the largest absolute edge current is $\sqrt2/8$, sustained while the shape stays fixed. Vanishing edge currents at one instant are neither necessary nor sufficient for closure.

## Complete signed family at power six

For $(a\chi,b\chi,0_4)$ the force amplitudes are $(3+k_A)a-2b$ and $(3+k_B)b-2a$, with pair radii $|a|,|b|$. The cross term rules out one empty chamber and forces a real relative sign at closure. Remove common phase and set $a=p$, $b=sq$ with $p,q>0$ and $s=\pm1$. The difference in chamber rates factors as

$$
\mu_A-\mu_B=(p-q)\left(\frac{g}{(1-p)(1-q)}+\frac{2s(p+q)}{pq}\right).
$$

Equal magnitudes close at $3-2s+gp/(1-p)$. For $g\ge0$, unequal magnitudes require opposite signs and $g=2(p+q)(1-p)(1-q)/(pq)$. At power six $p^2+q^2=1/4$. With $S=p+q$, the required strength is $2S+4S(1-S)/(S^2-1/4)$ on $1/2<S<1/\sqrt2$. Its derivative is $2-4(S^2-S/2+1/4)/(S^2-1/4)^2<0$. The strength falls from infinity to $9\sqrt2-8$. Above this threshold exactly two unequal solutions occur up to common phase, exchanged by chamber inversion. The threshold belongs to the equal branch.

For $p=3/10,q=2/5,s=-1$, all edge currents vanish at preparation. At $g=1$ the chamber rates $128/21$ and $31/6$ give $\rho=78/175$. At $g=49/10$ both equal $233/30$. These are existence tests within the signed family and imply no stability or dynamical selection.

Run `OPENBLAS_NUM_THREADS=1 python -B dual29.py` for the integer block identities, exact rational controls, direct force checks and 24 complex random trials. The script writes `../scratch/close29/dual29.json`.
