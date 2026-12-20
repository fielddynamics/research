# Does an SST shell yield the required power ratio?

**Status for Chapters 6–7.** The proposed identification $g/a_0=P_{\rm in}/P_{\rm out}$ remains a physical postulate. The hexagon fixes a degenerate dipole pair. A linear load plus a response-to-inertia identification reproduces the desired kinetic weights, but reciprocal exchange and the two limiting scalings permit other loads. The electromagnetic test distinguishes a smooth change in endpoint impedance from a smooth excursion back to the original impedance.

| Question | Derivation | Code and results |
|---|---|---|
| Are the two khronon weights forced by the geometry? | [Dipoles, a conditional construction and a counterexample](kinetic.md) | [SymPy](modes.py) · [output](modes.txt) |
| Can a continuous layer force the power law or the cycle? | [Transfer matrix, WKB, scales and six-site return](layer.md) | [SciPy solver](layer.py) · [output](layer.txt) · [216 cases](sweep.csv) |
| What changes for a constant-index Maxwell multiplier? | Analytic comparison below | [SymPy](verify.py) · [output](results.txt) |

### Reproduce

Run these commands in this folder with assertions enabled. Tested with Python 3.12, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0. The solver also regenerates the CSV. Displayed final digits may vary.

```sh
python modes.py > modes.txt
python verify.py > results.txt
python layer.py > layer.txt
```

### Scope for the monograph

- **Exact within the finite model.** The incidence maps, the order-three product of the assumed lossless reflections and the grade-diagonal Green trace ratio are separate results. See [the hexagonal port](../), [the flux tests](../flux/) and [the diagonal theorem](../../highlight/). They do not establish a wave carrier.
- **Conditional continuum results.** The local khronon branch below, the equilibrium load model, and the two electromagnetic profiles have different dynamical assumptions. None supplies a complete curved, four-face junction action.
- **Open physical identifications.** Neither the power-ratio calibration nor the electromagnetic gain $|t|^2=\alpha$ follows here. The frequency sweep is an instrument response. It does not predict a galactic lag or an absolute Cassini quadrupole.

### Analytic baseline and sources

