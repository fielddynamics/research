# 06 — Clifford cube, spinor phase and Maxwell–SST bridge

[Contents](../README.md) · Next: [Neighbours and closure](07-neighbours-and-recursive-settlement.md)

## Signed transport [T]

Cube address flips $X_i$ commute. Clifford left multiplication $L_i=X_i\prod_{j<i}Z_j$ includes the sign cocycle. Consequently $L_i^2=I$, $L_iL_j=-L_jL_i$ for $i\ne j$ and $L_iL_jL_iL_j=-I$. The unsigned loop is $+I$. The squared directional symbol is $(\sum_i k_iL_i)^2=|k|^2I$. This is an algebraic mechanism for a wave operator, not a proof that the H36 hopping operator equals the signed derivative. H36 has its own explicit graph.

![Signed and unsigned loops](../figures/clifford-loops.svg)

The cube has Clifford grades $1+3+3+1$. In the inherited Maxwell representation $F_c=E+IB$, $I=e_1e_2e_3$, the operator $\partial_t+\nabla$ yields Gauss, Ampère, Faraday and the magnetic divergence equation by grade. Multiplication by $I$ gives the **signed** antipodal complement and squares to −1; unsigned spatial antipodal permutation squares to +1. Ordinary spatial parity of fields is not electric–magnetic duality. The H36 polar and axial observables have the appropriate rotation types to motivate a map to these grades; no such map has been derived for arbitrary electromagnetic fields.

## The coupling phase [T]

From the algebra reference, $x=\cot^2(\theta/2)$, $\mu=\cos^2(\theta/2)$, and

$$f=17+4\frac{x-1+2i\sqrt{x}}{1+x}=13+8\mu+8i\sqrt{\mu(1-\mu)}.$$

![Polynomial phase](../studies/algebraic-exploration/figures/complex-polynomial.svg)

Extend the real meridian to the normalized spinor $z=(\sqrt\mu,e^{i\varphi}\sqrt{1-\mu})^T$. For the convention $\mathcal A=-iz^\dagger dz$, the connection and curvature are

$$\mathcal A=(1-\mu)d\varphi,\quad \mathcal F=-d\mu\wedge d\varphi=\tfrac12\sin\theta\,d\theta\wedge d\varphi.$$

The oriented sphere flux is $2\pi$. This is the familiar two-state Berry geometry, not an identification of the Berry connection with the physical electromagnetic potential. Explore the pullback from actual vortex-state paths and the relation to link holonomies; the relative phase is an additional coordinate, not fixed by $x$.

## Electromagnetism from the SST [T given action]

Distinguish the AQUAL kinetic function from the electromagnetic two-form $F=dA$. With $Z=e^{-2\Phi/c^2}$ and a consistent signed current three-form, the action's vector equation is $dF=0$, $d(Z\star F)=\mathcal J$. In a flat local frame (units $c=1$), set $D=ZE$, $H_{\rm em}=ZB$. The sourced grades act on $ZF_c$ and the homogeneous grades act on $F_c$, not on $ZF_c$.

The source-free reciprocal-medium duality $F'=Z\star F$, $Z'=1/Z$ uses $\star^2=-1$ on Lorentzian two-forms. The flat-background energy equation is

$$\partial_t u+\nabla\cdot(Z E\times B)=-J\cdot E+\frac{\dot Z}{2}(B^2-E^2),\qquad u=\frac Z2(E^2+B^2).$$

This differs from an ordinary conserved H36 norm. The local null characteristic speed is unchanged by the scalar factor (geometric optics); variable impedance can still reflect and redistribute amplitude. The gauge-covariant graph current in EM05 is a candidate mathematical language for discrete transport; the current of a graph amplitude is not yet Maxwell's physical electric current.

**Reproduce:** EM01–03, EM05 and EM07 in the [EM study verifier](../studies/algebraic-exploration/verify_algebra.py). Detailed derivations and further work are in the [EM task register](../studies/algebraic-exploration/README.md).
