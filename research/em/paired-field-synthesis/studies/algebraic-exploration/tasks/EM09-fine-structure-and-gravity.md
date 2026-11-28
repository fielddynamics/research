# EM09 · Fine structure, the pair algebra and gravitational normalization

**Question.** Is the numerical fine-structure expression connected to an actual EM interaction invariant of the cube and vortex architecture?

**Inherited:** E1 of EM synthesis, coupling polynomial, Hamming association scheme, electron scale in gfd_algebra, G from topology, Proof 26.

## Initial derivation

The inherited candidate is

$$\alpha_{geom}^{-1}=8f(4,0)+1+\binom82^{-1}=137+\frac1{28}.$$

The pair count 28 decomposes 12+12+4 by Hamming distance. It also equals dim Λ²R⁸; this is a different space from the six-dimensional Λ²R⁴ of the spacetime electromagnetic tensor. The canonical antisymmetric pair representation splits 4+4 chambers into 6 within A, 6 within B, 16 cross-chamber pairs. A uniform 1/28 weight is an arithmetic invariant, but geometry also supplies nonuniform pair classes. Investigate actual spectral weights and effective couplings rather than assume the uniform reciprocal. The 2022 CODATA inverse α is 137.035999177(21); the candidate differs by about −2.08 ppm, much larger than measurement uncertainty. This is an interesting approximate identity, not an exact determination of α.

An existing algebraic connection to gravity is worth working through. From the classical electron scale $r_e=\alpha\hbar/(m_ec)$ and inherited $a_0=K^2Gm_e/r_e^2$, insert the topology relation for Newton's constant, $G=(17/13)\alpha^{21}(\hbar c/m_e^2)(1+\alpha/(2\pi))$, derived [D] with its premises stated in the root README. Eliminating G and r_e yields

$$\boxed{a_0=K^2\frac{17}{13}\alpha^{19}\frac{m_ec^3}{\hbar}\left(1+\frac{\alpha}{2\pi}\right).}$$

The inverse gives $m_e$ from a0 and α under the same premises. The exponent 19 is not a new fitted number: two powers cancel because of the classical electron radius. The logarithmic sensitivity to α at fixed m_e is $19+\alpha/(2\pi+\alpha)$. For G at fixed m_e it is $21+\alpha/(2\pi+\alpha)$. This amplifies the 2 ppm discrepancy. If a0 or G is used to calibrate another quantity, the resulting relation is a consistency check, not independent validation. The classical radius is an energy scale; the electrostatic energy of a thin shell is e²/(8π ε0 R), with a geometry-dependent factor of 1/2 relative to e²/(4π ε0 R).

The action prefactor 1/4 alone cannot determine α: rescale A→A'/√Z0 for a constant kinetic coefficient Z0, and the matter coupling becomes e/√Z0. A physical prediction needs the charge vertex and kinetic normalization together. Likewise a finite address space does not bound ratios of eigenvalues or dimensionless couplings, since continuous coefficients can produce arbitrarily small eigenvalues even on two sites.

## Research work

1. Build canonical pair operators from A1,A2,A3, signed Clifford links and their inverses. Calculate eigenvalues, traces, determinant and effective resistance measures; compare which weight, if any, arises from the actual EM energy normalization.
2. Study physical charge normalization using the gauge vertex of EM05 and the boundary Green action of EM08. Compute a dimensionless interaction ratio independently of measured e; distinguish a bare from a renormalized coupling.
3. Propagate uncertainty and input dependencies through the existing α, G, m_e, a0 and H relations. Compare alternate pair-weight models and publish the full candidate family, not only the closest match.
4. Examine whether the determinant from Proof 26 and the EM pair response are linked by an actual microscopic operator or simply share the same geometry. Keep the proof's conditional mechanism intact.

**Output:** coupling operator candidates, sensitivity dictionary, numerical comparisons and independent-input graph. Initial arithmetic and elimination are checked by `../verify_algebra.py`.
