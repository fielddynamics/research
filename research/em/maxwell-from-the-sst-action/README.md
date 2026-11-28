# Maxwell's equations from the SST action

*The electromagnetic field equations that GFD's covariant action already contains · Gravity Field Dynamics (GFD) · Field Dynamics Research · November 2026*

**Status:** [T] for the field equations, given the action, with a script that checks every step ([`verify_maxwell_from_sst.py`](verify_maxwell_from_sst.py), 18 checks, [output](verify_output.txt)). The last section raises a question for the framework; it does not answer it.

---

## Why this matters

GFD's governing equation is the covariant action, the SST:

$$S=\int d^4x\,\sqrt{-g}\left[\frac{R}{16\pi G}-\frac{a_0^2}{8\pi G}F(y)-\frac14\,e^{-2\Phi/c^2}F_{\mu\nu}F^{\mu\nu}+\mathcal L_{\rm matter}\right].$$

Its third term is electromagnetism. Maxwell's theory is therefore not something to add to GFD: it is already in the action, with the prefactor $\tfrac14$ read as $K$ ([Letter 3 supplement](../../../papers/letter-3-field-closure-of-tetrad-frame/Supplementary/supplementary_covariant_completion.tex)). What the repository had not done is vary that term and write out the field equations it gives. This note does that.

The result is short to state. **Inside GFD, Maxwell's equations hold exactly, in a medium set by gravity.** Light still travels at the speed general relativity gives, so lensing and light paths are unchanged. What the factor $e^{-2\Phi/c^2}$ changes is the strength of the coupling: the effective fine-structure constant becomes

$$\alpha_{\rm eff}=\alpha\,e^{+2\Phi/c^2}.$$

That makes the term testable in the laboratory, because atomic clocks measure exactly this kind of dependence. The [quasi-static proof](../../../proofs/sst-quasi-static-limit/) already lists it as open: "the dependence of the fine-structure constant on the potential that it implies is not discussed". The size of that dependence is computed here, and it raises a precise question about which $\Phi$ the factor reads.

## Conventions

The signature is $(-,+,+,+)$. $\Phi$ is the metric's potential, the lapse: $\Phi=c^2\ln N$ ([time-leg proof](../../../proofs/sst-covariant-time-leg/)), so in the weak field

$$g_{00}=-(1+2\Phi/c^2),\qquad g_{ij}=(1-2\Phi/c^2)\,\delta_{ij},$$

with the same $\Phi$ in both, which is why $\gamma=1$ ([quasi-static proof](../../../proofs/sst-quasi-static-limit/)). The electromagnetic factor is $\varepsilon\equiv e^{-2\Phi/c^2}=N^{-2}$. Charges couple through $J^\mu A_\mu$ in $\mathcal L_{\rm matter}$. The script uses Heaviside–Lorentz units with $c=1$.

## 1. The field equations [T]

Varying the action with respect to $A_\nu$ (check 1):

$$\boxed{\;\partial_\mu\!\left(\sqrt{-g}\;e^{-2\Phi/c^2}F^{\mu\nu}\right)=-\sqrt{-g}\,J^\nu\;}$$

Because $F=dA$, the other half of Maxwell's equations holds identically and does not see the factor (check 2):

$$\boxed{\;\partial_{[\lambda}F_{\mu\nu]}=0\;}$$

Charge is conserved: the antisymmetry of $F^{\mu\nu}$ makes the divergence of the left side vanish, so $\partial_\nu(\sqrt{-g}\,J^\nu)=0$ (check 3).

## 2. The weak field: Maxwell in a medium [T]

On a flat background the term is $\tfrac{\varepsilon}{2}(E^2-B^2)$, and the field equations are Maxwell's equations in a medium with permittivity $\varepsilon$ and permeability $1/\varepsilon$ (checks 4a–4c):

$$\nabla\!\cdot(\varepsilon\mathbf E)=\rho,\qquad \nabla\times(\varepsilon\mathbf B)-\partial_t(\varepsilon\mathbf E)=\mathbf J,\qquad \nabla\!\cdot\mathbf B=0,\qquad \nabla\times\mathbf E+\partial_t\mathbf B=0.$$

The weak-field metric adds the familiar general-relativistic medium, $\varepsilon_{\rm GR}=\mu_{\rm GR}=1-2\Phi/c^2$, the refractive index of a gravitational field (checks 5a–5b). Together, to first order in $\Phi/c^2$:

| | General relativity | With the SST factor |
|---|---|---|
| Permittivity | $1-2\Phi/c^2$ | $(1-2\Phi/c^2)\,e^{-2\Phi/c^2}$ |
| Permeability | $1-2\Phi/c^2$ | $(1-2\Phi/c^2)\,e^{+2\Phi/c^2}$ |
| Refractive index $n=\sqrt{\varepsilon\mu}$ | $1-2\Phi/c^2$ | $1-2\Phi/c^2$, **unchanged** (check 5c) |
| Impedance $Z=\sqrt{\mu/\varepsilon}$ | $1$ | $e^{2\Phi/c^2}$ (check 5d) |

So the factor leaves the speed of light alone and changes only the impedance of the vacuum.

