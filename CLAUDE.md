# CLAUDE.md — Gravity Field Dynamics (GFD) research repository

Standing instructions for any Claude session working in this repository. They cover two things: **how to represent the framework correctly** and **how to write about it**. Read this file in full before summarising, reviewing, editing or writing anything about GFD.

---

## 1. Sources of truth, in order

When sources disagree, the higher one governs:

1. **`llms.txt`**: the naming rules, glossary, core equations and usage rules. Read lines 1–320 and 585–630 before your first statement about the framework.
2. **The formal proofs (`proofs/`)**: each package's `README.md` (its "What it does not do" section), `LEAN_AUDIT.md` (authoritative on Lean status) and `.tex`. The index is `proofs/README.md`.
3. **`GFD_COLES_NOTES.md`**: the condensed digest of every paper, with status tags. §12 lists open problems and known errata.
4. **The Tetrad Letters 1–3, the constitutive-law letter, and the SPARC and decoding letters** (`papers/letter-*`). Letters 1–3 are under review at *Classical and Quantum Gravity*. For Letter 2, `v2/` is current.
5. **Papers VIII–XIII and the technical manuscripts** (A/B/C, GRAM, AQUAL functional, null cone, Tully–Fisher evolution).
6. **Papers I–VII**: historical. See §7.

Do not summarise GFD from the README alone, and do not summarise it from one paper. If a claim appears only in an early paper and not in sources 1–4, treat it as superseded.

---

## 2. How to describe GFD relative to MOND

Earlier AI summaries opened with "this is basically MOND". That is a misrepresentation. Follow this order every time.

**Lead with what GFD is and what differs:**

