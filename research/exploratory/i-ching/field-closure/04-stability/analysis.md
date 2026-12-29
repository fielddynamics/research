# The recursive and symmetry identities

This calculation uses the [GFD Pascal convention](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/exploratory/i-ching/pascal-synthesis) and the unit-coupling [Study 22 model](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/aperture-source/source.py). The stability and normalization results below are extensions. All times are dimensionless.

## Pascal multiplicities and the missing transition formula

Write $h=2^{n-3}$ and $M=8h-1$. Each bit of $M$ goes to one of four bins. The largest one, two and three bins contain at least $4h,6h,7h$ respectively in total. The sorted vector $(4h,2h,h,h-1)$ attains these bounds. Strict convexity of the log factorial and of the square gives the 24 simultaneous multiplicity maxima and radius minima. The minimum squared radius is $(24h^2+8h+3)/(64h^2)$. For a fixed first pair $ij$ the earlier raw-weight limit in unit tetrahedral coordinates is

$$
4\sqrt h\,(p_n-P_{ij})\ \Rightarrow\
G\,\frac{v_k-v_\ell}{\sqrt8},\quad G\sim\mathcal N(0,1),\quad P_{ij}=(3v_i+v_j)/8 .
$$

This uses both sides of the contact. Conditioning on one of the two third digits instead restricts the leading Gaussian to a half-line. The 24 extremal cells carry asymptotic mass $2/(A\sqrt{\pi h})$ with $A\simeq1.645864885$. Their limiting mass is zero even though all the weight concentrates at the twelve contacts.

For any word $w$ with totals $e$, appending $d$ gives the exact ratio

$$
\frac{C(wd)}{C(w)}
=\frac{(2M+1)!}{M!}\left(\prod_i\frac{e_i!}{(2e_i)!}\right)\frac{1}{2e_d+1}.
$$

Sum over $d$ to get the total refinement factor. This depends on the full exponent vector. Normalizing **within** a parent gives probabilities proportional to $(2e_d+1)^{-1}$ and $(45,15,9,5)/74$ in the requested order at the first split. This defines a consistent branching process once an initial law is chosen. It changes the raw depth marginals. Recovering all raw marginals requires redistribution between parents or abandoning prefix consistency.

## The symmetry protects an invariant trajectory

Let $H$ be the four-character matrix of $V_4$, with row 0 all ones and $HH^T=4I$. Append the missing label $\ell$ to each distinct address $ijk$, and let $\chi_{ijk\ell}$ be its permutation sign. Write $V$ for the matrix of the four oriented triangles $v^{(t)}$, with $v^{(0)}$ positive on $1\to2\to3\to1$. Then

$$
V^TV=8I-2J,\qquad U_a=\frac{1}{\sqrt{32}}\sum_t H_{at}v^{(t)},\quad a=1,2,3.
$$

Here $J$ is all ones. The $U_a$ are orthonormal. Translation by $c$ multiplies $U_a$ by $H_{ac}$ and leaves $\chi$ fixed. A locally unique equivariant evolution preserves exactly invariant data. An equivariant nonlinear term can still couple a signed background to a nontrivial perturbation. The product of a trivial and a nontrivial character has the latter character. This distinction allows instability while preserving exact cancellation.

## What the three probes measure

Define the unnormalized third-slot character reads $(F_a b)_{ij}=\sum_{k\ne i,j}H_{ak}b_{ijk\ell}$, with the remaining label $\ell$ implicit. These are the Walsh transforms of the four centered masks. Their nontrivial rows sum over characters as follows,

$$
F_a\chi=\sqrt{32}\,U_a,\qquad
s_a=\frac{U_a^T F_a b}{\sqrt{32}},\qquad
\alpha=\chi^T b/24=(s_1+s_2+s_3)/3 .
$$

The maps $F_a$ are orthogonal under the matrix inner product. The three scalar matched measurements overlap. With $m_a=F_a^T U_a$ their Gram matrix is $I+J$ and $\sum_a m_a=\sqrt2\chi$. To see the off-diagonal terms, a matched measurement only uses words with $H_{ak}\ne H_{a\ell}$. On those words $m_a=\chi/\sqrt8$. Each word contributes to exactly two channels. Subtracting the shared component leaves two independent contrasts.

## Current and its direction

