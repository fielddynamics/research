# The Cyclotomic Prime Tower at K = 4

*What the coupling polynomial's TetA column does when the ladder's squaring step is iterated · Gravity Field Dynamics (GFD) · Field Dynamics Research*

`cyclotomic-polynomials` `coupling-polynomial` `primes` `Zsygmondy` `K=4` `research-note`

---

## What this note shows, and why it matters

The coupling polynomial's three values are three cyclotomic polynomials at K: f(K, +1) = Φ₃(K), f(K, 0) = Φ₄(K) and f(K, −1) = Φ₆(K), giving 21, 17 and 13 at K = 4. That is already established in the [BBP coupling-polynomial ladder proof](../../proofs/bbp-coupling-polynomial-ladder/), Theorem 1, where the ladder squares K at each level and the Field Origin column Φ₄ carries the Fermat numbers.

This note takes the same ladder and follows the **TetA column** instead, for as many levels as it goes. Three results, all **[T]** with the verification script in this folder:

1. Iterating the ladder's squaring step turns Φ₃ into an infinite product, and at K = 4 each new factor contributes at least one prime that appears at no earlier level. The column is an infinite source of distinct primes, with no exceptional level.
2. The primes it reaches are a thin slice. Base 4 gives every odd prime a unique address, and the TetA and Field Origin columns are two slices of the full set of addresses, holding 13 of the 2,261 odd primes below 20,000.
3. K = 4 is the only positive base whose level-0 value factors as D(K + D). That is one quadratic, and it is where the framework's constants enter the arithmetic.

It matters for three reasons. It states something about K = 4 that lives entirely inside number theory, with no premise about TetA, TetB or the field, so it can be checked by anyone and stands whether or not GFD's physics does. It puts an exact bound on the claim that primes "come from the Sierpiński 3-sweep", which earlier notes in this repository put more strongly than the arithmetic supports. And it gives the 17/13 ratio used in G's combination rule a vocabulary — orders of roots of unity — in place of three bare integers.

---

## 1. The frame, restated [T]

The ladder from the BBP proof, with the squaring step shown explicitly:

| Level | K | TetB, Φ₆ | Field Origin, Φ₄ | TetA, Φ₃ |
|---|---|---|---|---|
| −1 | 2 | 3 | 5 | 7 |
| 0 (the photon) | 4 | 13 | 17 | 21 |
| +1 | 16 | 241 | 257 | 273 |

Squaring the argument behaves in two ways, and the difference matters below:

- **n odd:** Φₙ(x²) = Φₙ(x) · Φ₂ₙ(x) — the index *splits*.
- **n even:** Φₙ(x²) = Φ₂ₙ(x) — the index *shifts*.

So level 0 of the TetA column splits and every level above it shifts. Checked for every n from 1 to 40.

The one-line instance at the head of the column:

$$\Phi_3(K^2) = \Phi_3(K)\,\Phi_6(K), \qquad (K^2+K+1)(K^2-K+1) = K^4+K^2+1.$$

At K = 4 this reads 21 × 13 = 273: the TetA and TetB values multiply to the TetA value one level up.

## 2. The tower [T]

Iterating the split gives a closed product,

$$\Phi_3\!\left(K^{2^k}\right) = \prod_{m=0}^{k} \Phi_{3\cdot 2^m}(K),$$

with closed form for every level above the first,

$$\Phi_{3\cdot 2^k}(K) = K^{2^k} - K^{2^{k-1}} + 1, \qquad \Phi_{3\cdot 2^k}(4) = 2^{2^{k+1}} - 2^{2^k} + 1 .$$

| Level | Factor | Value | Primes not seen at a lower level |
|---|---|---|---|
| 0 | Φ₃ | 21 | 3, 7 |
| 1 | Φ₆ | 13 | 13 |
| 2 | Φ₁₂ | 241 | 241 |
| 3 | Φ₂₄ | 65 281 | 97, 673 |
| 4 | Φ₄₈ | 4 294 901 761 | 193, 22 253 377 |
| 5 | Φ₉₆ | 2⁶⁴ − 2³² + 1 | 18 446 744 069 414 584 321 |

The last column means "new at this level", which is not the same as "primitive here": 3 divides 21 but its address is n = 1, not n = 3, as §3 sets out. 7 is the primitive prime of level 0.

**Every level contributes a new prime.** By Bang's and Zsygmondy's theorem (Bang 1886, Zsygmondy 1892), aⁿ − bⁿ has a primitive prime divisor — one whose order is exactly n — outside two exceptional cases: (a, b, n) = (2, 1, 6), and n = 2 when a + b is a power of two. Neither applies at a = 4, b = 1, since 4 + 1 = 5. So the exception set is empty at base 4 and no level has to be carved out of the statement. The script confirms a primitive prime divisor for every Φₙ(4) with n from 2 to 1000, by stripping the primes of n from Φₙ(4) and finding more than 1 left; that needs no factorisation of the large values.

Level 5 is the prime 2⁶⁴ − 2³² + 1, which is used as a field modulus in proof systems. It is a landmark on the column and nothing more: no framework claim rests on it, and it is not evidence for anything here.

## 3. What the tower does not capture [T]

A prime p divides Φₙ(4) primitively when ord_p(4) = n, so the column n = 3·2^k reaches exactly the primes whose order at base 4 has that form. Below 100 that is three primes:

| Slice | Addresses | Primes below 100 | Count |
|---|---|---|---|
| TetA column (the 3-sweep) | n = 3·2^k | 7, 13, 97 | 3 |
| Field Origin column (Fermat) | n = 2^k | 3, 5, 17 | 3 |
| Neither | other n | 11, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89 | 18 |