## 3. Light [T]

Since $n$ is unchanged, rays bend exactly as in general relativity, which agrees with the supplement's statement that the coupling does not alter light paths. A one-dimensional wave calculation confirms the picture (checks 7a–7c):

- a pulse arrives at the same place with or without the factor;
- where the factor changes abruptly, a fraction $(Z_2-Z_1)/(Z_2+Z_1)$ of the wave reflects, as at any change of impedance;
- where it changes over many wavelengths, as every astrophysical potential does, essentially nothing reflects.

## 4. The coupling [T]

With $\varepsilon$ locally constant, Gauss's law gives $E=q/(4\pi\varepsilon r^2)$, so the interaction between two charges is scaled by $1/\varepsilon$ (check 6a). The effective coupling is

$$\alpha_{\rm eff}=\frac{\alpha}{\varepsilon}=\alpha\,e^{2\Phi/c^2},\qquad \frac{c^2}{\alpha}\frac{d\alpha}{d\Phi}=2\quad\text{(check 6b)}.$$

This is the same statement as the impedance in Section 2, since $\alpha$ is proportional to the vacuum impedance.

## 5. What the clocks say, and the question it raises

Clocks of different atoms are compared as Earth's distance from the Sun changes over the year, which changes the Sun's potential at Earth by $\Delta\Phi/c^2\approx1.65\times10^{-10}$. The current bound is $(c^2/\alpha)(d\alpha/d\Phi)=14(11)\times10^{-9}$ (Lange et al. 2021, [arXiv:2010.06620](https://arxiv.org/abs/2010.06620)), that is, an annual change in $\alpha$ below about $6\times10^{-18}$.

Which value the factor gives depends on which $\Phi$ it reads at the clocks. The script sizes three readings (checks 8, 9a, 9b):

| $\Phi$ in the factor | Annual $\Delta\alpha/\alpha$ at Earth | Against the clocks |
|---|---|---|
| The full local potential, the Sun's included | $3.3\times10^{-10}$ | excluded, by about $10^8$ standard deviations |
| Only the host galaxy's net field, read at Earth as it moves along the galactic slope | about $7\times10^{-16}$ | still above the sensitivity |
| Only the host galaxy's tide, the slope removed by free fall | about $4\times10^{-25}$ | far below it |

A fourth reading, the one the supplement gives the term, is cosmological: the background $\Phi(z)$ over cosmic time, with no local variation at all. It predicts a drift of $\alpha$ with redshift instead.

The framework's own rules point the same way. Inside a drainless system gravity is general relativity with the bare $G$, and the action predicts that no anomaly appears there (`llms.txt`, Rule 16; the [net-field rule](../../../proofs/net-field-rule/)). A potential-dependent $\alpha$ inside the Solar System would be such an anomaly. The [time-leg proof](../../../proofs/sst-covariant-time-leg/) also notes that the factor "is defined relative to the foliation's normalized time". **Which $\Phi$ the electromagnetic factor reads, and in which frame, is therefore the open question this calculation sharpens.** It is a question for the framework to settle; this note does not choose.

## A note on vortices

Maxwell first reached his equations through vortices: the "molecular vortices" of *On Physical Lines of Force* (1861–62), in which magnetic field lines were the axes of spinning cells and electric displacement their elastic response. For Maxwell these cells were a model of the medium. Kelvin went further in 1867 and proposed that atoms themselves are vortices.

GFD takes Kelvin's step. **Molecular vortices are what atoms and molecules are**: bound field vortices. The research models the electron as an inward TetA vortex, and the atom as the vortex configuration that retained TetB inventory produces ([matter, vortex and charge](../../hadamard-null-cone-vortex-flywheel/MATTER_VORTEX_CHARGE.md); [atomic inventory and the vortex](../../g_from_topology/updated-research/ATOMIC_INVENTORY_VORTEX_BRIDGE.md)). The factor $e^{-2\Phi/c^2}$ then sets the ratio of the field's two responses to those vortices, and with it the impedance, while the wave speed stays fixed.

This bears on Section 5. The clocks that test $\alpha$ are themselves atoms, so they are vortices, each closed and registered as a pointer at its own level (`llms.txt`, Rule 12). Asking which $\Phi$ the factor reads at a clock is asking what an atom's vortex reads of the field around it.

## What comes next

1. **Settle which $\Phi$ the factor reads** (Section 5), then predict the cosmological drift of $\alpha$ for the chosen reading.
2. **Write the equations on the cube.** The cube's corners carry $\mathrm{Cl}(3,0)$ ([coupling algebra](../../coupling-algebra/)), in which Maxwell's equations are one equation for $F=\mathbf E+I\mathbf B$. The Bianchi identity should follow from the grading.
3. **Charge.** Ask whether the chamber-odd read $q=n_B-n_A$ ([matter, vortex and charge](../../hadamard-null-cone-vortex-flywheel/MATTER_VORTEX_CHARGE.md)) can couple to $A_\mu$ with a continuity equation.

## Reproduce

```bash
pip install numpy sympy
python verify_maxwell_from_sst.py
```

The symbolic checks take a few minutes.
