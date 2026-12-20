# Six references, the four-tile bond and the 21-station verification

[Reference selection](README.md) · [Full script](verify_hex_and_v4.py) · [Results](results.txt) · [Exact polynomials](polynomials.txt)

## 1. Adjacent signals used as parity amplitudes

These results use the ordered pair $(a_n,b_n)=((y_n)_{k+1},(y_n)_k)$ modulo six with $y_n=U^nDx$ and A then B. The incidence and pair maps are given in [the boundary derivation](hex-boundary/). As in the [constitutive model](../v4/constitutive/), write

$$
\mu_n=\frac{|a_n|^2}{|a_n|^2+|b_n|^2},\qquad
s_n=2\mu_n-1,\qquad
\mathcal P_n=1+4s_n+16=13+8\mu_n.
$$

The normalization is undefined if both amplitudes vanish. On the torsion triple $(0,1,1)$ the six tests give

| $k$ | Step 0 | Step 1 | Step 2 | Step 3 | $\mathcal P_0+\mathcal P_2$ |
|---:|---:|---:|---:|---:|---:|
| 0 | 13 | 17 | 21 | 13 | 34 |
| 1 | 21 | 13 | 17 | 21 | 38 |
| 2 | 17 | undefined | 17 | 17 | 34 |
| 3 | 13 | 21 | 17 | 13 | 30 |
| 4 | 21 | 17 | 13 | 21 | 34 |
| 5 | 17 | 17 | undefined | 17 | undefined |

For any real triple, the balanced step is 1 on even edges and 2 on odd edges. At that step $a=-b$ and the reading is 17 unless both vanish. The other two steps exchange the squared components. Therefore the two complementary readings sum to 34 when defined, using steps 0 and 2 for even references and 0 and 1 for odd references. Every fully defined cycle in this convention obeys

$$
\mathcal P_0+\mathcal P_1+\mathcal P_2=51.
$$

This mean of 17 is a property of the measurement convention. A dark measurement cannot be recovered by cancelling factors. The six-vertex dynamics preserve the norm exactly under the two pair reflections. Their relation to the separate attenuating three-port recurrence in [the wiring study](../v4/wiring/cycle.md) is limited. In general $UDx$ leaves the two-dimensional space of initial differences, even though $U^3Dx=Dx$.

## 2. Sector assembly and transposition rates

The [polygon integration](hex-boundary/verify.py) gives each sector in tile units as $G=\left(\begin{smallmatrix}2&1\\1&4\end{smallmatrix}\right)/18$. Each of the six ordered pairs contributes its central and lateral entries to $W$. Adding $\operatorname{diag}(0,4,4,4)/9$ assumes in-phase reflection of the uncovered tips. For the resulting matrix $F$ one valid mixture is

$$
F=\frac19\sum_{i=1}^3\tau_{0i}+\frac29\sum_{1\le i<j\le3}\tau_{ij}.
$$

The permutation $\tau_{ij}$ swaps the indicated coordinates. This proves existence of a decomposition supported on transpositions. No uniqueness is assumed. Define the classical generator
$$
Q=\sum_{i<j}\gamma_{ij}(\tau_{ij}-I),\qquad
\gamma_{0i}=\tfrac14\ln(9/5),\qquad
\gamma_{ij}=\tfrac1{12}\ln(3645/16)\quad(1\le i<j).
$$

With $d=(3,-1,-1,-1)^T$, set $P=\mathbf1\mathbf1^T/4$, $D_c=dd^T/12$, $D_\ell=I-P-D_c$. The corresponding rates of decay are $0,4\gamma_{\rm cen},\gamma_{\rm cen}+3\gamma_{\rm lat}$. Exponentiating on these orthogonal spaces gives the exact equality

$$
e^Q=P+\frac59D_c+\frac29D_\ell=F.
$$

The per-swap rates are approximately 0.146946666226 and 0.452376910184. A unital density-matrix extension uses jumps $\sqrt{\gamma_{ij}}\tau_{ij}$ and generator $\sum\gamma_{ij}(\tau_{ij}\rho\tau_{ij}^\dagger-\rho)$. The proof of $e^Q=F$ concerns populations. The single discrete random-swap channel and the continuous-time channel need not agree on coherences.

## 3. Spectrum and dyadic reconstruction

Use the [v4 convention](../v4/) with frequencies in $\mathbb F_4^3$ starting at $(1,0,0)$ and advancing by $(a,b,c)\mapsto(\omega c,a+c,b+c)$. The columns $h_i$ of $V$ are $4\mathbf1_{k_i^Tx=0}-1$ on the 64 addresses, so $V^TV=192I$. Restricting the three-digit bond gives $M=V^TF^{\otimes3}V/192$. Let $C$ advance the column index, $D_2$ mark stations $1,4,14,16$, and $S=I-2D_2$. With $T=CSM$, both exact monic polynomials are recorded in [polynomials.txt](polynomials.txt). The independent consistency check is

$$
\det(tI-T^{21})=\operatorname{Res}_z\big(\det(zI-T),t-z^{21}\big).
$$

Both polynomials are square-free. The leading pair estimated numerically for the step is $0.185864265552\pm0.166186014895\,i$. The estimated moduli are $0.249325724216$ for the step and $2.14836898165\times10^{-13}$ for the full return. The boundary recurrence does not give an undamped eigenmode of this tensor operator.

For $v=e_7+e_{14}-e_9-e_{15}-e_{18}$, the matrix $\mathcal B=[v,Cv,\dots,C^{20}v]$ has determinant $-2^{19}$. Its inverse is circulant with first row

$$
8u_0=(-1,0,0,1,0,-1,1,\ 1,0,-2,-1,0,1,-1,\ 1,-2,0,-1,-2,-1,-1).
$$

For coefficients use $\mathcal B^{-1}x$. For the collected correlations $b=\mathcal B^Tx$ the synthesis formula is $x=\mathcal B^{-T}b$. Both inverse conventions are checked explicitly. The denominator 8 follows from inversion. Its appearance in the torsion indicator alone would not imply it.
