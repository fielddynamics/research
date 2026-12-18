# The SST Covariant Completion in Its Quasi-Static Limit

*What the four-term covariant action gives where galaxies are observed · Gravity Field Dynamics (GFD) · Field Dynamics Research*

`SST` `covariant-action` `AQUAL` `constitutive-law` `radial-acceleration-relation` `Tully-Fisher` `lensing` `proof`

---

This folder holds a four-page proof and a script that checks every step (32 checks, exact algebra). It was revised after an internal referee-style review ([`referee_review.md`](referee_review.md)), and again in December 2026 (revision 2, below). The SST (scalar-tensor transition) is GFD's covariant action. In this proof's working form the added function is $H = F - y$:

$$S = \int d^4x\,\sqrt{-g}\left[\frac{R}{16\pi G} - \frac{a_0^2}{8\pi G}H(y) - \frac14 Z F_{\mu\nu}F^{\mu\nu} + \mathcal L_{\rm m}\right],\qquad H(y) = F(y) - y,\quad F(y) = y - 2\sqrt y + 2\ln(1+\sqrt y),$$

with $F'(y) = \mu(\sqrt y)$, $\mu(x) = x/(1+x)$, and $Z = e^{-2\Phi/c^2}$ as a static proposal.

The proof derives, exactly, what this action gives in the quasi-static weak field: the regime of rotation curves, the Tully–Fisher relation and galaxy lensing.

## Which function is added, and what is assumed

**The premise.** The choice $H = F - y$ is the one premise of this proof. With $\Phi = c^2\ln N$ the lapse potential, adding a function literally to the curvature term for the same potential gives a weight:
- Paper II's $F_{\rm II} = F/2$ gives $\nabla\cdot[(1 + \mu/2)\nabla\Phi] = 4\pi G\rho$;
- Paper VIII's $F$ gives $\nabla\cdot[(1 + \mu)\nabla\Phi] = 4\pi G\rho$;
- the intended equation, weight $\mu$, needs $H' = \mu - 1$, and $H(0) = 0$ fixes $H = F - y = 2F_{\rm II} - y$.

Other spacetime terms can have the same static limit. Φ is the metric's own potential (the lapse), not a new field, and the tensor sector is the curvature term, so gravitational waves travel at c. The law $\mu$ is taken as input under the premises of the constitutive argument (Letter 2, [Proof 7](../constitutive-law-exchange-symmetry/)), and $F$ is its normalised primitive ([Proof 8](../aqual-energy-functional/)). Matter is minimally coupled; electromagnetic sources and stresses are neglected in the gravitational calculation.

**Lemma 1, derived [T].** With zero shift, lapse $N = e^{\Phi/c^2}$ and spatial metric $e^{-2\Psi/c^2}\delta_{ij}$, the curvature density is exactly $e^{\Phi-\Psi}(4\nabla^2\Psi - 2|\nabla\Psi|^2)$ up to a divergence. Its quadratic part is $2|\nabla\Psi|^2 - 4\nabla\Phi\cdot\nabla\Psi$, so $\sqrt{-g}R/16\pi G$ contributes $(1/8\pi G)[(\nabla\Psi)^2 - 2\nabla\Phi\cdot\nabla\Psi]$, which on $\Psi = \Phi$ is the Newtonian energy $-(a_0^2/8\pi G)y$. The static Lagrangian is that curvature part plus $-(a_0^2/8\pi G)[F(y) - y] - \rho\Phi$. The curvature term supplies the $y$ and $H$ supplies the rest; on $\Psi = \Phi$ this is $-(a_0^2/8\pi G)F(y) - \rho\Phi$. The $-\rho\Phi$ source is minimal coupling, from $-mc^2\sqrt{-g_{00}}$.

**μ applies to a galaxy's net field, not to each mass.** Restricting the law to the net field and recovering general relativity inside bound systems is a further hypothesis (Coles Notes §5.4).

### Revision 2 (December 2026): what changed

