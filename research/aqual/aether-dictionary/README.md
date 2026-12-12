# The SST as a Corner of Einstein–Aether Theory

*Research note · Gravity Field Dynamics (GFD) · Field Dynamics Research · December 2026*

`SST` `einstein-aether` `khronon` `PPN` `TetB-share` `bound-law` `vorticity` `audit`

---

## What this shows, and why it matters

A summary document circulated in December 2026 argued that GFD's covariant action *requires* an Einstein–aether completion: a kinetic term for the unit timelike vector, with its own coefficients c₁…c₄, tuned onto a narrow slice to pass gravitational-wave and solar-system tests. If that were right, the SST would be incomplete and would carry four new parameters.

This note intersects that document with what the repository already proves, and finds the opposite: **the SST is already a member of the Einstein–aether family, at one special corner, and its single free coefficient is the TetB share.** Everything the document tunes by hand, the SST fixes by its law:

| Einstein–aether coefficient | SST value | Consequence |
|---|---|---|
| c₁₃ (twist + shear) | **0** | gravitational waves at c, by construction |
| c₂ (expansion) | **0** | the aether scalar does not propagate: it is the khronon fluid |
| c₁₄ (acceleration) | **2(1 − μ)**, twice the TetB share | varies with the field |

With that dictionary the aether's own textbook formulas read back as GFD:

$$\frac{G_N}{G} = \frac{1}{1 - c_{14}/2} = \frac{1}{\mu}\qquad\text{(the constitutive boost } g_t = g_s/\mu\text{)}.$$

Why it matters: it closes a question someone will ask of every MOND-type covariant theory (does it need an aether, and with what coefficients?) using results the repository already has, and it ties three separate proofs together through one quantity, the TetB share.

**Status.** Section A is [D]: exact algebra on the stated identification f′(a) = 2a(μ − 1) of the [khronon proof](../../../proofs/sst-khronon-preferred-frame/), read locally (a field-dependent c₁₄ is a linear-response reading, not a constant coupling). Sections B and C are exact algebra [T], checked by script. Section D audits the document's remaining claims. All 27 checks are in [`verify_aether_dictionary.py`](verify_aether_dictionary.py), output in [`verify_output.txt`](verify_output.txt).

---

## A. The dictionary

The [khronon proof](../../../proofs/sst-khronon-preferred-frame/) already shows that the SST is Blanchet and Marsat's preferred-foliation theory at **β = λ = 0** in Bonetti and Barausse's parametrisation, whose coefficients are those of Einstein–aether theory restricted to a hypersurface-orthogonal time leg: α ↔ c₁₄, β ↔ c₁₃, λ ↔ c₂. Its function f(a) = a₀²[F(y) − y] has f′(a) = 2a(μ − 1). Bonetti and Barausse's f_BB = −2f then has slope 4a(1 − μ), so the effective acceleration coefficient is

$$c_{14}^{\rm eff} = 2(1-\mu) = \frac{2}{1+x}.$$

Reading the document's formulas at that point (checks A1–A9):

- **Tensor speed.** c_T² = 1/(1 − c₁₃) = 1. The SST passes GW170817 without tuning.
- **Newton's constant.** G_N = G/(1 − c₁₄/2) = G/μ: the aether's renormalisation of G *is* the constitutive law.
- **The ghost-free window** 0 < c₁₄ < 2 is the statement 0 < 1 − μ < 1: both chambers carry a positive share. The edge c₁₄ = 2 is pure TetB, reached only as x → 0.
- **The aether scalar** has speed² ∝ c₂ = 0: it does not propagate. This is the khronon proof's Theorem 1 (c_s² = 0) and its Theorem 2 (the khronon is a conserved fluid, the phantom density).
- **α₂.** The document's α₂ has a pole at c₂ → 0, with c₂α₂ → c₁₄²/(2 − c₁₄). This is identical to the khronon proof's λα₂ → −α²/(α − 2). The document escapes the pole by moving to c₂ ≠ 0; the repository instead uses Flanagan's slow-motion method, which applies exactly at β = λ = 0 and gives α₁ = α₂ = 0 in a star system under the net-field rule.
- **α₁ = −4c₁₄ = −8(1 − μ).** In the drainless dimple it is zero. Even read point by point at 1 AU it is −1.6 × 10⁻⁷, inside the bounds. The pointwise reading fails on the tail and on α₂, not on α₁.
- **Cosmology.** G_cosmo/G_N = (2 − c₁₄)/2 = μ at c₁₃ = c₂ = 0.

**What this answers.** The document's worry was that without an aether kinetic term the time leg's equation is algebraic and the scalar dynamics collapse. In the SST the time leg is not a free vector: it is the normal to the preferred foliation, and its acceleration already appears in F(y). Its equation is the conservation law of the TetB fluid (khronon proof, Theorem 2). The SST's covariant action is complete; the aether coefficients are not new parameters but readings of μ.

## B. One generator for both laws

The document writes both of GFD's laws as the stationary point of one function of the odds r = μ/(1 − μ):

$$\mathcal F_b(r;x) = \tfrac12 r^2 + \tfrac{b}{3}r^3 - xr \;\Rightarrow\; r + b r^2 = x.$$

