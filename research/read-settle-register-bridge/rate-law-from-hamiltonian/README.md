# The settlement rate law as a capacity-weighted gradient flow

This folder holds a review and revision of the December 2026 note *The Local Settlement Rate Law from a Capacity-Constrained Hamiltonian* ([`original/rate_law_from_hamiltonian.pdf`](original/rate_law_from_hamiltonian.pdf)). The revised manuscript is [`rate_law_gradient_flow.tex`](rate_law_gradient_flow.tex).

The note is a response to the bridge's stated next step ([`../READ_SETTLE_REGISTER_BRIDGE.md`](../READ_SETTLE_REGISTER_BRIDGE.md), §9): derive the settlement law and its work potential from a conservative Hamiltonian, not from a saturation function inserted into the update.

## What it shows

- **[T]** The rate law ḃ = κ[x(1 − b) − b] of Paper I and Paper VII is overdamped gradient flow with mobility κ(1 − b) on V(b) = W(b) − xb. W is fixed uniquely by requiring this flow: W(b) = −b − ln(1 − b).
- **[T]** Equilibrium b\* = x/(1 + x) = μ, the TetA share. It is stable, with decay rate κ(1 + x), and V decreases along the flow.
- **[T]** Minimising x²/2 + V(b) over b gives exactly F(x²)/2, the AQUAL energy, and its x-derivative is the AQUAL current μ(x)x.
- **[T]** The vector law q̇ = κ[(1 − |q|)p − q] is the gradient flow of W(|q|) − p·q. Its equilibrium is p/(1 + |p|). At equilibrium the magnitude relaxes at rate κ(1 + |p|) and the direction at rate κ.

These are exact identities. The bridge already states the work potential and the vector law as premises P2 and P1 (§§3–4). What this note adds is the elimination to F with the envelope current, and the audit below.

## Premises

- **Mobility.** The overdamped velocity is proportional to the force, with mobility κ(1 − b), the remaining capacity.
- **Linear drive.** The drive enters as −xb. A drive of −x^k b gives odds x^k, so this is where k = 1 comes in: the tug-of-war premise that strengths are accelerations, equivalently flat deep-field curves.
- **The vector law** requires the further premise that it is a gradient flow of the same potential with the same mobility.

## What it does not establish

- **It does not derive the rate law from a Hamiltonian.** The reduced Hamiltonian in the original, H = ω₀(1 − b)n + p_b²(1 − b)/2m₀ − xb, does not contain W:
  - The fast-mode term is linear in b. It gives a constant force −ω₀n, which only shifts the drive.
  - The kinetic term contributes no potential when p_b → 0.
  - In overdamped dynamics the mobility is set by friction, not by the reciprocal mass, so "mobility ∝ 1/m(b)" is a premise, not a consequence of the Hamiltonian.

  So the original's Lemma 3 does not follow. Its Theorem 8 is the correct statement: W is the potential the rate law requires.
- **It does not settle the dynamics from the equilibrium.** The lattice-gas free energy b ln b + (1 − b) ln(1 − b) − b ln x has the same equilibrium x/(1 + x), with a logarithmic drive and a different flow.
- **The vector lift is not unique.** The isotropic term λ(|q|p − |p|q) vanishes on aligned states and keeps the equilibrium, but changes the path. A term along q × p does the same.
- **It does not fix κ, a₀, G, the drained/drainless distinction or the ownership sweep.**

**Status.** The local rate law of the Read–Settle–Register bridge stays open (Coles Notes §12; `CLAUDE.md` §10). The note narrows it: a microscopic derivation must supply the potential W, a dissipative channel with mobility 1 − b, and a drive linear in x, all from Field-Origin degrees of freedom such as the 104-bond Triforce graph.

## Corrections made in the revision

| Original | Revision |
|---|---|
| Title: "…from a Capacity-Constrained Hamiltonian" | "…as a Capacity-Weighted Gradient Flow" |
| Lemma 3 derives W from the diverging mass | Removed; W is fixed by the flow (the original's Thm 8, promoted) |
| Mobility "scales as the reciprocal mass" | Stated as a premise |
| Linear drive −xb not named | Named as the k = 1 premise |
| Paper I's detailed-balance law not cited | Cited as the source of the rate law |
| Vector lift "unique isotropic completion" | Equilibrium unique; flow singled out only by the gradient-flow premise |
| Single decay rate κ(1 + x) | Magnitude κ(1 + x), direction κ |
| b called "occupancy (vacancy fraction)" | b is the settled share, equal to μ (TetA) at equilibrium |
| p for both the momentum p_b and the drive; x = \|p\|/a₀ and x = \|p\| | x = g_t/a₀; units a₀ = 1 in the vector section |
| Scripts cited but not in the repository | Added below |

The `.tex` has not been compiled: there is no LaTeX installation in the environment where it was written.

## Reproduce

```bash
python -m pip install numpy sympy
python projection_algebra.py   # 20 exact checks (SymPy)
python verify_rate_law.py      # 25 numerical checks (NumPy)
```

Saved outputs: [`projection_algebra_output.txt`](projection_algebra_output.txt), [`verify_rate_law_output.txt`](verify_rate_law_output.txt).