The first version took the action as written with $F$ and stated, as "reading (2)", that the curvature term supplies the Newtonian part of $F$; its Lemma 1 asserted that reading as an identity. Revision 2:
- **derives Lemma 1** from the metric (curvature density, verified symbolically for the full static metric), and writes the added function explicitly as $H = F - y$, the premise, instead of a reading of the action;
- **Theorem 1:** $\Psi = \Phi$ by the maximum principle for equal boundary data (the old "vanish at infinity" fails, because $\Phi$ grows logarithmically in the deep field);
- **Theorem 3:** the forward solver is the unique *nonnegative* root for $g_s \ge 0$ (at $g_s = 0$ the roots coincide);
- **Theorem 4:** the ring $\sqrt{2GM/a_0}$ is stated for an exterior point-mass field;
- **Theorem 5:** the Hessian eigenvalues carry $a_0^{-2}$; uniqueness is for weak $H^1$ solutions with fixed Dirichlet trace on a bounded domain, by strict monotonicity (decay of the acceleration alone leaves the additive constant free);
- **Theorem 6:** states geometric optics with a smooth, nonzero $Z$; $\nabla_\mu(ZF^{\mu\nu}) = 0$ keeps the light cone;
- the Remark on reading (2) is replaced by the "Which function is added?" paragraph. Every open problem of the first version is kept.

**Naming.** "SST" names the action. The quadratic g_s = g_t²/(a₀ + g_t) is its spherical field equation. The documentation calls the capacity function f(x) = (21x+13)/(x+1) "the field equation"; Theorem 2 shows these are one equation.

## Results

| Theorem | Result |
|---|---|
| 1. The field equation | From Lemma 1: the Ψ-equation is ∇²(Φ − Ψ) = 0, so Ψ = Φ for equal boundary data (maximum principle) and γ = 1 at leading order. The Φ-equation is ∇·[μ(\|∇Φ\|/a₀)∇Φ] = 4πGρ, with μ = x/(x+1) |
| 2. The capacity form | f(x) = 17 + 4σ(x) = (21x+13)/(x+1) takes 13, 17, 21 at x = 0, 1, ∞, and μ = (f − 13)/8: the same field equation written through the coupling polynomial |
| 3. The spherical field equation | It integrates exactly to the conserved flux r²μg_t = GM, i.e. g_s = g_t²/(a₀ + g_t). The forward solver g_t = ½[g_s + √(g_s² + 4g_sa₀)] is the unique nonnegative root for g_s ≥ 0, and the decoder M_dec = rv⁴/[G(a₀r + v²)] is its exact inverse |
| 4. Limits and scales | See the list below this table |
| 5. Convexity and uniqueness | The energy is strictly convex, with Hessian eigenvalues 2μ/a₀² and 2(xμ)′/a₀²; the field equation is elliptic where ∇Φ ≠ 0 (anisotropy 1 + (1 − μ) ∈ [1, 2], the TetB share). On a bounded domain a weak H¹ solution with given source and Dirichlet trace is unique |
| 6. The single potential | Since Ψ = Φ, light is deflected by the same Φ that sets the dynamics (geometric optics, smooth nonzero Z; Born approximation). A point mass deflects light by 4GM/(bc²) and the deep field by 2π√(GMa₀)/c², for impact parameters well inside the radius R_ext where an external field ends the 1/r regime. Lensing mass equals dynamical mass. The EM factor differs from 1 by ~10⁻⁶ in a galaxy |

Theorem 4 in full:
- **Newtonian limit:** g_t = g_s + a₀ − a₀²/g_s + ….
- **Deep limit:** g_t = √(g_sa₀) + g_s/2 + ….
- **Baryonic Tully–Fisher:** v⁴ → GMa₀ exactly.
- **The TetB share is bounded:** it equals a₀μ, which is always less than a₀.
- **The transition ring:** for an exterior point-mass field, μ = ½ at r = √(2GM/a₀).
- **The phantom density:** √(GMa₀)/(4πGr²) far out.

Theorems 3 and 4 are what the SPARC radial acceleration relation, the Tully–Fisher relation and the mass decoder test.

## What a referee would ask, and the answers

The internal review ([`referee_review.md`](referee_review.md)) raised four major points:
1. **"Reading (2)" is not a property of an action.** In revision 2 the added function is written as H = F − y (the premise), and Lemma 1 is derived from the metric.
2. **γ = 1 was posited.** It is now derived at leading order from the curvature term's Ψ-equation.
3. **The matter coupling wasn't shown.** −ρΦ now follows from minimal coupling, −mc²√(−g₀₀).
4. **Prior work.** The standard AQUAL results are attributed. What's new is the derivation from the SST's own terms.

