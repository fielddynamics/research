# Four-port closure and Chapters 5–6 of Gravity Field Dynamics

Review of *Four-Port Field Closure, AQUAL/BIMOND Duality, and Triforce Coupling* (nine-page summary) against the Volume I plan and the current draft chapters. Page numbers refer to the summary. The repeated application of the bond matrix below is a proposed test. The summary specifies only one bond.

## 1. Chapter 5 · The Other Half of Gravity

Proof 5 constructs the alternating pattern χ. Proof 6 treats a frame reversal under two ways of transferring a metric-compatible connection. Three distinct transformations matter here.

* Exchanging the two sets of sampling directions sends n to −n. The cubic moment changes sign.
* An odd permutation of the four legs sends χ to −χ. For example, exchanging two Cartesian axes on the standard tetrahedron exchanges two vertices and leaves xyz unchanged. The cubic therefore cannot by itself realize the alternating representation.
* Reversing the spatial rulers while keeping the clock fixed changes the tetrad root. To infer a torsion response requires a rule for transferring the connection and a source law.

For unit u, put t = n·u and define Δ as π times the four samples minus the solid-angle integral. With the product of the three vertex signs equal to σ, averaging over the signs retains xyz in the third moment and only even powers in the fourth. In particular,

$$
\Delta_\sigma[t^3]=\sigma\frac{8\pi}{\sqrt3}u_xu_yu_z,\qquad
\Delta_\sigma[t^4]=\frac{8\pi}{9}\left(\frac35-\sum_i u_i^4\right).
$$

The sphere moments are 0 and 4π/5. Thus for y=A−Bt the scalar y and y² are exact, and the leading cubic and quartic terms on pp. 2–3 follow. The dual read is the mean of the two reads. It removes every odd harmonic exactly. The degree-five harmonic vanishes since the only invariant homogeneous polynomial of degree five is proportional to r²xyz, a trace. A fifth Taylor power can still contain degree three. Complete monotonicity fixes the derivative signs, while the angular moments can have either sign.

**A test at address 001.** The chapter dictionary has 16 addresses per face pair after two subdivisions. The PDF has 16 tiles across four faces after one. Apply W provisionally to the last digit under prefix 00. A unit input at 001 goes to 002 and 003 with weight 2/9 each and 000 with weight 1/9. The last is an average address. Thus a pure difference input can feed an average. If the numbers represent connection data, one must impose metric compatibility and specify the transport law before interpreting these outputs. The matrix alone supplies neither a value for torsion nor an equation of motion.

## 2. Chapter 6 · The Hadamard cycle and the gravitational constant

The 21 contrasts are obtained after a simultaneous third-turn on all three address digits. Only 000 is fixed. The remaining 63 addresses give 21 orbits. The invariant space has dimension 22 including the constant, with 1+4+16 contrasts. Independent rotations within individual faces would discard information that the simultaneous turn preserves.

**Local matrix test.** For equal planar tile areas, in lateral-first order let 1 denote the all-ones vector and d=(−1,−1,−1,3). Direct multiplication of p. 9 gives

$$
 W\mathbf1=\tfrac23\mathbf1+\tfrac19d,\qquad
 Wd=\tfrac13\mathbf1+\tfrac49d.
$$

The two lateral zero-sum modes have eigenvalue −2/9. The bright block has eigenvalues 1/3 and 7/9. Thus W is full rank. Eight dark modes require four copies. The rank-one central filter is exactly the outer product of the central column and row divided by the central entry. Selecting that path needs a physical justification. The overlap fractions refer to plane areas, while the solid angles on p. 8 have relative weights 1,1,1,3. A flux model needs an explicit measure and a rule for the uncovered tips.

**A falsifiable extension.** Apply identical W blocks to each of 16 prefixes ab with c=a central, using the chapter's convention. This commutes with the simultaneous turn. The 16 invariant fine contrasts contain six independent central-versus-lateral patterns, one per orbit of prefixes (one fixed prefix and five triples). Each maps into its prefix mean with coefficient 1/3. The two lateral differences per prefix have zero mean output. Hence the map from fine contrasts into the coarser invariant readings has rank six, including the global mean. The supplied script checks this directly. Mixing among contrasts is compatible with a general linear circuit. Leakage to the global mean means the 21 contrasts alone are not closed under this extension.

**An experimental distinction.** If a receiver subtracts the local mean after each bond, the projected contrast amplitudes are 4/9 and −2/9 twice. With equal Euclidean normalization and squared-amplitude detection, the corresponding intensity gains are 16/81 and 4/81 twice. This predicts a 4 to 1 ratio for the two types of input. If the mean is allowed to return on a second pass, the d coefficient in W²d is 19/81 instead of 16/81. This distinguishes the two rules without fitting G.

