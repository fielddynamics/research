# EM03 · Complex coupling polynomial, spinor geometry and electromagnetic phase

**Question.** Can the complex extension of the coupling polynomial and the existing spinor read help describe phase transport, circulation and electromagnetic holonomy?

**Inherited:** `complex_coupling_polynomial`, `mu_spinor`, `theta_from_x`, `spinor_transition_rate`; closed-frame holonomy proof; Walsh read; vortex phase work.

## Initial derivation

Set $x=\cot^2(\theta/2)$, $\mu=x/(1+x)$. The complex polynomial in the algebra reference is $f=17+4e^{i\theta}$, so

$$\frac{f-17}{4}=\frac{x-1+2i\sqrt{x}}{1+x}=\frac{(\sqrt{x}+i)^2}{1+x}.$$

On the upper semicircle, $\operatorname{Re} f=13+8\mu$ and $\operatorname{Im} f=8\sqrt{\mu(1-\mu)}$. Exchange x↔1/x reflects the circle across Re f=17; conjugation reverses the imaginary part. They are different operations. The midpoint is the equal-shares state, not a spatial Field Origin. Differentiation with τ=ln x gives dθ/dτ=−√x/(1+x)=−√(μ(1−μ)); the logistic identity is therefore the square of an angular derivative. None of these identities establishes a physical time rate.

Introduce the second spinor angle φ rather than treating θ as the entire phase:

$$z=(\sqrt\mu,e^{i\varphi}\sqrt{1-\mu}),\qquad z^\dagger z=1.$$

With the convention $\mathcal A=-i z^\dagger dz$, one obtains $\mathcal A=(1-\mu)d\varphi$ and $\mathcal F=d\mathcal A=-d\mu\wedge d\varphi$. For a fixed μ loop, geometric phase is 2π(1−μ) modulo 2π. In θ coordinates curvature is $(1/2)\sin\theta\,d\theta\wedge d\varphi$, whose sphere integral is 2π. The associated metric is $ds^2=\frac14(d\theta^2+\sin^2\theta\,d\varphi^2)$. A local rephasing z→e^{iχ}z shifts A by dχ. This is a mathematical U(1) connection on a spinor family. It suggests a phase geometry to compare with actual vortex link phases; it is not yet the physical electromagnetic potential, whose units, charge normalization and dynamics would need a dictionary.

## Research work

1. Calculate Berry holonomies of actual native eigenprojectors as neighbour phases are varied. Use projector products/overlaps and distinguish Abelian from degenerate-subspace transport.
2. Map the 13/17/21 structural labels separately from a continuous spinor path; see whether trajectories naturally visit parts of the circle without setting an external phase schedule.
3. Compare three operations explicitly: chamber exchange, complex conjugation, and Maxwell duality. Track their effects on the polar read, axial circulation, and signed register.
4. Investigate whether an emergent relative phase can act as a gauge link in EM05. Compare spinor curvature with loop products on the H36 graph and with the electric/magnetic field invariants.

**Output:** phase-space geometry, exact circle and curvature, numerical holonomy trajectories and candidate physical dictionary. The circle, angular derivative and curvature are checked in the included script.