Minor points:
- the static frame is needed to define |∇Φ|²;
- the deflections use the Born approximation, and the constant deep-field deflection holds only for b ≪ R_ext (the part of the ray inside R_ext gives the fraction (2/π)arctan(√(R_ext² − b²)/b));
- Tully–Fisher holds for an isolated mass, with an external field effect otherwise;
- uniqueness needs boundary conditions (revision 2: weak H¹, fixed Dirichlet trace, bounded domain);
- the remark on Paper I's processing boundary is rephrased neutrally.

## What it leaves open (as the Coles Notes record)

- **The premise H = F − y.** Which spacetime term the native theory adds is not derived; other terms have the same static limit. Docs written with F (llms.txt, the Coles Notes §3, Proof 14) describe the same action in the earlier convention.
- **The metric field equations** beyond leading order, including the stress–energy of the F sector, have not been solved.
- **ℒ_matter** is specified here only in its weak-field form.
- **The covariant meaning of y.** *Answered in the companion proof [`../sst-covariant-time-leg/`](../sst-covariant-time-leg/):* y = c⁴a·a/a₀², with a the acceleration of the tetrad's time leg. It is a scalar with y ≥ 0, it reduces exactly to |∇Φ|²/a₀² with Φ the lapse, and it gives the metric equations' structure. That proof also finds that the SST's f does not tend to a constant at large a, so the net-field rule (Coles §5.4) needs a mechanism.
- **The fourth term has three descriptions in the documents:** disformal and needed for lensing; conformal with a cosmological role; an auxiliary vector field. The variation of α with the potential that it implies is not discussed.
- **The bimetric match.** The match from the locked bimetric theory to μ is open.
- **Paper I's processing boundary.** Paper I's √(GM/a₀) is where x = φ = (1+√5)/2, not where x = 1. The ring μ = ½ is at √(2GM/a₀).

## Contents

| File | Contents |
|---|---|
| [`sst_quasi_static.pdf`](sst_quasi_static.pdf) | The proof, four pages: Setting (which function is added; what is assumed), Lemma 1, Theorems 1–6, Scope |
| [`referee_review.md`](referee_review.md) | The internal referee-style review and the response to each point |
| [`sst_quasi_static.tex`](sst_quasi_static.tex) | LaTeX source (IOP journal class, included) |
| [`verify_sst_quasi_static.py`](verify_sst_quasi_static.py) | Checks for every step: the exact curvature density of the static metric and its quadratic reduction (Lemma 1), the Ψ- and Φ-equations, minimal coupling; F′ = μ; the Euler–Lagrange equation of the static action; the capacity form; the spherical divergence and flux; the quadratic, solver and decoder; both limits; Tully–Fisher; the TetB bound; the ring and φ; the phantom density; the Hessian with a₀⁻², strict monotonicity and |A(p)| ≤ |p|; the deflections; lensing = dynamical mass; the EM factor; and the weights 1 + μ/2, 1 + μ and H′ = μ − 1 |
| [`iopjournal.cls`](iopjournal.cls) | Document class, so the source builds here |

```bash
pip install sympy
python verify_sst_quasi_static.py      # 32/32
pdflatex -interaction=nonstopmode sst_quasi_static.tex
```

## Related

- [Letter 3](../../papers/letter-3-field-closure-of-tetrad-frame/) and its covariant-completion supplement: the action, the reading of Φ, γ = 1.
- [The energy functional of the constitutive law](../aqual-energy-functional/): F, convexity, uniqueness.
- [The constitutive law from exchange symmetry](../constitutive-law-exchange-symmetry/): μ = x/(x+1).
- [The RAR letter](../../papers/letter-radial-acceleration-relation-sparc/) and [the decoding-mass letter](../../papers/letter-decoding-mass-from-rotation-curves/): the spherical field equation on SPARC, and its inverse.
- [`docs/02-gravitation/`](../../docs/02-gravitation/): the field equation (capacity form) and the covariant completion.
