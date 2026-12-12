# Can a second native resonance supply the charge rotor?

Two polarization channels of the original Stage VII resonance can exchange opposite occupations through their common overlap. In the leading averaged dynamics, one channel supplies the periodic relative phase and conjugate imbalance needed by the dressed-rotor model. But its relaxed charge energy has negative curvature. The same overlap can therefore compensate exchange in this weak-amplitude reduction while a positive electrostatic field still needs a separate microscopic mechanism. [Published frequency-sum resonance](../../hadamard-null-cone-vortex-flywheel/closure-audit/time-face-resonance/REPORT.md) · [Unit-charge and impedance audit](IMPEDANCE_AND_UNIT_CHARGE.md)

## Get the compensating phase from four existing amplitudes

Use two orthogonal polarization directions of the native triplet. In each direction use the lowest carrier from chamber A and the highest carrier from chamber B. Name them \(A,B\) in the first direction and \(V,U\) in the second. Both pairs have the same nonzero detuning and the same cross-vertex matrix element \(c_{rl}\). With free phases removed, the native overlap oscillates as

$$
u(t)=c_{rl}\operatorname{Re}\!\left[e^{-i\Delta t}\big(\bar A B+\bar V U\big)\right].
$$

At the inherited \(t_{\rm vertex}=1\), the first nonzero term of the saturation energy is \(2u^2/\chi\). Its period average is

$$
\bar H=\Gamma|\bar A B+\bar V U|^2,\qquad
\Gamma=|c_{rl}|^2/\chi=14.98719105.
$$

The two cross terms are proportional to \(\operatorname{Re}(\bar A B\,\bar U V)\). Thus they can move one occupation each way across the two pairs. Write \(U=\sqrt{n_U}e^{i\phi_U}\), \(V=\sqrt{n_V}e^{i\phi_V}\), and put \(\theta=\phi_V-\phi_U\) and \(p=(n_U-n_V)/2\). The original amplitude symplectic term \(-n_U\,d\phi_U-n_V\,d\phi_V\) contains \(p\,d\theta\) at fixed reservoir occupation \(R=n_U+n_V\). The cross term is proportional to \(\operatorname{Re}(e^{i\theta}\bar A B)\), and the averaged Hamiltonian conserves

$$
Q=n_B-n_A+2p.
$$

This supplies the compensating canonical pair from the same Stage VII amplitudes. It is a **finite** occupation reservoir with \(|p|\le R/2\). The invariant is for the chosen leading resonant reduction. A globally conserved, tetrahedral-scalar chamber charge for the full Stage VII flow remains a stronger requirement. Occupation quantization and the identification with electric charge require independent justification.

The full inherited 33-amplitude dynamics were integrated for one beat period with both directions populated. At the smallest tested amplitude scale the scaled transfer rates were \(+1.872123,-1.872131,-1.872129,+1.872121\), in the order \(A,B,V,U\). The leading period-average magnitudes are \(1.873399\). The agreement improves as the initial amplitude is reduced, as required for this resonance approximation.

## Test the sign before assigning an impedance

Let \(M=n_A+n_B\), \(R=n_U+n_V\), \(m=(n_B-n_A)/2\) and \(\sigma=m+p=Q/2\). At opposing phase the energy is

$$
\bar H=\Gamma\left(\sqrt{M^2/4-m^2}-\sqrt{R^2/4-p^2}\right)^2.
$$

For \(M\ne R\), the local relaxed branch through \(m=p=0\) has
\(m=M\sigma/(M-R)\) and \(p=-R\sigma/(M-R)\) for \(|Q|<|M-R|\). Substitution gives

$$
\bar H_{\rm relaxed}(Q)=\frac{\Gamma}{4}\left[(M-R)^2-Q^2\right],
\qquad
\frac{d^2\bar H_{\rm relaxed}}{dQ^2}=-\frac{\Gamma}{2}.
$$

At \(M=R\) the relaxed opposing-phase energy can stay zero as charge varies by sharing the imbalance equally. The negative sign for unequal occupations also holds when the full saturation is averaged on the frozen carrier orbit. The averaged energy is an increasing function of the absolute overlap amplitude, and that amplitude decreases as \(Q^2\) increases on this branch. Python checks the weak-amplitude curvature by numerical minimization and checks the sign for the full saturation average. These checks concern the specified resonant slice and do not determine the curvature of every loaded branch.

## Where a positive field energy could come from

The next discriminating calculation is a **constrained response of a stable loaded cell**. The resonant pair can carry the compensating phase. A different part of the energy must provide the positive cost of storing charge. Take a stationary circulating background selected independently of spectroscopy. At fixed boundary flux compute the relaxed electric curvature. Independently, thread a small phase circulation around a diamond hexagon at zero net charge and compute the relaxed magnetic curvature. Both tests need the same native symplectic normalization. Their ratio supplies the impedance, and their signs determine whether the branch can support the proposed vacuum. The existing circulating four-bond Flower branch has a documented odd instability, so its unconstrained Hessian cannot establish a stable vacuum response. [Flower branch and stability test](../../hadamard-null-cone-vortex-flywheel/closure-audit/flower-pair/REPORT.md)

A concrete alternative is to use a positive response under a **flux constraint**. If a native stationary response yields a positive stiffness \(S\) for boundary flux coordinates \(E\), minimizing \(E^\mathsf T S E/2\) subject to \(BE=\rho\) gives the source kernel \((B S^{-1}B^\mathsf T)^+\). This has the correct energy sign on neutral sources. The coefficient \(S\), the identification of flux with the resonant occupation, and the stiffness of the loop phase all have to follow from the same branch. Measuring only a beat frequency or substituting the exploratory \(\alpha\) formula leaves those response coefficients undetermined. The appropriate tests after obtaining them are the hydrogen coupling and the helium and O VII exchange gaps with one fixed normalization. [Gauge and Gauss matching](GAUGE_GAUSS_MATCHING.md)

## Reproduction

With NumPy, SciPy and SymPy installed, run

~~~sh
OPENBLAS_NUM_THREADS=1 python verify_resonant_rotor_candidate.py
~~~
