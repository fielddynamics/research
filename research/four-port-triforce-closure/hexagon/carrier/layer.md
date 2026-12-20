# A continuous electromagnetic layer on the hexagon

[Solver and checks](layer.py) · [Numerical log](layer.txt) · [216 cases](sweep.csv) · [Kinetic comparison](kinetic.md)

## 1. Controlled assumptions

Use a one-dimensional stratified medium at normal incidence with no surface currents or dissipative channels. The coordinate $z$ can be the local radial distance along a port. This approximation neglects curvature, angular momentum barriers, diffraction and interactions between separate faces. An electromagnetic multipole solution on a sphere would require a radius, angular boundary data and exterior and interior mode conditions. At wavelength comparable to the shell radius the local calculation is a diagnostic only.

Let $u=z/d$, $w=\omega d/c$, $\phi=(\Phi-\Phi_L)/c^2=\delta f(u)$, $\delta=gd/c^2=x d/\ell_a$, $\ell_a=c^2/a_0$. In this experiment $g$ sets a characteristic potential change per unit thickness. The local derivative is $g f'(u)$, so it is not spatially constant. For the bump $g$ measures the peak excursion divided by thickness, not an endpoint difference.

| Shape | $f$ on $[0,1]$ | Outside |
|---|---|---|
| Ramp | $3u^2-2u^3$ | 0 on the left, 1 on the right |
| Bump | $16u^2(1-u)^2$ | 0 on both sides |

