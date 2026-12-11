# A native return layer and the missing AQUAL weighting

The previous surface test inserted a gradient cost on the polar read to lift the flat mode. Here I derived a boundary impedance by attaching an ordinary filtered Flower layer and eliminating it. The ordinary matched contact is dark at zero momentum and produces a cubic stiffness with fading polar weight. An unused opposite-chamber contact gives the quadratic, polar-bright branch with the same native coupling. This is a concrete change in network connectivity, independent of the earlier prescribed gradient energy.

A separate calculation corrects the interpretation of that branch. A constant read weight at a two-dimensional quadratic edge gives a logarithmically divergent harmonic susceptibility when the same read also supplies the reciprocal drive. It does not by itself reproduce the threshold ensemble that gives AQUAL. I found an alternative route using the exact native Origin capacity bound and a phase-locked scalar occupation near zero.

## Hypotheses tested

| Hypothesis | Calculation | Outcome |
|---|---|---|
| An ordinary outgoing lead supplies the missing stiffness | Compare a finite free cap and a compensated half-space made from unmodified Flower cells. | The cap gives \(q^2\) trace impedance. The half-space gives \(|q|\). |
| The ordinary matched return lifts the polar-bright surface mode | Attach the cap through the exposed normal port. | That port is dark on square-integrable zero modes at \(q=0\). The lifted branch has cubic stiffness and vanishing polar weight. |
| An opposite-chamber return accesses the flat mode | Attach the same cap through a previously inactive opposite-chamber port. | One layer gives quadratic stiffness with a finite polar read. The branch survives when the ordinary contact is present as well. |
| The resulting quadratic band supplies the AQUAL threshold density | Use the same work-conjugate coupling for driving and reading a harmonic saturating mode. | Both calculated surface branches are marginal for the static susceptibility and produce a logarithm under regular capacity. |
| A nearly pure circulating state supplies small saturation thresholds at finite stiffness | Derive the allowed polar capacity from the exact Origin algebra, then push forward a one-real-dimensional scalar amplitude. | A smooth real-amplitude distribution at zero produces the cubic energy. A smooth complex-amplitude distribution produces quartic energy. One fixed trace supplies an exact condition under which the compatible phase circle reaches zero scalar amplitude. |

## 1. Boundary impedance from Flower bonds

The active half-space is the compensated, critical, filtered circulating model from the earlier calculation. The finite cap consists of compensated layers of the **unmodified scalar Flower model**, shifted to the common scalar band edge. All internal bonds are the existing filtered rank-one coupling. I attach a cap to the active surface through the native positive bond square \(|p_a-p_c|^2\), where \(p_a\) and \(p_c\) are the two scalar port records. The far face of the cap is free. The model is conservative and describes a return layer, with no assertion of physical loss or through-flow. All numerical quantities are in model units.

Let \(H_c(q)\) be the positive cap Hessian and \(w_c\) its exposed port vector. Eliminating the cap at static frequency gives the exact boundary coefficient

\[
T(q)=\frac{1}{1+G_c(q,0)},\qquad G_c(q,E)=\langle w_c,(H_c(q)-E)^{-1}w_c\rangle.
\]

The continuous analogue follows by minimizing \(K\int_0^d(|\partial_z u|^2+|\mathbf q|^2|u|^2)\,dz\) with a fixed trace at one end and a free far face. The surface impedance is \(K|\mathbf q|\tanh(d|\mathbf q|)\), hence quadratic below the inverse thickness. An infinite lead instead gives \(K|\mathbf q|\); a grounded far face gives \(K|\mathbf q|\coth(d|\mathbf q|)\) and therefore a nonzero static offset. The discrete Flower cap and half-space fits give powers 2.0000 and 0.9987 respectively on the smallest tested momenta. The cap impedance also scales linearly with the number of layers in that regime.

### Why the choice of contact changes the branch

At \(q=0\), equal in-plane records force the fourth record on the two sublattices to be equal, by their shared one-dimensional left-null relation. The normal bond propagates that fourth record unchanged through the half-space. Any square-integrable zero mode therefore has zero exposed **normal** read. This is an exact selection rule. It explains why a cap attached to the ordinary contact is ineffective at reading the boundary flat mode at zero momentum.

The opposite-chamber contact uses an existing but inactive port on the circulating cell. Choosing to connect it is a boundary-topology assumption. It uses the same overlap matrix and a cold return layer, with no prescribed polar gradient energy. Its row reverses the polar part of the local read. It is independent of the ordinary normal row and sees the zero-mode space at \(q=0\).

At positive energy below both continua the coupled pole condition is

\[
1+G_c(q,E)+G_a(q,E)=0,
\qquad
G_a(q,E)=-Z_a(q)/E+G_{a,+}(q,E).
\]

This includes the energy dependence of the cap rather than using its static approximation in the pole equation. Since the two subsystems are positive, the sum is increasing between poles. The two-contact calculation uses the same equation in a two-by-two contact space, with one cap per contact. All of these couplings are positive bond energies.

For a one-layer cap, fits over \(q=0.0025,0.005,0.01\) along the first surface coordinate give:

| Contact | Stiffness power | Flat-space contact weight power | Exposed polar weight power |
|---|---:|---:|---:|
| Ordinary matched face | 2.986 | 1.000 | 0.976 |
| Opposite-chamber return | 1.998 | approximately 0 | approximately 0 |

At \(q=(0.0025,0)\), ordinary matching gives \(E=6.97\times10^{-10}\), with polar weight \(2.36\times10^{-4}\). The opposite return gives \(E=1.15\times10^{-7}\), with polar weight 0.0367. The active positive edge is \(1.51\times10^{-7}\). Both poles persist when both caps are present at that probe. The return pole enters the positive continuum for some thicker caps, so the result is a thin-layer mechanism. The fits are small-momentum observations supported by the exact dark-contact identity, the cap stiffness calculation, and independent half-space Green-function checks against a finite slab.