b = 0 is the drained law μ = x/(1 + x); b = 1 is the bound law x(1 − μ)² = μ of the nuclear papers (B1–B2). Read against the repository's [tug-of-war proof](../../../proofs/constitutive-law-tug-of-war/), which shows exchange symmetry μ(1/x) = 1 − μ(x) holds only for screening laws with m = p:

- **The bound regime is exactly where the TetA/TetB exchange fails** (B3). Under x → 1/x, r → 1/r the defect is proportional to b. This matches the repository's reading of the bound law as two-way: each partner is both source and response, so the chambers are no longer interchangeable.
- **The bound law has a closed-form action** (B4), in the same form as the SST's F(y):
  $$F_1(y) = y + \sqrt y - \tfrac16(4\sqrt y + 1)^{3/2} + \tfrac16,\qquad F_1'(y) = \mu_b(\sqrt y).$$
- **The TetB share reads cleanly in both regimes** (B5–B7). Drained: x(1 − μ) = μ, capped at a₀. Bound: x(1 − μ_b) = r, the odds itself, growing like √x with no ceiling. In a bound field TetB's pull keeps rising with the field.
- **Both laws are stable** (B8) by Flanagan's test (μ′ ≥ 0 and the share non-decreasing), and μ_b(1) = φ⁻² (B9).

The document's interpolation b(ρ) = (ρ/ρ_c)/(1 + ρ/ρ_c) between the regimes is a new premise and is not adopted here. The repository's natural continuous family is x = r(1 + r)^{m−1}; the two agree only at the endpoints.

## C. The flux's vorticity is the khronon's inertia

For J = μ(x)∇Φ, even with a curl-free potential,

$$\nabla\times\mathbf J = \mu'(x)\,\nabla x\times\nabla\Phi,$$

checked by finite differences on a two-body field (C2), and zero for a single mass (C3). For GFD's law the coefficient is

$$\mu'(x) = \frac{1}{(1+x)^2} = (1-\mu)^2,$$

which is the khronon proof's **along-field kinetic coefficient**, h_∥ = (1 − μ)²/4πG (C1). In vortex terms: the constitutive flux circulates only where there is a drain, and exactly as strongly as the khronon resists being pushed along the field. In a drainless field μ = 1, μ′ = 0, and there is no circulation.

## D. Audit of the document's other claims

| Claim | Check | Finding |
|---|---|---|
| Hexagram {6/2} graph spectrum | D1 | Correct: 12 vertices, 18 edges, the stated polynomial |
| Magic numbers M(n) | D2 | Correct: 2, 8, 20, 28, 50, 82, 126, then 184, 258. The gate G(n) starting at n = 4 is the input that makes it work |
| Gm_e²/ħc = (17/13)α²¹ as a "selection theorem" | D3 | Off by 0.12% as written; 12 ppm with the one-loop factor (1 + α/2π), as in [research/g_from_topology/](../../g_from_topology/). Proof 26 states the determinant read and \|t\|² = α as premises, so this is [D], not [T] |
| Bethe–Weizsäcker residuals within −0.035 to +0.059 MeV/A | D4 | Does not reproduce with the standard form: Ca-40 +0.081, Ni-62 +0.068. Any five-coefficient fit reaches residuals of this size, so the fit does not show the coefficients are derived |
| Areal scaling recovers the surface term | D5 | The A^{−1/3} shape is right; the size is not. It fixes surface/volume ≈ 1.38 (3/2 asymptotically) against ≈ 1.10–1.13 in the data |
| A_max = 3K³ + K² = 208 | D6 | 208 is also f(4, −1)·K². A number with several readings is [E] at most |
| "Required" Einstein–aether completion | Section A | Not required: the SST is the c₁₃ = c₂ = 0 corner with c₁₄ = 2(1 − μ) |

**Worth keeping from the document:** the generator 𝓕_b, the vorticity identity, the G₁₂ spectrum and its open-problems list. Its aether formulas are correct for a general vector-tensor theory; this note shows where the SST sits among them.

## Open

- A derivation of c₁₄ = 2(1 − μ) at second order in the khronon's perturbations, beyond the local linear reading, including the anisotropic (along-field) coefficient.
- Whether a continuous b between the drained and bound regimes has a physical carrier, and which family (the document's r + br² or the repository's r(1 + r)^{m−1}) it would follow.

## Sources

- S. M. Carroll and E. A. Lim, *Phys. Rev. D* 70 (2004) 123525 (G_N and G_cosmo in Einstein–aether); B. Z. Foster and T. Jacobson, *Phys. Rev. D* 73 (2006) 064015 (PPN).
- L. Blanchet and S. Marsat, arXiv:1107.5264; T. Bonetti and E. Barausse, *Phys. Rev. D* 91 (2015) 084053; É. É. Flanagan, arXiv:2302.14846. As used in the [khronon proof](../../../proofs/sst-khronon-preferred-frame/).
- Related GFD work: [the SST khronon](../../../proofs/sst-khronon-preferred-frame/), [the tug of war](../../../proofs/constitutive-law-tug-of-war/), [the mountain scale](../../../proofs/sst-mountain-scale/), [AQUAL in GFD](../README.md).

## Run

```
python verify_aether_dictionary.py
```
