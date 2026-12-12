# A conserved Gauss source and the missing electric normalization

The Stage VII resonance can be coupled to a lattice gauge field using its existing 104 bonds. With a specified matter charge, the bond currents then preserve Gauss's law exactly. On the diamond lattice, the elementary hexagons give two transverse waves at long wavelengths. The wave speed fixes a product of electric and magnetic coefficients, while electrostatic exchange depends on the electric coefficient alone. This leaves one independent normalization to derive before the native model can predict the helium gap. [Native helium exchange test](NATIVE_HELIUM_EXCHANGE.md) · [Stage VII source](../../hadamard-null-cone-vortex-flywheel/closure-audit/stage_vii.py)

## What charge can be conserved on the bare graph?

For a diagonal read \(Q=\operatorname{diag}(q_i)\), conservation by a fixed Hermitian hopping \(H\) requires \([H,Q]=0\). On each inherited nonzero bond,

$$
[H,Q]_{ij}=H_{ij}(q_j-q_i).
$$

The Stage IX graph and the Stage VII \(H_0\) graph are both connected, so every conserved diagonal read for those fixed hoppings is proportional to the identity. On the Stage IX chamber-sign read, an equal-amplitude two-tile state with relative phase \(i\) gives \(\dot Q=2\) on one actual cross-chamber bond. This rules out identifying the bare diagonal chamber difference with a conserved electric source. It leaves room for an independent charged register or a conserved read that includes another dynamical contribution. [Existing scalar quadratic charge obstruction](REPOSITORY_ELECTRIC_RESPONSE.md#a-scalar-charge-obstruction-on-the-isolated-cell)

## A gauge completion of the inherited overlap

Orient each graph link \(e:i\to j\), and take the incidence matrix \(B\) with \(+1\) at the tail and \(-1\) at the head. Give the link a real phase coordinate \(a_e\) and a conjugate field \(E_e\). Assign a common charge \(q\) to the matter amplitudes in the connected graph. Multiply each inherited hopping by the Peierls factor \(e^{iq a_e}\) on the oriented link and its conjugate on the reverse. Use this in both \(H_0[a]\) and \(V[a]\). The matter energy is still

$$
H_{\rm mat}=\psi^\dagger H_0[a]\psi+F_t\!\left(\tfrac12\psi^\dagger V[a]\psi\right).
$$

It is invariant under \(\psi_i\mapsto e^{iq\theta_i}\psi_i\) and \(a\mapsto a+B^\mathsf T\theta\). In particular, the nonlinear overlap and its gain are invariant. The original amplitude equation is recovered when the link phases are held at zero. The new dynamical links in this completion have an independently specified electric energy \(H_E=\kappa\|E\|^2/2\).

Writing \(u=\psi^\dagger V[a]\psi/2\) and \(G=F_t'/2\), the outgoing charge current on each link is the phase derivative of the matter energy,

$$
J_e=\frac{\partial H_{\rm mat}}{\partial a_e}
=-2q\,\operatorname{Im}\!\left[
\bar\psi_i\big((H_0)_{ij}+G(u)V_{ij}\big)e^{iqa_e}\psi_j
\right].
$$

The site equation yields \(\dot\rho=-BJ\) for \(\rho_i=q|\psi_i|^2+\rho_{i,{\rm background}}\). With temporal gauge and a magnetic term \(H_B=\beta\|Ca\|^2/2\), where \(C\) sums link phases around oriented loops, the field equation is \(\dot E=-J-\beta C^\mathsf T Ca\). The incidence identity \(BC^\mathsf T=0\) then gives

$$
\frac{d}{dt}(BE-\rho)=0.
$$

The time integration uses the isolated Stage VII cell, a fixed compensating background, \(q=-1\) and the illustrative dimensionless stiffness \(\kappa=0.8\). It checks the field and matter evolution on all 104 original bonds with electric dynamics. The maximum Gauss residual was \(1.3\times10^{-13}\) and the maximum total energy drift was \(3.1\times10^{-11}\). Python checks the phase covariance and the current by an independent energy finite difference. The charge assignment and its compensating background define the test. Neither follows from the optical chamber sign.

## The diamond wave speed leaves an electric coefficient free

On the diamond lattice let the four bond vectors be \(h d_j\), with the tetrahedral sign vectors \(d_j\), and use four translation representatives of the elementary six-link loops per primitive cell. The verifier constructs \(B(\mathbf k)\) and \(C(\mathbf k)\) and checks the discrete curl–gradient identity \(C(\mathbf k)B(\mathbf k)^\dagger=0\). On the two transverse modes in the long-wavelength limit,

$$
\omega_\perp^2 \sim 16\kappa\beta h^2|\mathbf k|^2 .
$$

The coefficient follows by expanding the hexagon circulation on link fields proportional to \(d_j\cdot\mathbf A\). The leading Cartesian curl Gram matrix is \(64h^2(|\mathbf k|^2I-\mathbf k\mathbf k^\mathsf T)\), and the link norm of these Cartesian fields is \(4|\mathbf A|^2\).

Static minimization of \(H_E\) at fixed \(BE=\rho\) gives \(E=B^\mathsf T L^+\rho\) and \(H_{\rm el}=\kappa\rho^\mathsf T L^+\rho/2\), where \(L=BB^\mathsf T\). For two charges this gives the pair kernel \(\kappa q_1q_2 L^+\). Therefore the change \((\kappa,\beta)\mapsto(\lambda\kappa,\beta/\lambda)\) preserves the **entire free transverse spectrum** and multiplies the electrostatic exchange by \(\lambda\), for fixed charge and orbitals. The verifier checks the invariance on a cube axis, a body diagonal and a generic direction.

There is a corresponding physical normalization target. The unscaled diamond Laplacian has acoustic eigenvalue \(2h^2|\mathbf k|^2+O((h|\mathbf k|)^4)\). The primitive cell has volume \(16h^3\), and the acoustic projector gives half the spectral weight on each sublattice. Thus the long-distance per-site Green function is \(L^+_{ij}\sim h/(\pi r)\). With energy unit \(\mathcal E\) and time unit \(\hbar/\mathcal E\), this gauge completion gives

$$
c=\frac{4\mathcal E h}{\hbar}\sqrt{\kappa\beta},\qquad
\alpha_{\rm eff}=\frac{\mathcal E\,\kappa q^2 h}{\pi\hbar c}
=\frac{q^2}{4\pi}\sqrt{\frac{\kappa}{\beta}}.
$$

For a unit charge assignment the measured fine-structure constant requires \(\kappa/\beta\simeq0.00840912\) in this normalization. This value comes from the measured electromagnetic coupling. The geometry and wave speed alone permit an entire family of values. A native derivation must fix the charge representation and the ratio of electric to magnetic stiffness from the same charged dynamics before the helium gap becomes a parameter-free prediction.

The repository's continuum SST Maxwell dressing fits the same family. For a locally constant \(s=e^{-2\Phi/c^2}\), the Hamiltonian in electric displacement and magnetic field scales as \(D^2/(2s)+sB^2/2\) in its normalized units. Thus the matching is \(\kappa(s)=\kappa_0/s\), \(\beta(s)=\beta_0s\). It reproduces constant wave speed and \(\alpha_{\rm eff}(s)/\alpha_{\rm eff}(1)=1/s\). It gives the change relative to the flat normalization, leaving the absolute ratio \(\kappa_0/\beta_0\) and the charge assignment as microscopic inputs. [SST Maxwell action and vacuum impedance](https://github.com/fielddynamics/research/blob/main/research/em/maxwell-from-the-sst-action/README.md)

The [follow-up charge and impedance audit](IMPEDANCE_AND_UNIT_CHARGE.md) checks the native conserved quadratic reads, derives the unit sectors of the separate dressed rotor and tests the archived geometric coupling on the helium gap.

## Reproduction

With NumPy, SciPy and SymPy installed, run

~~~sh
OPENBLAS_NUM_THREADS=1 python verify_gauge_gauss.py
~~~

The script tests the bare chamber sign, gauges the original nonlinear overlap, integrates the coupled electric and matter equations, and calculates the diamond curl and Gauss normalization.