[Earlier surface calculation and port notation](../surface-spectrum/REPORT.md)

## 2. Correction to the inference from a quadratic band to AQUAL

The earlier inverse-threshold model takes a distribution of **normalized response strengths**. The spectrum calculated above gives ordinary mode stiffnesses and polar matrix elements. These measures differ when the drive and the read are work-conjugate.

For a reciprocal mode with stiffness \(K\), work coupling \(c\), and finite amplitude capacity \(P_*\), minimize \(Kp^2/2-cxp\) subject to \(|p|\le P_*\). Taking \(c>0\) by orienting the mode, the correction is

\[
cp=\frac{c^2}{K}\,\operatorname{clip}\left(x,\frac{KP_*}{c}\right).
\]

The drive threshold is \(t=KP_*/c\), and the weight in the threshold distribution is \(c^2/K\). With a two-dimensional quadratic branch and constant exposed polar weight, the unweighted stiffness density is constant, but the reciprocal weight behaves as \(dK/K\). Direct integration with unit density, unit coupling, unit capacity and \(0<K<1\) gives

\[
Q(x)=x[1+\log(1/x)],\qquad 0<x<1.
\]

There is no finite small-drive slope to cancel against the Newtonian term in that example. A finite size or damping scale cuts off the logarithm and introduces an additional scale. For the ordinary matched branch, the fitted powers \(K\sim q^3\), \(c^2\sim q\) give the same marginal integral \(\int dq/q\) in two dimensions. Thus even the successfully generated return band does not, by itself, obtain the required constitutive response.

For a general power-counting target with dimension \(d\), stiffness \(K\sim q^z\), coupling \(c\sim K^\alpha\) and capacity \(P_*\sim K^\beta\), the cumulative weighted threshold exponent is

\[
\frac{d/z-1+2\alpha}{1+\beta-\alpha},
\]

assuming finite harmonic weight and thresholds tending to zero. A finite nonzero threshold density requires this exponent to equal one. For a quadratic surface band with regular capacity it requires \(c\sim K^{1/3}\), unlike the nonzero limiting read weight we measured. The earlier spectral density estimate alone did not check this requirement.

## 3. A different route to small thresholds from the Origin capacity

The native Origin algebra gives \(|\mathbf P|^2+|\mathbf C|^2\le N_o^2\), where \(N_o=|a|^2+\|\mathbf b\|^2\). At given positive \(N_o\) and fixed axial read \(\mathbf C\), the allowed polar reads form a disk perpendicular to \(\mathbf C\) with radius \(P_*=(N_o^2-|\mathbf C|^2)^{1/2}\). This radius is attained. To see sufficiency, take \(a\) real, \(\mathbf b=u\mathbf e_1+iv\mathbf e_2\), with \(2au=P\) and \(2uv=|\mathbf C|\). The equation for \(u^2\) is

\[
u^4-N_o u^2+(P^2+|\mathbf C|^2)/4=0,
\]

which has a positive real solution within the disk. Thus a harmonic work cost in the read coordinates would get a saturation constraint from the existing Origin algebra.

Near pure circular occupation, \(N_o-|\mathbf C|=|a|^2\), so \(P_*=|a|\sqrt{2N_o-|a|^2}\). Small thresholds can therefore come from small real scalar amplitude at **finite mode stiffness**, avoiding the reciprocal logarithm. If the scalar phase is locked to a reservoir and a real amplitude has a smooth nonzero density near zero, the threshold density is finite at zero. If the scalar explores a smooth two-dimensional complex-amplitude measure, its radial density is proportional to \(|a|\) and the isotropic aggregate starts one power later. Python checks the predicted cubic and quartic energy laws by quadrature with these two distributions. The work cost, the stationary distribution and the physical calibration still need a derivation.

There is an exact boundary selection condition in the two-mode subspace. Write the active state as \(A\psi_s+B\psi_v\) on normalized scalar and fixed-axis circular modes. A fixed inventory gives \(|A|^2+|B|^2=N\); one prescribed complex trace gives \(c_s A+c_v B=T\). The compatible states form a circle, and the circle reaches \(A=0\) exactly when \(|T|=|c_v|\sqrt N\), the trace of a pure circulating state. A smooth phase density on that circle gives a finite small-capacity density. For the actual reference state used in the preceding report, the trace exceeds this critical magnitude by a factor of about 1.60 for the ordinary face and 1.64 for the opposite return. Holding either of those reference traces fixed leaves a finite capacity floor. One free cap can instead adjust its own scalar amplitude, so it does not select the active occupation. Two independent prescribed traces can select the two amplitudes in this fixed-axis subspace. The actual matched and opposite rows have a nonzero determinant in the calculation. There is no assumption that a real drain prescribes those traces or samples the circle uniformly.

**Research implication.** The native return calculation is a route to a dispersive boundary mode. The stronger route to the cubic *constitutive energy* is to derive a distribution of retained scalar amplitudes near pure circulation, or to derive a suppressed reciprocal coupling at the dispersive edge. A boundary dispersion alone cannot close both steps.

[Native Origin capacity identity](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/SPECTRAL_GRAVITY_READ.md#1-two-reads-one-capacity-t) · [Previous inverse-threshold calculation](../network-continuation/REPORT.md)

## Reproduce

Run `python reciprocal_thresholds.py` and `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python flower_cap.py` from this directory. The Python archive preserves the sibling directories needed for native geometry and the preceding boundary calculation. The JSON files contain the spectra, trace checks and fitted exponents.