[Repository time-leg analysis](https://github.com/fielddynamics/research/tree/main/proofs/sst-covariant-time-leg) · [Preferred-frame paper, Theorem 5](https://github.com/fielddynamics/research/blob/main/proofs/sst-khronon-preferred-frame/sst_khronon_preferred_frame.tex) · [Action conventions](https://github.com/fielddynamics/research/blob/main/research/aqual/chapters/05_covariant_sst.md)

The analytic check imports the previous [spring model](../flux/port.py). It checks the algebra of the stated reductions, not the covariant field equations. No shell action, source profile, or exterior radiation data unique to GFD have been supplied.

## 1. A passive one-sided test

Use power-normalized waves with a single incident beam, passive scattering, and no other incoming waves. For the same port $R=P_{\rm refl}/P_{\rm inc}=|\Gamma|^2\le1$. Hence the directional measurement $P_{\rm inc}/P_{\rm refl}=1/R$ can never equal $x=g/a_0$ on $0<x<1$. At $x=1$ it requires total reflection. The site readings below unity in the prepared hexagon involve energy arriving from a partner site. Two-sided incidence can give such readings but they then depend on the source vector and phase.

For two lossless channels $T+R=1$. In a four-port measurement $T$ must include every other outgoing channel. An incident wave against a matched termination on the other side sees $T/R=x$ only if $R=1/(1+x)$. These two ratios are different experiments. Stored reactive energy does not absorb mean power in a steady lossless state.

## 2. Available continuum coefficients

For the static equation $\nabla\cdot[\mu(|\nabla\Phi|/a_0)\nabla\Phi]=4\pi G\rho$ the background Jacobian at positive $x$ is
$$
A=\mu I+x\mu'\hat g\hat g^T,\qquad
A_n=\mu[1+(1-\mu)(n\cdot\hat g)^2]
$$
for $\mu=x/(1+x)$. This fixes conormal response, not a traveling-wave energy flux. A static solution supplies no wave-power normalization. For an additional scalar with quadratic density $(K\dot u^2-\nabla u^TA\nabla u)/2$, $K>0$, the normal plane wave has $k_n^2=\omega^2 K/A_n$ and positive characteristic admittance $\sqrt{K A_n}$ for traction divided by velocity in magnitude. This is a comparison theory. Static stiffness alone does not specify $K$.

The cited time-leg model at $\beta=\lambda=0$ instead gives the short-wavelength transverse mode about a point mass $\omega^2=2\Omega^2/(2-\mu)=-dg/dr$. There is no wave-number dependence at this order. One cannot normalize two propagating transverse khronon leads from that mode. This result cannot simply be extrapolated to a global low-frequency shell. The kinetic coefficients satisfy $4\pi G h_\perp=1-\mu$, $4\pi G h_\parallel=1-\mu-x\mu'=(1-\mu)^2$. Thus $h_\perp/h_\parallel-1=x$ given this constitutive law. This is an anisotropy identity, not a derivation of the law from power.

Four tetrahedral normals with host direction along one have squared direction cosines $1,1/9,1/9,1/9$. At $x=1$ their stiffnesses are $3/4,19/36,19/36,19/36$. The quadratic weights cannot distinguish antipodal vertices or a reversal of the host gradient. A signed spatial drive or one-sided source can distinguish directions without breaking microscopic time reversal.

## 3. Conditional electromagnetic experiment

Freeze the geometry locally, use a transverse vector potential $u(z)e^{-i\omega t}$ in a planar layer and retain only the proposed Maxwell multiplier $f=e^{-2\Phi/c^2}$. Ignore curvature corrections, backreaction, other surface terms and tangential structure. The action density is proportional to $f[(\partial_t u/c)^2-(\partial_z u)^2]/2$. Variation gives
$$
(fu')'+k^2fu=0,\quad k=\omega/c,\qquad [u]=[fu']=0.
$$
The conserved flux is proportional to $\omega f\,\operatorname{Im}(u^*u')$. For an isolated discontinuity $\Gamma=(f_1-f_2)/(f_1+f_2)$ and $T=4f_1f_2/(f_1+f_2)^2$. This uses the electric-field amplitude convention. A continuous potential gives no step even when its gradient jumps. For general positive admittance ratio $\eta=Y_2/Y_1$, $T/R=4\eta/(1-\eta)^2$. Matching $x$ requires $\eta=(\sqrt{1+x}\pm1)^2/x$. With $Y_1=\mu(1)$ and $Y_2=1$, $R=1/9$, $1/R=9$, $T/R=8$.

### Continuous potential ramp

Take constant exterior potentials joined by $\Phi=\Phi_1+c^2az$ on $0<z<d$, so $|a|=g_n/c^2$ for normal gradient magnitude $g_n$. This is a prescribed local profile, not a self-consistent gravitating shell. Substitution $u=e^{az}v$ gives $v''+(k^2-a^2)v=0$. Put $q^2=k^2-a^2$, $C=\cos(qd)$ and $S=\sin(qd)/q$ with limit $d$ at $q=0$. Continue analytically for imaginary $q$.
$$
\binom{u(d)}{u'(d)}
=e^{ad}\begin{pmatrix}C-aS&S\\-k^2 S&C+aS\end{pmatrix}
\binom{1+\Gamma}{ik(1-\Gamma)}.
$$
Imposing $u'(d)=iku(d)$ yields
$$
\Gamma=\frac{aS}{C-ikS},\qquad
R=\frac{a^2S^2}{1+a^2S^2},\qquad T=\frac1{1+a^2S^2}.
$$
The transmitted flux includes $f(d)/f(0)=e^{-2ad}$. The small-frequency limit at fixed thickness is $R\to\tanh^2(ad)=(ad)^2+O((ad)^4)$ for weak potential drop. At fixed $k,d$ and small $a$ the generic leading term is $a^2\sin^2(kd)/k^2$, which vanishes at interference zeros. Neither power ratio scales as $g_n/a_0$ in the weak-gradient limit. Four independent channels would have four such local coefficients. A coupled shell requires its scattering matrix, angular matching and boundary data.

## 4. Correct return diagnostic

For the previous equal-spring model $h=\omega Z/(2\kappa)$. With the same prescribed outgoing seed, $\mathcal P_0=13+8h^2-16h^4+O(h^6)$ and $\mathcal P_3=13+8h^2+16h^4+O(h^6)$. Exact subtraction gives
$$
\mathcal P_3-\mathcal P_0=
\frac{8h^4(3h^2+2)^2}{(2h^2+1)(h^{10}+8h^8+9h^6+5h^4+3h^2+1)}.
$$
Thus the bias relative to 13 starts at second order and the return defect starts at fourth order. A shift in a normalized intensity is not a measured phase lag. A prediction for a merger or bar would require a dynamical source, propagation model and calibrated readout.