Proof 35 obtains 17/13 from the reference slopes. The bond has yet to supply the serial route, the response weights, the assignment of amplitude versus intensity, or the geometric mean α. The scalar coupling assumption remains necessary. Recalculation gives G (tree) = 6.66647654 × 10⁻¹¹ and G (trial) = 6.67421905 × 10⁻¹¹ in SI units. The trial correction remains exploratory.

## 3. Corrections before using the field calculations

### Geometry and stagnation, pp. 4–5

If the radial strength is s₀+δs₂(n), the first variation of y is 2(s₀−gₑt)δs₂/a₀². The tδs₂ term generically contains degree three already in y. For instance take u along z and δs₂ proportional to nₓnᵧ. Exactness on a triaxial surface requires additional symmetry or a new weighted calculation.

At ε=1 a port displaced by angle θ has √y = 2xₑ|sin(θ/2)|. Consequently

$$
 H=-x_e^2\theta^2+\tfrac23 x_e^3|\theta|^3+O(\theta^4).
$$

The first nonanalytic term is cubic at finite field. The function is twice continuously differentiable in angle. Taking the strong-field limit first can mimic a linear cusp outside the small angular region. Odd cancellation remains exact. The small-ε hierarchy loses its usefulness near unity, with no discontinuous jump. Table 2's 0.32% compares cubic coefficients, equivalently leading F terms. The full H sphere integral starts at −8πxₑ², so its relative error tends to zero. The 2.85% strong-field figure uses the magnitude of the leading H integral. Both are for the stated port orientation.

### Flux, pp. 5–6

Use the inward-positive convention of the summary and define the deficit j_B by

$$
 J_n=\mu(g_s-g_et),\qquad j_B=(g_s-g_et)-J_n=-H'(A-Bt)(g_s-g_et).
$$

Here μ=1+H′. A surface flux carries a further R². The 4πGM identity applies to the prescribed Newtonian part with g_s=GM/R². The superposed trial field is not in general a solution of the nonlinear AQUAL equation.

Expanding j_B at t=0, all derivatives evaluated at A, gives

$$
 c_3=\tfrac12 g_e H''' B^2+\tfrac16 g_s H^{(4)} B^3,\qquad
 c_4=-\tfrac16 g_e H^{(4)} B^3-\tfrac1{24}g_s H^{(5)} B^4.
$$

Multiply each by its corresponding quadrature moment once. With x=xₑ the leading odd and even residuals divided by 4πg_s are

$$
 -\sigma\frac{x(1+3x)}{\sqrt3(1+x)^3}\epsilon u_xu_yu_z+O(\epsilon^3),
 \qquad
 -\frac{x(1+4x+5x^2)}{9(1+x)^4}\epsilon^2(3/5-S_4)+O(\epsilon^4).
$$

The printed expressions omit x. The sphere deficit divided by 4πg_s tends to (3+2x)/[3(1+x)²]. At x=1.5, ε=0.00037, numerical integration gives 0.3200, odd [111] −2.171 × 10⁻⁵ for TetA and dual [100] +4.263 × 10⁻⁹. These agree with Table 3 despite the symbolic errors.

### Cassini, pp. 6–7

A quadrature error as a function of host orientation does not automatically specify a spatial boundary field. Even if an ℓ=4 boundary acceleration δg is imposed, a regular harmonic potential scales as r⁴, its acceleration as r³ and its tidal Hessian as r². The direct tidal scale is therefore of order (δg/R)(r/R)² up to angular factors in the isotropic Laplace model. A genuine induced ℓ=2 potential has a constant Hessian. The anisotropy ratio alone supplies no bound on its coefficient.

The stagnation radius is r_M/√xₑ, about 0.0278 pc for the stated solar parameters, distinct from r_M≈0.034 pc. At ε=1 and xₑ=1.5 the numerical dual deficit residual along [111] is −0.002956 of 4πg_s. Converting this number to a Cassini observable requires a boundary prescription and an interior field solution. Neither the claimed margin nor a unique choice of Jacobi radius follows. This review uses the summary's observational benchmark without independently auditing the ephemeris fit.

### Response law, pp. 7–9

The scalar Legendre relation holds for conjugate magnitudes w=x²/(1+x) with consistent constants. Two independently prescribed affine squared fields are generally not pointwise conjugate. The relation alone cannot cancel their quadrature errors. The shared response q=z/(1+‖z‖) preserves a zero sum because it multiplies all components by the same scalar. Any scalar function of the norm does that. The vacancy cost selects this particular function. This is a natural opening for Chapter 7 once the norm and its conversion to physical field strength are specified.