1. **Origin of the law.** GFD derives μ(x) = x/(1+x) under stated premises: exchange symmetry between the tetrad's two roots, screening of mass-action form, and strengths that are accelerations (equivalently, flat deep-field rotation curves). MOND chose its interpolating function to fit data.
2. **Field equation.** The field equation comes from a four-term covariant action (the SST), via its quasi-static limit ∇·[μ∇Φ] = 4πGρ.
3. **Meaning of μ.** μ is a partition of the field between TetA and TetB, g = μg + μa₀. TetB's pull, μa₀, is capped at a₀. μ is not a correction factor to Newton.
4. **Where the law acts.** The **net-field rule** applies μ only to drained fields (a galaxy's NET Field). Drainless systems (the solar system, binaries, star clusters) are pure TetA: Newton and GR with the bare G. **This is where GFD and MOND part ways.** AQUAL/QUMOND applied pointwise to a star's own field leaves a tail toward a₀ that Cassini excludes. Three proofs (net-field rule, covariant time leg, khronon) show that tail is forced, and the net-field rule and mountain-scale proofs remove it.
5. **Different predictions.**
   - Cassini quadrupole: none anomalous.
   - Globular clusters Pal 14 and Pal 4: bare G.
   - Bound wide binaries: Newtonian to within (s/r_J)³, with a speed edge √(2 − 3s/r_J) set before any velocity is inspected.
   - Drive and brake read per galaxy from the decoded mass.
   - Tully–Fisher evolution with redshift [E].

**Then state the curve match once, as a clause:**

> On galaxy rotation curves, GFD's derived law gives the same algebraic curve as MOND's empirically chosen "simple" function, so the radial acceleration relation (RAR) alone does not separate them.

This sentence is true (the two agree to rounding on all 3,284 SPARC points) and must not be deleted. It must never be the headline.

**Precise facts to get right:**

- **The SPARC figure and table compare GFD with McGaugh, Lelli & Schombert's empirical fit,** g_bar/(1 − e^(−√(g_bar/a₀))). That is a different function: the curves differ by up to 0.02 dex. GFD matches its scatter (0.181 vs 0.182 dex) with no fitted function. Never call that curve "MOND".
- **The explorer and API's "MOND" curve also uses McGaugh's function,** not the simple function.
- **The a₀-free slope test,** d ln g_obs / d ln g_bar = 1/(2 − μ), compares GFD with MOND's *standard* function x/√(1+x²). GFD misses the measured slope by 0.053 against 0.102 for the standard function, and wins 200 of 200 resamplings. Simple-function MOND would score the same as GFD. Say "confirms GFD's law over MOND's standard function", never "separates GFD from MOND".
- **Credit for the simple function:** Famaey & Binney (2005). Milgrom (1983) introduced a₀ and the interpolating-function framework.
- **Two bimetric results, kept apart.** BIMOND (Milgrom's bimetric MOND) is a positive result: GFD's law fixes Milgrom's unspecified interaction function, as the Legendre dual of the AQUAL F. The Hassan–Rosen lock β = (1, 0, 16, 0, 1) is a **negative** result: it does not give μ(x). Never write that the HR lock yields μ, or that the locked theory and the SST are "two projections of one geometry". Papers VIII, IX and XII overstate this.

**Never write:**

- "GFD is MOND", "MOND with extra terms", or "MOND plus topology".
- "MOND transition scale", "MOND ring", "deep-MOND regime/term", or "MOND acceleration scale" for GFD quantities. Write "transition acceleration a₀", "the ring x = 1" and "deep field (x ≪ 1)".
- That the SPARC result is "expected" or "not new evidence" because of the curve match.
- That MOND needs a mass model to decode rotation curves. Simple-function MOND inverts to the same closed-form decoder.
- That no other interpolation function has an exact decode. The standard function's inverse is algebraic, though not rational.

---

## 3. Status grades: tag every claim

| Tag | Meaning |
|---|---|
| **[T]** | Mathematical theorem with a verification script |
| **[T+L]** | Also machine-checked in Lean 4 + Mathlib (no `sorry`; only `propext`, `Classical.choice`, `Quot.sound`) |
| **[D]** | Derived under stated physical premises |
| **[O]** | Observational comparison |
| **[E]** | Exploratory: a numerical correspondence or extension, not a derivation |

**Current grades:**

| Result | Grade |
|---|---|
| Tetrad geometry: forced frame, half-space, scheme, Hadamard, Gram, Walsh | [T+L] |
| Torsion regular representation, chiral holonomy, vortices | [T] (no Lean) |
| Constitutive law: exchange symmetry, tug of war | [T+L] within the stated premise classes |
| AQUAL energy functional, BIMOND bridge | [T+L] |
| Net-field rule, closure surface, khronon, mountain scale | [T+L] algebra; data comparisons [O]; physical premises stated |
| SST quasi-static limit, covariant time leg | [D] (scripts, no Lean) |
| Proofs 23–25 | [T+L] finite geometry; physical realisation open |
| Proof 26 | finite theorems [T+L]; G conclusion [D], conditional (§5) |
| SPARC RAR, mass decoding, Milky Way rotation | [O] |
| G = (17/13) α²¹ ħc/mₑ² (1 + α/2π) | [D]; the combination rule (21 as exponent, 17/13 as ratio) is still **proposed** |
| mₑ via a₀ = K²Gmₑ/rₑ² | [D] |
| 1/α = 137 + 1/28; H₀ relation and ±6.2% band; Tully–Fisher exponent 0.17 | [E] |
| Nuclei (Papers XI, XIII), BBP/π, I Ching, spin-½ readings, mixing angles | [E] |

**Rules for grades:**

- **Lean status:** the `LEAN_AUDIT.md` files are authoritative. Several manuscripts and READMEs still say "Lean build pending" (Proofs 23–25; Proof 26's referee review). All four passed CI on 26 Nov 2026. Do not copy the stale lines.
- **Mathematics vs physics:** a Lean build verifies the encoded mathematics, not the physical premises. Say "finite theorems machine-checked". Never say "the proof is Lean-verified" when only part is. Never say "Lean-certified physics" or "Lean-certified G".
- **Counting:** keep Python check counts separate from Lean theorem counts. Do not sum overlapping check suites, or Proof 26's 568 appendix checks into the 2,152. The proofs are compatible routes, not independent confirmations: don't count them as votes.
- **Index counts are stale for four proofs.** Exchange symmetry is 34 (index says 36), AQUAL 24 (32), khronon 32 (24), mountain scale 36 (34). Use each package's README or `verify_output.txt`.

---

## 4. Premises that must always be named

Never present any of these as proven:

- **TetB's physical participation.** That the second root carries physical content is the framework's claim. The theorems establish the mathematics: two roots, exchanged by spatial parity, indistinguishable to the metric.
- **The magnitude reading of η.** This is premise (M), |η| = I: the forced frame's single non-mathematical input. Name it whenever you cite the forced-frame, Hadamard, Gram or torsion results. "Forced" means forced given this reading.
- **The constitutive-law premises:**
  - Exchange alone does **not** fix μ.
  - Uniqueness holds within a stated class: mass-action screening, or Möbius/rational maps, or degree one.
  - The chamber swap is *read* as x → 1/x.
  - Always write "unique within ...", never "uniquely from parity alone".
- **The net-field premises:**
  - The drain criterion: "a drain belongs to a field, not to a body".
  - Coarse-graining at the Jacobi radius r_J, motivated but not derived.
  - Registration at the stagnation surface.
  - Least-energy settlement.
- **The SST reading.** "Lemma 1": the curvature term supplies y, and F supplies F − y. γ = 1 rests on this reading.
- **a₀.** a₀ is the one physical scale. Use its measured value 1.2 × 10⁻¹⁰ m/s², or compute it as K²Gmₑ/rₑ² = 1.225 × 10⁻¹⁰. State which. It is never fitted per galaxy. Papers IV, X, XII and the Tully–Fisher paper make a₀ evolve with H. That conflicts with the constant a₀ and is [E]; flag it, don't propagate it.

---

## 5. Proof 26 and G: say exactly this much

- **Proved (finite, Lean):**
  - Blind closure is impossible when the right settlement depends on the environment.
  - The complete reversible read on 64 addresses is three commuting radix-4 Walsh sweeps.
  - Under the order-3 rotation, 21 invariant directions remain, in grades 1 + 4 + 16.
  - Completed blocks drop out of the read but keep their inventory.
  - det(T†T) = |t₁|² |t₂|⁸ |t₃|³².
- **Conditional:** reaching (17/13) α²¹ ħc/mₑ² needs P3, that the source selects the inherited ratio times the determinant. The trace functional is equally symmetric, so the determinant is not forced. It also needs |t|² = α for every direction, which is underived and must not be fitted to G, and the posited long-wave source action (T11).
- **Inherited:** 17/13 = f(4,0)/f(4,−1), not derived in Proof 26. It is not a projection: Revision 3's projective-pencil reading was demoted to an optional appendix.
- **Outside Proof 26:** the loop factor 1 + α/2π.
- **Write:** "Proof 26 shows how read and settlement can produce G's form, with a conditional G conclusion".
- **Never write:** "derives G from geometry". Do not identify the 21 with time steps, oscillators or particles, and do not conflate the 21 tree readers, the 21 invariant contrasts, the 21 determinant factors and PG(2,4)'s 21 points.

**Distinct gradings that share the numbers 21/17/13:**

- the coupling polynomial f(4, s);
- Proof 23's pointing trace;
- Proof 26's abstract depth sign;
- the G-null-rotation character.

Do not conflate them. The older 17-positive/4-negative grading is disproved as pointing parity.

---

## 6. Naming rules (from `llms.txt`; the most common errors)

**Core terms:**

- **SST** names the full four-term covariant action only. The quadratic g_s = g_t²/(a₀ + g_t) is its **spherical field equation**. Never call it "the SST", "the transition relation" or "the scalar-tensor transition". (Some `.tex` files carry `\label{eq:sst}` on the quadratic; don't echo it in prose.)
- **μ_b** is the **bound law** x(1 − μ)² = μ, for nuclei. Never write μ_SST.
- **One-directional law:** x(1 − μ) = μ, a galaxy's exterior field. A galaxy is never "unbound".
- **Capacity function:** f(x) = (21x + 13)/(x + 1). It is not the field equation.
- **s vs σ.** s ∈ {+1, 0, −1} is the discrete state label (TetA, Field Origin, TetB). σ(x) = (x − 1)/(x + 1) = 2μ − 1 is continuous. σ = 0 is the ring x = 1, not the Field Origin. σ → −1 is the deep field, not TetB.
- **The deep field is NOT TetB.** Deep field means the regime x ≪ 1 in a galaxy's exterior, where TetB's *share* approaches 1. TetB is the throat interior, reached only through the Field Origin. It is not reverse time.
- **Local systems.** The force between bodies is TetA. Each body's GM may include enclosed TetB. Never apply μ to a star's own field. Never quote a local TetB fraction ("one part in 10⁸", "one part in a million").
- **Scale invariance** in GFD means compositional scale universality: the same settle–register–compose principle at every level. It is not geometric self-similarity, and not Weyl/conformal invariance.
- **Symbols:** K = 4 (faces), D = 3 (spatial dimensions), uppercase. Early papers use lowercase k, d, and some reuse K or D for other quantities.
- **Notation:** g_t is the total (observed) acceleration, g_s the source (baryonic) acceleration, x = g_t/a₀, and w = g_t(g_t − g_s)/g_s is TetB's measured strength. Drive is M_dec > M_phot (w > a₀); brake is M_dec < M_phot. The decoding letter and GFD Essentials use the reverse sign for ΔM; follow `llms.txt`.

**Geometry and frames:**

- **TetA/TetB convention.** Always state it: "TetA (outward normals (+++), ...)" or "TetA (vertices (+++), ...)". Letters 1–2 use outward normals; Paper IX, GRAM and Paper C use vertices. The pair is the same; the label is flipped. Proofs 24–25 use ± for the two solids to avoid this.
- **Three spatial legs, not four.** A tetrad has one time leg and three spatial legs. The four tetrahedral directions vᵢ are derived from them; they are not legs.
- **Keep the frame operations distinct:**
  - P (spatial parity) ≠ τ (index exchange) ≠ odd permutations of legs (sgn) ≠ total inversion PT.
  - The G-null-rotation proof uses PT for TetB on the vector block; `llms.txt` and the scheme proof use P. This is flagged **open**: do not resolve it either way.
- **Closure has three meanings:** frame closure Σvᵢ = 0; field closure (both roots active); the node's closure rule.
- **GR wording.** GR keeps one root by restricting to SO⁺(1,3). Write "keeping one root needs a condition the equations do not supply, so GR solves a smaller equation. GR is exact for TetA, not wrong." Never call it inconsistent. Do not confuse the metric-signature convention (−+++ vs +−−−) with the choice of Lorentz component.
- **Chamber coupling** is interaction connectivity through the Field Origin, not a spatial passage. TetB shares no vertex, edge or face with TetA.

---

## 7. Papers I–VII and other historical material

Papers I–VII predate the current framework. They use "Distributed Field Processing (DFP)" or "Dual Tetrad Gravity" vocabulary, lowercase k, and no status tags.

**Where they conflict with sources 1–4, the later sources govern:**

- **Paper IV** is framed as "MOND + topology" and makes a₀ depend on H.
- **Paper VI** casts GFD as Hassan–Rosen bimetric gravity with a massive graviton. The current framework is the single-metric SST.
- **Paper VII** uses "MOND acceleration scale" and "deep-MOND". It calls premise-dependent results unique. It labels TetB "the other spacetime" and puts the observer at s = −1. It claims Weyl invariance.

**What this means in practice:**

- Use their results only as restated in the Coles Notes and later letters.
- Never quote their framing as current.
- Treat the `old/`, `v2`–`v6`, `archive/` and "not needed" folders as history.
- Do not edit papers under journal review, or preserved "Original treatment" sections in `docs/`, without the author's explicit instruction. Corrections to preserved originals are logged in `docs/edition-notes/AUDIT_2026-11-28.md`.

---

## 8. Known errors: do not propagate

Each of these was found in a read of the sources. Do not repeat them; mention them if you are reviewing the relevant file.

- **AQUAL Lagrangian sign.** Supplement B of the RAR letter and the closed-form F paper write +ρΦ. The correct term is −ρΦ, as in Paper A and the AQUAL proof.
- **"The logarithm dominates at low acceleration."** The deep term ⅔y^(3/2) comes from a cancellation among all three terms.
- **Galaxy counts:** 175, 176 and 179 appear in various papers. The current test is 164 galaxies (Q ≤ 2), 3,284 points; the bundled CSV has 163 galaxy names.
- **Letter 3** cites 0.057 dex over 175 galaxies (Li et al. 2018) as "no free parameters". Li et al. fitted per-galaxy nuisance parameters.
- **Letter 1** counts "16 boundary channels". The central triangles are internal octahedron faces.
- **Torsion as "necessary carrier" (Letter 2 v1).** Coordinate torsion is frame-independent, so the claim needs frame-indexed objects. The Gram proof states the carefully scoped version.
- **Upper/lower "triangles".** The 40/24 split is symmetric/antisymmetric *combinations*. The triangle labels are basis-dependent.
- **Paper XI:**
  - prints β as {1, 0, K, 0, 1}; it should be K² = 16;
  - swaps the uniqueness counterexamples: K = 3 misses 20 and K = 5 misses 28;
  - lists heavy-nucleus "observed" binding energies above AME2020 values.
- **Paper XIII** calibrates on Zn-64 at 8.756 MeV; AME2020 gives 8.736.
- **Hassan–Rosen** do not require tetrads of opposite orientation. The Boulware–Deser ghost is a nonlinear massive-gravity effect.

---

## 9. Writing style

**Register.** Write plain, declarative sentences in British spelling, and define each term before you use it. Give exact values first (fractions, closed forms) and decimals only as glosses. Credit prior work explicitly (Milgrom, Bekenstein–Milgrom, Famaey–Binney, Blanchet–Marsat, Flanagan, Bonetti–Barausse, Hassan–Rosen, Burgers). Claim no novelty for standard results; two proofs deliberately withdrew such claims.

**Structure** for any result, page or README:

1. What it shows, with its status tag.
2. The premises.
3. "What it does not establish" / "Not claimed".
4. How to reproduce it.

Pair positive claims with the counterexample that shows a premise is needed, as the proofs do. Use a "What is established / What is not established" split for papers. The null-cone paper's scope paragraph is the model.

**Phrases to adopt:**

- "under the premises stated"; "unique within [class]"; "forced, given the magnitude reading"
- "the framework's reading; the theorems hold whatever the labels"
- "the metric sees only (det e)²"; "resolves the relative root, never which root is which"
- "keeping one root is a consistent restriction; GR solves a smaller equation"
- "the necessary carrier and, whenever nonzero, an actual one"
- "conditional"; "inherited"; "stated rather than derived"; "motivated but not derived"
- "a result about these graphs"; "at leading order in the quasi-static weak field"; "is open"
- "Our zero-parameter claim refers to μ, not to a₀"
- "a diagnostic decomposition of one field, not two substances"
- "The algebra is complete and machine-checked; the physical premises are GFD's, stated so that they can be tested."

**Phrases to avoid:**

- "This is not a coincidence"; "not pattern-matching"; "not a convention"; "This is mathematical necessity"
- "proven", "Theorem" or "EXACT" for non-theorems or results fixed by construction
- "derived, not assumed" attached to choices; "zero free parameters" while a₀, α or mₑ are inputs (say what "zero" refers to)
- "uniquely" without the class; "by topological necessity"; "the logic is inescapable"; "every link is a theorem"
- "first covariant action to ..." and other priority claims
- "dark matter is a calculation artifact"; "proves TetB/torsion is physical"; "derives D = 3"; "the field is a vortex (proved)"
- citation counts or coincidence probabilities as evidence
- closing slogans ("One equation. Two scales. Zero free parameters."); upper-case emphasis ("IS", "DOES")

**Plain-language picture.** For general readers, use the picture in `llms.txt`:

- The galaxy is a vortex; stars are leaves on the surface; TetB is the drain.
- The drain can be quiet, drive or brake.
- The solar system is a pebble in the stream.

Label it as the framework's reading. The vortex equations and the decode identity are exact; the identification TetB = drain is interpretation.

---

## 10. Open problems: state them as openly as the results

- **Geometry to dynamics:** the local rate law of the Read–Settle–Register bridge; which physical lattice and depth are selected.
- **Net-field rule:**
  - a marker of a drained field that does not use its rotation curve;
  - why r_J is selected;
  - time-dependent ownership;
  - relativistic composition of drained fields.
- **SST:**
  - metric equations beyond weak-field and quasi-static order;
  - the fourth (electromagnetic) term, which implies α varying with Φ, |k_α| = 2, against laboratory bounds of 10⁻⁶–10⁻⁷;
  - strong fields; cosmological perturbations.
- **Cosmology:**
  - no full CMB spectrum;
  - the ±6.2% H₀ band does not discriminate Planck from SH0ES;
  - clusters and the Bullet Cluster are qualitative only.
- **Constants:** the combination rule for G is proposed; Proof 26's P3, |t|² = α and the source action are premises.
- **Bimetric:** no action supplying Ω = x from the two chambers. The Hassan–Rosen lock fails to give μ.
- **Peer review:** the papers are preprints; Letters 1–3 are under review.

---

## 11. Before you finish any change

- Recompute any number you write.
- If you touch a proof package, rerun its `verify_*.py`.
- Never remove a stated premise, an open problem, or the curve-match clause in §2.
- Keep `llms.txt`, the README, the Coles Notes and `docs/` consistent with each other. Log documentation corrections in the audit file.