So 18 of the 24 odd primes below 100 are on neither column, and below 20,000 the two columns together hold 13 of 2,261 odd primes, 0.57%. A statement that these columns generate all primes does not survive the count.

What does hold is the statement the other way round. Every odd prime p has the address

$$n_p := \operatorname{ord}_p(4),$$

well defined because gcd(4, p) = 1, and p divides Φ_{n_p}(4). Checked for every odd prime below 2000. So **base 4 addresses every odd prime, each at one primitive address**, and the two columns above are two thin slices of that address set.

One caveat the script makes explicit: "one address" means one *primitive* address. A prime can also divide Φₙ(4) at an n that it divides itself — 3 divides Φ₉(4) and Φ₂₇(4), 5 divides Φ₁₀(4) and Φ₅₀(4) — so the sharp statement is that for n ≠ n_p, p divides Φₙ(4) only when p divides n. Written as "every odd prime divides exactly one cyclotomic value at base 4", the claim is false.

## 4. Where K = 4 enters [T]

The arithmetic above holds at every base. K = 4 enters at one place, the level-0 value, and it enters as a quadratic. Reading D = K − 1, which is the framework's K = D + 1:

$$\Phi_3(K) - D(K+D) = (K^2+K+1) - (K-1)(2K-1) = -K(K-4),$$

zero only at K = 0 and K = 4. Holding D at 3 instead gives (K − 4)(K + 2), with the same positive root. Either way, **K = 4 is the only positive base whose level-0 cyclotomic value factors as D(K + D)**, and at K = 4 that factorisation is 21 = 3 × 7.

This sits beside identities already in [`llms.txt`](../../llms.txt): 28 = K(K + D), 13 = KD + 1, 17 = K² + 1. The new line is 21 = D(K + D), whose ratio to 28 = K(K + D) is K/D.

The level-0 split is the same pair read one ladder level down:

$$\Phi_3(4) = \Phi_3(2)\,\Phi_6(2) = 7 \times 3 = (K+D) \times D \quad \text{at } K = 4 .$$

## 5. The limit of the tower's own evidence [T]

Above level 0 the shift rule has a consequence worth stating plainly, because it bounds what this column can be claimed to show. For k ≥ 1,

$$\Phi_{3\cdot 2^k}(4) = \Phi_{3\cdot 2^{k+1}}(2).$$

Checked to k = 6: Φ₆(4) = 13 = Φ₁₂(2), Φ₁₂(4) = 241 = Φ₂₄(2), and so on. The tower's values above level 0 are the base-2 tower re-indexed, so base 4 produces no value there that base 2 does not. Level 0 is the only rung where the two differ, because it is the only rung that splits rather than shifts — and it is exactly the rung where §4's quadratic singles out K = 4.

The defensible form of the whole result is therefore narrow: *K = 4 is the only positive base whose level-0 cyclotomic value carries the D(K + D) factorisation, and the column above it is an infinite source of distinct primes by Zsygmondy.* A claim that K = 4 generates this tower, or that the tower's primes are special to K = 4, is answered in one line by the identity above.

---

## Premises and readings

- The number theory needs no premise. Sections 1–5 are exact arithmetic.
- Naming the values 21, 17, 13 as TetA, Field Origin and TetB is the framework's reading, carried over from the BBP ladder proof. The arithmetic holds whatever the labels.
- "The 3-sweep" is a name inherited from earlier notes in this repository for the n = 3·2^k column. **The identification of the ladder's squaring step with the recursive medial subdivision of [Proof 23](../../proofs/recursive-triforce-closure/) is not proved anywhere**, here or there. Nothing in this note depends on it; where the name is used, it means the column, not the subdivision.

## What this note does not establish

- It is not a result about gravity, nuclei or the field. No physical quantity appears.
- It does not derive K = 4. That is Eq(2) of the derivation chain, 2(D + 1) = 2^D. Section 4 adds one more identity in which K = 4 is the only positive solution; it is a further single-out within that identity, not an independent derivation.
- It claims no novelty for the mathematics used. The squaring rule is standard, the address map p ↦ ord_p(4) is an elementary order argument, and Zsygmondy's theorem is from 1892. What the note adds is the placement: which column the framework's constants sit on, and what the column does and does not reach.
- The Goldilocks prime at level 5 carries no framework consequence and is not offered as evidence.
- No claim is made that primes originate in the framework, or that the framework explains the distribution of primes. Sections 3 and 5 are the reasons such a claim would fail.
- Nothing here is formalised in Lean.

## Open

- Whether the ladder's squaring step and Proof 23's medial subdivision are the same operation, or only share a name. Settling this either way would change how the column should be described.
- Whether the address map gives the 17/13 ratio of G's combination rule any content beyond notation. 17/13 = Φ₄(4)/Φ₆(4) is a restatement; a claim beyond that needs an argument from the read, and `research/g_from_topology/` marks the combination rule as proposed.

## How to reproduce

```
cd research/primes
python3 verify_prime_tower.py
```

112 exact checks, all passing; the recorded output is in [`verify_output.txt`](verify_output.txt). Requires sympy. Runs in under a minute.

## Related

- [`proofs/bbp-coupling-polynomial-ladder/`](../../proofs/bbp-coupling-polynomial-ladder/) — the ladder, the cyclotomic form of f(K, s), and the Field Origin column's Fermat numbers.
- [`llms.txt`](../../llms.txt) — the coupling polynomial, K = 4, D = 3 and the integer glossary.
- [`GFD_COLES_NOTES.md`](../../GFD_COLES_NOTES.md) §2.5 — the coupling polynomial and its identities.