Take $a_j^{(s)}=U_s^\dagger z_j$ on the lateral arrays of chamber $j$. The [native cross block](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/native-transfer) interchanges triangles at unit gain. For $i\dot z=Hz+\mathcal N(z)$ and the first slot conjugated, the cross contribution to the derivative of the TetA triangle norm squared is

$$
J^{\rm tri}_{B\to A}=2\operatorname{Im}\sum_{s=1}^3\overline{a_A^{(s)}}a_B^{(s)} .
$$

Translation multiplies both factors by the same sign. Reversing the current direction changes the sign. If $u_s=\sqrt2 U_s$ and $\hat c_j^{(s)}=u_s^\dagger z_j/2$, the prefactor in these coordinates becomes 4. A nonzero exchange current measures transfer. It does not establish a persistent loop of bond currents. [Study 22's two-cell current](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/aperture-source/study.tex) has its own state space.

## Can the exchange persist in one direction?

Write $P$ for the orthogonal triangle projector. The native aperture link enters TetB only. In TetA the triangular equations close as $iP\dot z_A=Pz_A+Pz_B$. Thus for every solution of the model

$$
\frac{1}{T}\int_0^T J^{\rm tri}_{B\to A}\,d\tau
=\frac{\|Pz_A(T)\|^2-\|Pz_A(0)\|^2}{T}\longrightarrow0.
$$

Total norm is conserved and finite. This rules out sustained one-way transfer in the closed model. A circulating bond current with zero accumulation is a separate question.

## The scope of the relaxation formula

With $Ct=B_s s+B_d d$ feasible, the minimum Euclidean norm solution is $C^+(B_s s+B_d d)$. This gives the leading hidden response if its quadratic norm is minimized before evaluating the excess. For matched magnitudes, hidden contrast zero in the equal control, and $|t_e|=\kappa|d_e|$ in the opposite control,

$$
\eta_{\rm eff}=(1+\kappa^2)/2,\qquad
\rho_{\rm weak}=\big((1+\kappa^2)/2\big)^{3/2}.
$$

A nonzero equal-control contrast changes the denominator. Minimizing only the cubic excess can also change the optimizer. For instance, take two contacts with $s=0$, $d=(1,2)$ and $t_1+t_2=1$, with all quantities scaled down together. At the least-norm split $t_1=t_2=1/2$, the marginal cubic costs are proportional to $t_e\sqrt{d_e^2+t_e^2}$ and differ. The connected-potential constraint in the earlier twelve-region test is more restrictive still. Convexity of the vacancy term alone cannot rule out a bifurcation of the full constrained Hamiltonian.

## An exact periodic orbit of the 60-coordinate model

At each contact let $m=(b_++b_-)/2$, $d=(b_+-b_-)/2$, $r^2=|m|^2+\eta|d|^2$ and $\mathcal N_\pm=r(m\pm\eta d)/(1-r)$. Set $q=r/(1-r)$. In the [Study 21 linear cell](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/tetrad-comparisons) the 60-vector $(\chi,0)$ has zero eigenvalue. Every pair is opposite. For any $0<\eta\le1$ and $0<r<1$ an exact solution of Study 22 is therefore

$$
b(\tau)=\frac{r}{\sqrt\eta}\,e^{-i\eta q\tau}\chi,\qquad z_{36}(\tau)=0 .
$$

This is a prepared, translation-invariant signed orbit. It has enough symmetry to make the stability question time independent in a rotating frame.

## The triangle block

Fix a tip $t$. The four aperture vectors $f_j(w)=\chi_w[w_j=t]$ for $j=1,\ldots,4$ and the two chamber triangles $v^{(t)}$ each have squared norm 6 on disjoint supports. The shell swaps positions 1 with 2 and 2 with 3, reversing the sign on each swap. The aperture-to-chamber link sends $f_3,f_4$ to opposite triangles and kills the first two. This gives the exact restricted matrix

$$
H_6=\begin{pmatrix}
-1&1&0&0&0&0\\
1&-2&1&0&0&0\\
0&1&-1&0&0&-1\\
0&0&0&0&0&1\\
0&0&0&0&1&1\\
0&0&-1&1&1&1
\end{pmatrix}.
$$

Let $C$ project onto the last two coordinates and $M=(e_3-e_4)(e_3-e_4)^T/2$. The physical pair mean projects onto $M$ because the basis already includes $\chi$. The difference projector is $D=I-C-M$. On the rotating orbit a purely imaginary increment leaves the radius unchanged to first order. A real difference increment differentiates both the response and its prefactor. Subtracting the carrier frequency gives

$$
L_-=H_6+q[(1-\eta)M-\eta C],\qquad
L_+=L_-+\eta q(1+q)D .
$$
$$
\frac{d}{d\tau}\binom{x}{y}=
\begin{pmatrix}0&L_-\\-L_+&0\end{pmatrix}\binom{x}{y},
\qquad \delta z_{\rm rotating}=x+iy .
$$

The common vector $(1,1,1,1,0,0)$ separates. Set the first four coordinates to sum to zero, leaving five complex coordinates. The four tip copies on this complement span three equivalent blocks, one per nontrivial character. Indeed averaging any $f_j$ over translations gives $\chi/4$. The common vector disappears in each nontrivial Walsh combination. The rest of the 60-coordinate linearization can have other instabilities. This invariant block already contains all three chamber triangle directions.

## A certified growing mode at half capacity

Set $\eta=1$ and $r=1/2$, hence $q=1$. In the five-dimensional complement, $z=\sigma^2$ for growth exponent $\sigma$ satisfies

$$
\det(zI+L_-L_+)=z(z^2+2z-2)(z^2+7z+9).
$$

There is a positive root $z=\sqrt3-1$, hence $\gamma=\sqrt{\sqrt3-1}=0.8555996772\ldots$. This is a true exponential instability of a periodic orbit. A rotating frame is unitary and has the orbit's period. The Floquet multiplier over one period is $e^{2\pi\gamma}$. The following real vectors verify the mode directly, with $\beta=(1+\sqrt3)/2$,

$$
x=(1+3\beta,0,-1-2\beta,-\beta,-\beta,1)^T,\qquad
y=-\gamma^{-1}(1+3\beta,\beta,-1-\beta,-3\beta,1,1)^T.
$$

They obey $L_-y=\gamma x$ and $-L_+x=\gamma y$. Both chambers participate. With a small real seed $\delta(x+iy)$ in a tip copy, the leading exchange current into A is $12(1+\beta)\delta^2 e^{2\gamma\tau}/\gamma$ at fixed time. The four choices of $t$ give the same growth rate. No preferred tip is generated by the exponent. Numerically diagonalizing the full linearization gives the same maximal rate in each nontrivial sector. The invariant sector has maximal rate 0.811411, with no triangle projection.

## Where instability first appears

The exact root count in the triangle block gives the following open intervals starting at radius zero. Endpoints are rounded. No assertion about boundedness at a multiple root is needed.

| Sensitivity | Initial interval with no exponential growth | First instability above the endpoint |
|:---|:---|:---|
| $1$ | $0<r<0.0765015324$ | Complex pair of squared exponents |
| $1/2$ | $0<r<0.4710982857$ | Positive real squared exponent |

The verifier forms $p(z,q)=\det(zI+L_-L_+)$, isolates every positive root of $p(0,q)\operatorname{disc}_z p$ by rational intervals, and counts positive and negative roots of $p$ at a rational point in each intervening interval. The root types cannot change inside those intervals. The thresholds belong to the signed orbit, not to arbitrary states reaching that radius.

There is also an exact high-occupancy result for fixed $0<\eta\le1$. The limit of $q^{-10}p(q^2 s,q)$ as $q\to\infty$ is

$$
(s+\eta^2)^2(s+(1-\eta)^2)
\left(s^2-\tfrac72\eta s+2\eta^2\right).
$$

The two simple positive roots are $\eta(7\pm\sqrt{17})/4$. The faster growth rate is asymptotic to $q\sqrt{\eta(7+\sqrt{17})/4}$. The barrier strengthens the instability on this family. A finite-energy unitary trajectory with fixed norm and bounded linear energy cannot reach the divergent barrier. This limit compares different preparations.

## What happens in the nonlinear equations?

The numerical test integrates all 60 complex coordinates. Only the initial data contain a seed. The Hamiltonian, vacancy law, and links stay unchanged throughout each run. The exact half-capacity orbit with no perturbation keeps both chambers empty. With coefficient $10^{-8}$ on the unstable vector, the TetB triangle gain at time 8 is **938.9405**. The linear prediction is **938.9830**. Using $10^{-7}$ gives 938.5574. The growth is a small-perturbation result, with no implication of indefinite exponential amplification.

## A phase seed with both chambers empty

Start on that same orbit and multiply only the six incoming records with $\ell=t$ by $e^{i\delta}$. Neither chamber contains a triangle or any other amplitude at the start. The shell swaps never change $\ell$, so this phase change leaves the shell energy zero. The pair radii at $\eta=1$ stay at $1/2$, and the norm and total initial energy are unchanged. This is a directional seed, even though it costs no initial energy in this model.

In rotating coordinates the initial derivative with respect to $\delta$ is $(0,e_4/2)$. The left growing eigenvector is $(y,x)$, so its coefficient along the right eigenvector is $x_4/(4x^Ty)=\gamma(5\sqrt3-6)/312\ne0$. For $c_B=(v^{(t)})^Tz_B/6$ the large-time linear response obeys $|\partial_\delta c_B|\sim0.01122145e^{\gamma\tau}$. The table compares finite-time linear evolution with the nonlinear solution for $\delta=10^{-7}$ radians.

| Time | Nonlinear $\lvert c_B\rvert$ | Linear prediction for $\lvert c_B\rvert$ |
|---:|---:|---:|
| 0 | 0 | 0 |
| 4 | $2.57046\times10^{-8}$ | $2.57046\times10^{-8}$ |
| 8 | $1.04908\times10^{-6}$ | $1.04908\times10^{-6}$ |
| 12 | $3.22859\times10^{-5}$ | $3.22892\times10^{-5}$ |
| 14 | $1.78628\times10^{-4}$ | $1.78728\times10^{-4}$ |

At time 14 the projected exchange current into TetA is $4.48\times10^{-7}$. The signed aperture was already present. This calculation establishes conversion from phase bias under native dynamics. A mechanism choosing the bias must still be supplied.

## After the initial growth

At $\eta=1$ the six-coordinate space also closes under the nonlinear force. The first two position classes each have an opposite-sign partner in the same class. The last two classes pair with each other. Their radii are thus $|b_1|, |b_2|$ and $\sqrt{(|b_3|^2+|b_4|^2)/2}$ for both remaining classes. Continuing the $10^{-7}$ phase test in this exact subspace gives $J^{\rm tri}_{B\to A}=+0.10968$ at time 22 and $-0.19345$ at time 24. The exchange reverses.

The unrestricted 60-coordinate solver agrees within $1.5\times10^{-8}$ per coordinate through time 20. Small numerical symmetry errors grow later, and by time 32 the two numerical trajectories differ substantially. The later values above use the symmetry-preserving evolution. They describe the ideal symmetric preparation and are not robust forecasts under arbitrary noise.

## The ordinary Study 22 trajectory

For $z_{B,ij}=x_{i\oplus j}+\epsilon[i=1]$, $x=(1,0,-1)$ and empty aperture and TetA, the earlier small-time results at unit coupling for $0\le\epsilon\le1/2$ are

$$
\alpha=\frac{i\eta(2-\epsilon)}{48}\tau^4+O(\tau^5),\qquad
c_B^{(0)}=-\frac{i\epsilon}{9}\tau^4+O(\tau^5).
$$

At $\epsilon=0$, $\eta=1$ the 801 samples through time 32 give maximum radius 0.54735 and maximum triangle projection $1.11\times10^{-15}$. We evolved all 90 real transverse tangent directions with the time-dependent background. The three largest singular values, one per character sector at time 32, were 8.184, 6.399 and 8.184. These finite-time gains do not establish positive asymptotic Lyapunov exponents. A frozen-time eigenvalue cannot substitute for this propagator.

## What happens to the suffix?

Let $m=n-3\ge1$. The extremal words are $ijk\ell^m$. Give each its sign and set all other entries to zero. Under the unitary transform $W_n=(H/2)^{\otimes n}$,

$$
(W_n a_n)_{abc\,y_4\ldots y_n}=-2^{1-m}\varepsilon_{abc\tau},
\qquad \tau=y_4\oplus\cdots\oplus y_n.
$$

The product of the suffix characters is $H_{\tau\ell}$. The remaining alternating sum equals the determinant of the four indicated Walsh rows, with $\det H=-16$. Summing the third digit by the direct map $L$ gives $2^{1-m}v^{(\tau)}$ for each suffix, using the opposite last-slot order. The [Study 21](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/tetrad-comparisons) local distribution $ML$ reverses that sign.

For independent suffix labels let $p_m$ be the distribution of their XOR and $\Lambda_a=\prod_r\lambda_a^{(r)}$. Then

$$
Vp_m=\frac14\sum_{a=1}^3\Lambda_a VH_{\cdot a}
=\sqrt2\sum_{a=1}^3\Lambda_a U_a.
$$

This identity describes a selector. The resulting amplitude depends on the measurement.

| Measurement | Output on the signed shell |
|:---|:---|
| Average amplitudes under the product law | $2^{1-m}Vp_m$ |
| Sum each XOR class, then weight classes by $p_m$ | $2^{m-1}Vp_m$ |
| Project onto a unit vector in each class, then weight by $p_m$ | $Vp_m$ |

Each XOR class has $4^{m-1}$ suffixes. Summing uses a vector of norm $2^{m-1}$. The unit projection divides the sum by precisely this factor. Thus $1/2$ is the crossover of the **unnormalized sum** for identical layers. With $\lambda=3/4$ and six layers, that sum has coefficient 5.69531, the unit projection 0.17798 and the probability average 0.00556. The first number includes the increasing size of the readout. A conserved instability or thermodynamic phase transition does not follow.

## A partial trace is a different operation

Discarding suffixes of the full coherent Walsh state means adding outer products, not amplitudes. After the direct triangle read, the trace-one result is

$$
\rho_{\rm cycle}=\frac1{24}\sum_t v^{(t)}v^{(t)T}=\frac13P_{\rm cycle}.
$$

The XOR classes are equally populated in this state. A deliberately biased classical mixture instead gives $\sum_t p_m(t)v^{(t)}v^{(t)T}/6$. The symmetric mixture retains fluctuation power with no preferred direction. For nonidentical layers, $\prod_r|\lambda_a^{(r)}|$ and the chosen readout normalization determine the scaling. A zero moment kills that channel. Exact XOR is a group sum. Interpreting it as physical holonomy would require a specified connection and transport rule.

## A test that couples depth to dynamics

There is a way to join the two calculations while keeping the readout normalized. This last step is an explicit model proposal. Take identical layers with $\rho(0)=(1+3\lambda)/4$, $\rho(t\ne0)=(1-\lambda)/4$ and $0<\lambda<1$. Their XOR distribution has the same form with $\lambda$ replaced by $\lambda^m$. The normalized directional read is $\lambda^m v^{(0)}$.

Let each incoming face $\ell$ acquire phase $\delta p_m(\ell)$ in the half-capacity experiment. Apart from a common phase, this is exactly the six-record phase test with bias $\delta\lambda^m$. The common phase changes no magnitude. In linear response,

$$
\left|\partial_\delta c_B(\tau;m)\right|_{\delta=0}
=\lambda^m\left|\partial_\delta c_B(\tau;0)\right|_{\delta=0}.
$$

At fixed observation time, the sensitivity vanishes as depth increases. If the residence time is independently shown to be $\tau_m=mT$, then the derivative for large $m$ scales as

$$
0.01122145\,\exp\{m(\gamma T+\log\lambda)\}.
$$

The conditional crossover is $\lambda_c=e^{-\gamma T}$. This is a statement about a derivative at zero seed. Extrapolating a finite perturbation through nonlinear saturation would require a new calculation. With $T=1$ the value is 0.42503. Obtaining $1/2$ would require $T=\log(2)/\gamma\simeq0.81013$ in these model units. [GFD's timing note](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/docs/06-engine-synthesis/08-time-face-completion-clock-and-causal-propagation.md) distinguishes address depth from elapsed physical time.

## What would close the physical argument?

1. Derive a signed background and check its stability along the actual trajectory. The exact orbit studied here is an example, not a prediction for the standard load.
2. Identify the source of a transverse phase seed. If the seed distribution is translation invariant, the ensemble has no preferred triangle, even if individual realizations grow.
3. Determine the physical suffix measurement and a residence time independently. Compare phase gain at fixed depth while changing residence time, then at fixed time while changing depth.
4. Measure a signed bond current separately from the projected interchamber exchange. Test persistence after the instability leaves its linear regime.

The strongest conclusion available from the unmodified pair model is **amplification of an existing asymmetry**. This mechanism can make an extremely small clock difference observable. The supplied equations alone do not choose the TIME face from exactly symmetric data.

## Reproduction

The attached scripts check the exact blocks and characteristic polynomials, isolate the stability boundaries, integrate the 60-coordinate dynamics and the time-dependent tangent map, and evaluate the complete suffix transforms through depth nine. The local reconstruction matches the upstream $H_{36}$, $H_{60}$, permutation sign and reference triangle. Results and reproduction instructions are included in the archive.