Both joins are $C^1$. In units of left index and impedance, set $n=e^{-\phi}$ and $Z=e^{m\phi}$. The main test uses $m=2$ and compares $m=1,-1,0$. Relative permittivity and permeability are $n/Z$ and $nZ$. Fixing the index alone cannot fix reflection. This is an effective electromagnetic proposal. A flat-background Maxwell action multiplied by a single scalar instead gives constant local speed, as in the [separate constant-index calculation](README.md#3-conditional-electromagnetic-experiment). A full metric plus dilaton model would have to establish both functions and the lapse normalization.

## 2. Exact transfer and power conventions

With time factor $e^{-i\omega t}$ and magnetic field in left-impedance units, let $V=(E,H)^T$. The normal Maxwell equations give

$$
V'=iw K V,\qquad K=\begin{pmatrix}0&nZ\\n/Z&0\end{pmatrix},
\qquad M(0)=I,\quad M'=iw KM .
$$

Here primes denote $d/du$. Tangential $E,H$ are continuous. In the second-order electric equation the matching variable is $E'/(nZ)$, and $E'$ itself is continuous for these profiles. The trace of $K$ is zero, so $\det M=1$. Normalize local power amplitudes by

$$
V=B(Z)\binom{a}{b},\qquad
B(Z)=\begin{pmatrix}\sqrt Z&\sqrt Z\\1/\sqrt Z&-1/\sqrt Z\end{pmatrix}.
$$

The real power flux is proportional to $|a|^2-|b|^2$. Write $C=B_R^{-1}M(1)B_L$. Its determinant is one and $C^\dagger\operatorname{diag}(1,-1)C=\operatorname{diag}(1,-1)$. The scattering matrix taking $(a_L,b_R)$ to $(b_L,a_R)$ is

$$
S=\frac{1}{C_{22}}\begin{pmatrix}-C_{21}&1\\1&C_{12}\end{pmatrix}.
$$

Reciprocity gives equal transmissions. Equal reflections require more symmetry. For illumination from the left, $\Gamma=-C_{21}/C_{22}$, $R=|\Gamma|^2$, $T=1/|C_{22}|^2$. Although $R,T$ lie in $[0,1]$, their ratios can be unbounded. In fact $R/T=|C_{21}|^2$ and $T/R=1/|C_{21}|^2$. Neither is the original incident-to-reflected ratio $1/R$, which cannot drop below one for this single-source passive experiment.

The implementation integrates both tangential fields and the local wave equations. With $\beta=(\log Z)'/2$ the latter use generator $iw n\,\operatorname{diag}(1,-1)-\beta X$, where $X$ exchanges the two components. The off-diagonal unknowns are rescaled by $\delta$ to resolve very weak reflection. Checks cover determinant, conserved flux, power unitarity, reciprocity, both integrations, the frequency expansion and selected tolerance refinements.

## 3. Small-frequency expansion

The ordered integrals are
$$
M=I+iwP-w^2Q+O(w^3),\quad P=\int_0^1 K(u)\,du,\quad
Q=\int_0^1 K(u)\left(\int_0^u K(v)\,dv\right)du .
$$
In particular $\operatorname{tr}Q=P_{12}P_{21}$. To recover coefficients of $\Gamma=r_0+r_1w+r_2w^2+\cdots$ transform $(I,iP,-Q)$ into the wave basis, giving matrices $C_j$. Solve
$$
r_j=-\frac{(C_j)_{21}+\sum_{k=1}^j(C_k)_{22}r_{j-k}}{(C_0)_{22}}.
$$
The coefficient of $w^2$ in power is $|r_1|^2+2\operatorname{Re}(r_0^*r_2)$. Real constitutive coefficients give $S(-w)=S(w)^*$ entrywise, hence power is even.

At zero frequency the limiting field transfer is the identity. The wave bases can still differ.
$$
\boxed{\Gamma(0)=\frac{Z_R-Z_L}{Z_R+Z_L}=\tanh[(\log Z_R-\log Z_L)/2].}
$$

For the ramp this gives $R(0)=\tanh^2(m\delta/2)$. Smoothness does not remove the endpoint mismatch. For the bump the endpoints coincide, $r_0=0$, $r_1=-i(P_{12}-P_{21})/2$ and $R=(P_{12}-P_{21})^2w^2/4+O(w^4)$. At weak contrast the latter leading term is $(8m\delta w/15)^2$. These are limits of traveling-wave experiments. Static fields alone do not carry this wave power.

For an illustrative stress test $\delta=0.2,m=2$, direct ordered integration gives

| Profile | $r_0$ | $r_1/i$ | $r_2$ | $R_0$ | $R_2$ |
|---|---:|---:|---:|---:|---:|
| Ramp | 0.19737532 | 0.18588632 | −0.10308407 | 0.03895702 | −0.00613878 |
| Bump | 0 | −0.18647231 | 0.17319487 | 0 | 0.03477192 |

At fixed $w$ the generic leading reflected amplitude is linear in $\delta$ and its power is quadratic. Interference zeros can further suppress it. For the ramp at zero frequency, $R/T=\sinh^2(m\delta/2)$ and $T/R=\operatorname{csch}^2(m\delta/2)$. No equality to $x$ on the full positive axis follows. An isolated fitted equality is insufficient.

## 4. Six-site return

Connect three identical two-port scatterers in parallel on each matching. Use even vertices as left ends and odd vertices as right ends. The A pairs are $(0,5),(2,1),(4,3)$ and B pairs are $(0,1),(2,3),(4,5)$. This keeps each vertex connected to the same impedance in the main run. The reversed-A column instead uses the opposite orientation on A in power coordinates and assumes ideal matching between stages. The seed is the same prescribed B output $(-1,0,1,1,0,-1)^T$ in every run. The incident vector is obtained by applying the adjoint of the unitary B stage. Read site zero using [the directional measurement](../flux/) and iterate A then B. This is coherent feedback at one frequency, not a time-resolved pulse propagation calculation.

**Pure delay.** A reflectionless layer has $S=e^{i\psi}X$. The response is exactly $13,17,21,13$ for every phase.

**Symmetric bump.** For $S$ with equal reflections $r$ and equal transmissions $t\ne0$, unitarity forces $r/t=i h_{\rm eff}$ with real $h_{\rm eff}$. Consequently
$$
S=e^{i\psi}\frac{X+i h_{\rm eff} I}{1+i h_{\rm eff}},\qquad
|h_{\rm eff}|^2=R/T .
$$
This is the previous spring matrix up to a global phase. It is exact at each frequency, with no assumption of linear dispersion. As $w\to0$, $h_{\rm eff}=O(w)$. The signed launch bias starts at $8h_{\rm eff}^2$, and the return minus launch starts at $32h_{\rm eff}^4$. The script checks the full [rational defect formula](README.md#4-correct-return-diagnostic). The normalized reading can return more accurately than the field itself.

**Ramp.** At zero frequency its signed left and right reflections are opposite, so reciprocity alone cannot justify the spring reduction. Here are the primary orientation readings at $\delta=0.2,m=2$.

| Profile | $w$ | Launch | Step 1 | Step 2 | Return |
|---|---:|---:|---:|---:|---:|
| Ramp | 0 | 13.29997 | 18.78563 | 20.38671 | 13.05259 |
| Ramp | 1 | 13.25706 | 18.63541 | 20.52325 | 13.02362 |
| Bump | 0 | 13 | 17 | 21 | 13 |
| Bump | 0.1 | 13.00278 | 16.99931 | 20.99722 | 13.00278 |
| Bump | 1 | 13.23459 | 16.94225 | 20.75874 | 13.26374 |

The CSV field defect is the relative norm of the three-step field orthogonal to the initial seed. It vanishes for return up to a scalar phase. At extremely small effects the printed cycle values are limited by double precision. The separate weak-reflection calculation has better relative resolution.

## 5. Length scales, WKB and the electromagnetic coupling

The integrated local-wave equations bound $|C_{21}|$ by $\sinh\int|\beta|du$. Indeed flux conservation gives $|C_{11}|^2=1+|C_{21}|^2$, and the derivative of $|C_{21}|$ is at most $|\beta||C_{11}|$. Thus $R\le\tanh^2\int|\beta|du$. For the ramp the bound is $\tanh^2(|m\delta|/2)$, for the bump $\tanh^2(|m\delta|)$. This bounds all frequencies without extrapolating a finite scan.

For high $w$ and a strictly positive smooth index inside the ramp, the first WKB reflection integral is $\int_0^1\beta(u)e^{2iw\tau(u)}du$ with $\tau(u)=\int_0^u n$. Since the first derivatives vanish at the ends, two integrations by parts give the endpoint term
$$
\Gamma_{\rm WKB}\simeq\frac{\beta'(1)e^{2iw\tau(1)}/n(1)^2-\beta'(0)/n(0)^2}{4w^2}.
$$
Thus the typical power envelope falls as $w^{-4}$ for these joins. This is an asymptotic estimate. For the ramp at $\delta=0.2,m=2$, the absolute amplitude errors at $w=50,100,200$ are $6.47\times10^{-6},3.84\times10^{-7},7.67\times10^{-8}$.

Take $a_0=1.2\times10^{-10}\,\mathrm{m/s^2}$ and the [illustrative solar Jacobi radius](https://github.com/fielddynamics/research/tree/main/proofs/sst-mountain-scale) of 1.44 pc. Using this radius as thickness is an assumption. The two choices give $\ell_a=7.49\times10^{26}$ m, $r_J/\ell_a=5.93\times10^{-11}$, $c/r_J=6.75\times10^{-9}$ rad/s and $c/\ell_a=4.00\times10^{-19}$ rad/s.

| Profile, $x=1,m=2$ | $d$ | $R(0)$ | $R(1)$ | $R(50)$ |
|---|---|---:|---:|---:|
| Ramp | $r_J$ | $3.52\times10^{-21}$ | $2.87\times10^{-21}$ | $4.77\times10^{-27}$ |
| Bump | $r_J$ | 0 | $3.47\times10^{-21}$ | $6.01\times10^{-27}$ |
| Ramp | $\ell_a$ | 0.5800 | 0.5611 | $2.07\times10^{-5}$ |
| Bump | $\ell_a$ | 0 | 0.3425 | $3.10\times10^{-6}$ |

Arguments of $R$ in this table are $w$. The transition-length example has order-one potential changes and is a mathematical stress test outside a controlled local weak-field approximation. For a solar-scale layer at $x=1$ the all-frequency upper bounds are about $3.52\times10^{-21}$ and $1.41\times10^{-20}$. Neither is close to $R=1/2$ required by $T/R=1$.

There is no absorption in this model. No universal value of $R$ or $T$ equal to the fine-structure constant is selected. At zero-frequency ramp matching one could tune $\delta=2\operatorname{atanh}(\sqrt\alpha)/|m|$ to get $R=\alpha$. This uses $\alpha$ as input. With $m=0$ the same index profiles give pure delay and zero reflection.

The sweep varies $x=0.1,1,2$, $m=2,1,-1$, both thicknesses and both profiles over six frequencies. Infinity in the ratio column denotes a zero denominator. No astrophysical phase lag or time-dependent gravitational coupling is inferred.
