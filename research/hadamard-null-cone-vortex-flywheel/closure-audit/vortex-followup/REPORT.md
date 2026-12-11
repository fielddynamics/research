# What the flywheel proves about the vortex

The repository proves sustained circulation on the specified flywheel graph. It also calculates a polar Field Origin read toward a source, using a directional centre absent from the earlier Stage VII forced-response calculation. The two results give a specific mechanism worth testing. The stationary coexistence calculation below identifies its next mathematical step.

## Three results in the repository

1. **Local flywheel.** The conservative 33-site witness keeps all 24 outer ring currents circulating on an open set of initial phases and generates nonzero circulating current on the central tile graph. Its core is divergence-free, and the sign of its angular moment follows directly from the bond currents. The same model has a stationary state carrying both sets of currents. I reran the 809 new and 984 inherited checks. [Sustained flywheel](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md#4-t-actual-ring-currents-and-actual-core-currents-in-the-same-trajectory)
2. **Directional Field Origin.** Stage IX expands the centre to a scalar amplitude \(a\) and a complex triplet \(\mathbf b\). The phase-neutral polar read is \(\mathbf P=2\operatorname{Re}(a^*\mathbf b)\). The axial read is \(\mathbf C=-i\bar{\mathbf b}\times\mathbf b\). The actual two-cell transfer points \(\mathbf P\) toward a non-dark source to leading order in time, with a leading magnitude of order \(t^6\). I reran 130 checks. [Field Origin gravity read](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/FIELD_ORIGIN_GRAVITY_READ.md#2-the-existing-coupled-vortex-model-gives-a-source-directed-read-td)
3. **Long-wave read.** The same 36-coordinate microscopic cell on the Flower network has a scalar band with positive quadratic stiffness. In the stated band-edge frame its projected static susceptibility behaves as \(1/(D|k|^2)\), and a real envelope on that band has a polar intensity-gradient read. The band calculation uses a real, noncirculating scalar reference. I reran 194 checks. [Spectral gravity read](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/SPECTRAL_GRAVITY_READ.md#3-the-polar-read-and-static-pole-now-share-the-same-operator-d)

The Stage VII calculation in the first report selected a coherent boundary profile on an older cell. Its stiffness sign applies to that input and branch. The directional Origin calculation below instead couples to the phase-neutral observable already defined in the repository.

## Exact stationary test using the Stage IX read

Take the existing isolated Stage IX 36-coordinate Hamiltonian \(H\) and add the static work term \(-\mathbf x\cdot\mathbf P\), with real imposed drive \(\mathbf x\) and \(R=|\mathbf x|\). This is a candidate coupling to the native read in model units. Let a stationary state have a single frequency and ask whether the same Origin can carry both \(\mathbf P\ne0\) and \(\mathbf C\ne0\).

The scalar Origin lives in the invariant subspace spanned by constant outer amplitudes, constant base amplitudes and the scalar centre. Each polar coordinate has a four-dimensional invariant subspace spanned by the two outer face-index reads, the base read and that one Origin coordinate. Exact matrix multiplication in the 36-coordinate model gives their endpoint resolvents

\[
S(\lambda)=\frac{N_s}{D_s}=\frac{\lambda^2+6\lambda-3}{\lambda^3+6\lambda^2-11\lambda-24},
\qquad
B(\lambda)=\frac{N_p}{D_p}=\frac{\lambda^3+2\lambda^2-11\lambda+4}{\lambda^4+2\lambda^3-19\lambda^2-4\lambda+32}.
\]

The orthogonal complement has zero projection onto all four Origin amplitudes. With the drive along one axis, only the polar subspace parallel to \(\mathbf x\) couples to the scalar. The coupled block has characteristic polynomial

\[
D_sD_p-R^2N_sN_p.
\]

The two transverse blocks keep the unperturbed polynomial \(D_p\). Exact polynomial gcds give \(\gcd(D_s,D_p)=1\) and \(\gcd(D_p,N_sN_p)=1\). At \(R=0\) scalar and polar Origin amplitudes therefore have distinct frequencies. For \(R>0\), a transverse eigenfrequency cannot belong to the mixed block. In a stationary transverse state the scalar amplitude vanishes and hence \(\mathbf P=0\), with \(\mathbf C\) potentially nonzero. In a stationary mixed state, \(\mathbf b\) points along a single real direction times a complex scalar, and hence \(\mathbf C=0\), with \(\mathbf P\) potentially nonzero. Thus \(|\mathbf P||\mathbf C|=0\) for every single-frequency state of this isolated cell under this work term. The result concerns the **Origin** reads. Outer tile currents, coupled cells, nonlinear feedback and multifrequency states are distinct dynamical questions.

The exact longitudinal read does respond to the drive. At a simple polar root \(\lambda_p\) the eigenvalue shift is \(\lambda-\lambda_p=R^2 S(\lambda_p)\operatorname{Res}_{\lambda_p}B+O(R^4)\). The Hellmann–Feynman derivative gives \(\mathbf P=-\nabla_{\mathbf x}\lambda\). Different polar roots give different signs and magnitudes. The script checks the polynomial identity and response in the full 36-dimensional eigenspaces. The maximum sampled product \(|\mathbf P||\mathbf C|\) was \(3.68\times10^{-15}\).

For simultaneous circulation and a quasi-static polar response, the next microscopic calculation needs a coupled or nonlinear state that permits scalar–polar coherence in a circulating background. For instance, simply superposing isolated scalar and polar eigenmodes at distinct frequencies gives an oscillating read with zero infinite-time mean. A nonlinear lock or a maintained external reference would change the calculation.

## What the galaxy measures directly

For the azimuthally averaged rotation field of a thin disk, take a circular tracer speed \(v(r)\). The circulation \(\Gamma\) and axial vorticity \(\omega_z\) are

\[
\Gamma(r)=2\pi r v(r),\qquad
\omega_z=\frac1r\frac{d(rv)}{dr},\qquad
\frac{d\Gamma}{dr}=2\pi r\omega_z.
\]

A flat rotation curve thus gives distributed vorticity \(\omega_z=v_\infty/r\). This is a direct kinematic sense in which the galaxy is a vortex. A spiral image supplies morphology, and the velocity field supplies the circulation measurement. The flow across a boundary is a different observable. In a thin axisymmetric gas disk the inward mass flux is \(\dot M=-2\pi r\Sigma v_r\), which requires the surface density and radial velocity. For the exact Burgers model in the repository, the far-field swirl instead approaches \(\Gamma_\infty/(2\pi r)\) at fixed asymptotic circulation. The galaxy's flat curve and the Burgers outer profile have different radial vorticity distributions. [Tug-of-war and vortex comparison](https://github.com/fielddynamics/research/tree/main/proofs/constitutive-law-tug-of-war) · [Vortex hourglass](https://github.com/fielddynamics/research/tree/main/research/vortex-hourglass)

The GFD decoder gives a quantitative bridge to the rotation data. In a circular exterior where the baryonic monopole approximation applies, \(g_t=v^2/r\) and \(g_s=GM/r^2\). The decoded strength is

\[
w=\frac{g_t(g_t-g_s)}{g_s}=\frac{v(r)^4}{GM}-\frac{v(r)^2}{r},
\qquad w_\infty=\frac{v_\infty^4}{GM}.
\]

The quiet GFD condition \(w=a_0\) therefore gives \(v_\infty^4=GMa_0\). The measured vortex kinematics lets us infer \(w\) within this decoder. Establishing that value as the output of the native flywheel still requires a law relating its microscopic work and current to the galactic source and flux. [Coles Notes, tug of war and mass decoding](https://github.com/fielddynamics/research/blob/main/GFD_COLES_NOTES.md#48-the-tug-of-war-tl-p-tugofwar-42-checks-researchconstitutive-law-ux-85-tests)

## Reproduce

Run `python check_vortex_bridge.py` with NumPy, SymPy, SciPy and Matplotlib installed. The script uses the unchanged geometry-construction prefix of [the repository verifier](../../verify_coupled_origins.py).
