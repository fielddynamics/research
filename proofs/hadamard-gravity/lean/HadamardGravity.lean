/-! # A Hadamard cycle for the gravitational coupling (Proof 35)

Lean formalisation of the finite statements of Proof 35: the return of a 21-step cycle
(Theorem 1, over any commutative monoid of amplitudes), the grade sums (Proposition),
the `𝔽₄` Walsh directions (Section 2, Lemmas 1–2), the signed masks and their slopes
(Section 3, Theorem 2), the obstruction of Section 4, and the Singer set and the
invertibility of the scan matrix (Section 5, Theorem 3). Every finite check is a kernel
`decide` proof. The field-theoretic Theorem 4 and the numerical comparison of Section 7
are outside this file; see `../LEAN_AUDIT.md`.
-/

namespace HadamardGravity

set_option maxRecDepth 16384
set_option maxHeartbeats 0

def sumF : (n : Nat) → (Fin n → Int) → Int
  | 0, _ => 0
  | n+1, f => sumF n (fun i => f i.castSucc) + f (Fin.last n)

/-! ## 1. Theorem 1: a return for every input

A basis vector carrying amplitude `c` at position `i` is the pair `(c, i)`. A step applies
`T` (multiply by `t i`) and then `C` (advance one place). This holds for amplitudes in any
commutative monoid: the hypotheses are passed explicitly. -/

/-- One step `CT` on a weighted basis vector. -/
def step {α : Type} [Mul α] (t : Nat → α) (x : α × Nat) : α × Nat := (x.1 * t (x.2 % 21), (x.2 + 1) % 21)

def iter {α : Type} [Mul α] (t : Nat → α) : Nat → α × Nat → α × Nat
  | 0, x => x
  | k+1, x => step t (iter t k x)

/-- The product of `k` consecutive factors starting at position `i`. -/
def cyc {α : Type} [Mul α] [One α] (t : Nat → α) (i : Nat) : Nat → α
  | 0 => 1
  | k+1 => cyc t i k * t ((i + k) % 21)

/-- A multiplicative map (such as `t ↦ |t|²`) sends the return amplitude to the product of
    the 21 intensities: `|det T|² = ∏ p_i`. -/
theorem intensity_of_return {α β : Type} [Mul α] [One α] [Mul β] [One β] (N : α → β)
    (hN : ∀ a b, N (a * b) = N a * N b) (h1 : N 1 = 1) (t : Nat → α) (k : Nat) :
    N (cyc t 0 k) = cyc (fun i => N (t i)) 0 k := by
  induction k with
  | zero => exact h1
  | succ k ih => simp only [cyc]; rw [hN, ih]

section Cycle
variable {α : Type} [Mul α] [One α]
  (assoc : ∀ a b c : α, a * b * c = a * (b * c))
  (comm : ∀ a b : α, a * b = b * a)
  (one_mul : ∀ a : α, 1 * a = a)
include assoc comm one_mul

theorem iter_formula (t : Nat → α) (c : α) (i k : Nat) (hi : i < 21) :
    iter t k (c, i) = (c * cyc t i k, (i + k) % 21) := by
  induction k with
  | zero =>
    simp only [iter, cyc, Nat.add_zero, Nat.mod_eq_of_lt hi]
    rw [comm, one_mul]
  | succ k ih =>
    simp only [iter, ih, step, cyc]
    refine Prod.ext ?_ ?_
    · show c * cyc t i k * t ((i + k) % 21 % 21) = c * (cyc t i k * t ((i + k) % 21))
      rw [Nat.mod_mod, assoc]
    · show ((i + k) % 21 + 1) % 21 = (i + (k + 1)) % 21
      omega

omit one_mul in
/-- Moving the first factor to the end. -/
theorem cyc_succ_left (t : Nat → α) (i k : Nat) :
    cyc t i (k+1) = t (i % 21) * cyc t (i+1) k := by
  induction k with
  | zero => simp only [cyc, Nat.add_zero]; rw [comm (1 : α)]
  | succ k ih =>
    show cyc t i (k+1) * t ((i + (k+1)) % 21) = t (i % 21) * (cyc t (i+1) k * t ((i + 1 + k) % 21))
    rw [ih, assoc]
    have : i + (k + 1) = i + 1 + k := by omega
    rw [this]

omit one_mul in
/-- The full circuit product does not depend on the starting position. -/
theorem cyc_rotate (t : Nat → α) (i : Nat) : cyc t (i+1) 21 = cyc t i 21 := by
  rw [cyc_succ_left assoc comm t i 20]
  show cyc t (i+1) 20 * t ((i + 1 + 20) % 21) = t (i % 21) * cyc t (i+1) 20
  have : (i + 1 + 20) % 21 = i % 21 := by omega
  rw [this, comm]

omit one_mul in
theorem cyc_start (t : Nat → α) (i : Nat) : cyc t i 21 = cyc t 0 21 := by
  induction i with
  | zero => rfl
  | succ i ih => rw [cyc_rotate assoc comm, ih]

/-- **Theorem 1.** After 21 steps every input returns to its own position multiplied by the
    product of all 21 amplitudes, `det T`: `(CT)²¹ = (det T) I` on the basis. -/
theorem circuit_return (t : Nat → α) (c : α) (i : Nat) (hi : i < 21) :
    iter t 21 (c, i) = (c * cyc t 0 21, i) := by
  rw [iter_formula assoc comm one_mul t c i 21 hi, cyc_start assoc comm]
  refine Prod.ext rfl ?_
  show (i + 21) % 21 = i
  omega

end Cycle

/-- The Singer middle grade `S = {1, 4, 14, 16}` and the three grades. -/
def inS (i : Nat) : Bool := i = 1 || i = 4 || i = 14 || i = 16
def grade (i : Nat) : Nat := if i = 0 then 1 else if inS i then 2 else 3

/-- **Proposition.** Shifting `S` by `0, 1, 20` selects only middle, only finest, and the first
    index with three finest indices, so `y₀ = 4γ₂`, `y₁ = 4γ₃`, `y₂₀ = γ₁ + 3γ₃`. -/
theorem grade_scans :
    (∀ s : Fin 21, inS s.val = true → grade s.val = 2) ∧
    (∀ s : Fin 21, inS s.val = true → grade ((s.val + 1) % 21) = 3) ∧
    (∀ s : Fin 21, inS s.val = true → (s.val + 20) % 21 = 0 ∨ grade ((s.val + 20) % 21) = 3) ∧
    ((1 + 20) % 21 = 0 ∧ (4 + 20) % 21 = 3 ∧ (14 + 20) % 21 = 13 ∧ (16 + 20) % 21 = 15) := by
  decide +kernel

/-- Reconstruction and the worked example, scaled by 128: uniform `1/8` gives sums
    `(1/2, 1/2, 1/2)`, grades `(1/128, 1/4, 1/8)` give `(1, 1/2, 49/128)`, and both products
    equal `8⁻²¹` (`7 + 4·2 + 16·3 = 63 = 3 · 21` halvings). -/
theorem grade_example :
    (4 * 16 = 64 ∧ 4 * 16 = 64 ∧ 16 + 3 * 16 = 64) ∧
    (4 * 32 = 128 ∧ 4 * 16 = 64 ∧ 1 + 3 * 16 = 49) ∧ (7 + 4 * 2 + 16 * 3 = 3 * 21) := by decide

theorem grade_recovery (g1 g2 g3 y0 y1 y20 : Int)
    (h0 : y0 = 4 * g2) (h1 : y1 = 4 * g3) (h20 : y20 = g1 + 3 * g3) :
    4 * g2 = y0 ∧ 4 * g3 = y1 ∧ 4 * g1 = 4 * y20 - 3 * y1 := by omega

/-! ## 2. From 64 addresses to 21 directions -/

/-- `𝔽₄ = {0, 1, ω, ω²}` encoded as `0, 1, 2, 3`; addition is bitwise exclusive or. -/
abbrev F4 := Fin 4
def fadd (a b : F4) : F4 := ⟨a.val ^^^ b.val, by have := a.isLt; have := b.isLt; revert a b; decide⟩
def fmul (a b : F4) : F4 :=
  ⟨([[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]].getD a.val []).getD b.val 0 % 4,
    Nat.mod_lt _ (by decide)⟩
/-- `Tr(a) = a + a²`. -/
def ftr (a : F4) : F4 := fadd a (fmul a a)

theorem f4_field :
    fadd 1 1 = 0 ∧ fmul 2 2 = fadd 2 1 ∧ ftr 0 = 0 ∧ ftr 1 = 0 ∧ ftr 2 = 1 ∧ ftr 3 = 1 ∧
    (∀ a b c : F4, fmul a (fadd b c) = fadd (fmul a b) (fmul a c)) ∧
    (∀ a b : F4, fmul a b = fmul b a) ∧ (∀ a b c : F4, fmul (fmul a b) c = fmul a (fmul b c)) ∧
    (∀ a : F4, a ≠ 0 → ∃ b, fmul a b = 1) := by decide +kernel

/-- Addresses `x ∈ 𝔽₄³` as `Fin 64`, digits `(x / 16, x / 4 % 4, x % 4)`. -/
abbrev X := Fin 64
def d0 (x : X) : F4 := ⟨x.val / 16, by omega⟩
def d1 (x : X) : F4 := ⟨x.val / 4 % 4, by omega⟩
def d2 (x : X) : F4 := ⟨x.val % 4, by omega⟩
def mk (a b c : F4) : X := ⟨16 * a.val + 4 * b.val + c.val, by omega⟩
def dot (v x : X) : F4 := fadd (fadd (fmul (d0 v) (d0 x)) (fmul (d1 v) (d1 x))) (fmul (d2 v) (d2 x))
def scal (a : F4) (v : X) : X := mk (fmul a (d0 v)) (fmul a (d1 v)) (fmul a (d2 v))
def vadd (v w : X) : X := mk (fadd (d0 v) (d0 w)) (fadd (d1 v) (d1 w)) (fadd (d2 v) (d2 w))

/-- `χ_v(x) = (−1)^{Tr(vᵀx)}`, and `8W` with `W_{vx} = χ_v(x)/8`. -/
def chi (v x : X) : Int := if (ftr (dot v x)).val = 0 then 1 else -1

/-! ### Characters: multiplicativity by algebra, orthogonality by counting -/

theorem digits_mk (a b c : F4) : d0 (mk a b c) = a ∧ d1 (mk a b c) = b ∧ d2 (mk a b c) = c := by
  revert a b c; decide +kernel

theorem fadd_six (A B C A' B' C' : F4) :
    fadd (fadd (fadd A A') (fadd B B')) (fadd C C') = fadd (fadd (fadd A B) C) (fadd (fadd A' B') C') := by
  revert A B C A' B' C'; decide +kernel

theorem fmul_add_left (a b x : F4) : fmul (fadd a b) x = fadd (fmul a x) (fmul b x) := by
  revert a b x; decide +kernel

/-- `vᵀx` is additive in `v`. -/
theorem dot_vadd (v w x : X) : dot (vadd v w) x = fadd (dot v x) (dot w x) := by
  unfold dot vadd
  rw [(digits_mk _ _ _).1, (digits_mk _ _ _).2.1, (digits_mk _ _ _).2.2,
    fmul_add_left, fmul_add_left, fmul_add_left, fadd_six]

theorem ftr_add (a b : F4) : ftr (fadd a b) = fadd (ftr a) (ftr b) := by revert a b; decide +kernel

def sgnF (t : F4) : Int := if t.val = 0 then 1 else -1

theorem sgnF_add_tr (a b : F4) : sgnF (ftr a) * sgnF (ftr b) = sgnF (fadd (ftr a) (ftr b)) := by
  revert a b; decide +kernel

/-- `χ_v χ_w = χ_{v+w}`. -/
theorem chi_mul (v w x : X) : chi v x * chi w x = chi (vadd v w) x := by
  have h : ∀ v x, chi v x = sgnF (ftr (dot v x)) := fun _ _ => rfl
  rw [h, h, h, sgnF_add_tr, dot_vadd, ftr_add]

/-- Each nontrivial character sums to zero. -/
theorem chi_sum (u : X) : sumF 64 (fun x => chi u x) = if u = 0 then 64 else 0 := by
  revert u; decide +kernel

theorem sumF_congr (n : Nat) (f g : Fin n → Int) (h : ∀ i, f i = g i) : sumF n f = sumF n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumF]
    rw [ih (fun i => f i.castSucc) (fun i => g i.castSucc) (fun i => h _), h]

theorem vadd_eq_zero (v w : X) : (vadd v w = 0) ↔ v = w := by revert v w; decide +kernel

/-- The characters are orthogonal with norm 8 (squared norm 64), so `W = Wᵀ = W⁻¹`. -/
theorem walsh_orthogonal (v w : X) :
    sumF 64 (fun x => chi v x * chi w x) = if v = w then 64 else 0 := by
  rw [sumF_congr 64 _ _ (chi_mul v w), chi_sum]
  by_cases h : v = w
  · subst h
    simp [(vadd_eq_zero v v).2 rfl]
  · have h2 : vadd v w ≠ 0 := fun e => h ((vadd_eq_zero v w).1 e)
    simp [h2, h]

theorem chi_symm : ∀ v x : X, chi v x = chi x v := by decide +kernel

/-- Projective points: `v ≠ 0` up to the three nonzero scalars. -/
def u192 (v x : X) : Int := sumF 3 (fun a => chi (scal ⟨a.val + 1, by omega⟩ v) x)
/-- The closed form `4·1_{vᵀx=0} − 1`. -/
def uc (v x : X) : Int := if (dot v x).val = 0 then 3 else -1

/-- **Lemma 1.** The triple sum is `4·1_{vᵀx=0} − 1`, and the turn `x ↦ ωx` acts by
    `χ_v(ωx) = χ_{ωv}(x)`. -/
theorem lemma1_triple_sums : ∀ v x : X, v.val ≠ 0 → u192 v x = uc v x := by decide +kernel

theorem lemma1_turn (v x : X) : chi v (scal 2 x) = chi (scal 2 v) x := by
  revert v x; decide +kernel

/-- Normalised representatives: the last nonzero digit is `1`. Their grades (position of that
    digit) have sizes `1, 4, 16`. -/
def isRep (v : X) : Bool :=
  (d2 v = 1) || (d2 v = 0 && d1 v = 1) || (d2 v = 0 && d1 v = 0 && d0 v = 1)
def repGrade (v : X) : Nat := if d2 v = 1 then 3 else if d1 v = 1 then 2 else 1

theorem lemma1_grades :
    sumF 64 (fun v => if isRep v then 1 else 0) = 21 ∧
    sumF 64 (fun v => if isRep v ∧ repGrade v = 1 then 1 else 0) = 1 ∧
    sumF 64 (fun v => if isRep v ∧ repGrade v = 2 then 1 else 0) = 4 ∧
    sumF 64 (fun v => if isRep v ∧ repGrade v = 3 then 1 else 0) = 16 := by decide +kernel

theorem orth_1 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 1 x * uc w x) = if (1 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_4 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 4 x * uc w x) = if (4 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_5 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 5 x * uc w x) = if (5 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_9 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 9 x * uc w x) = if (9 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_13 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 13 x * uc w x) = if (13 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_16 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 16 x * uc w x) = if (16 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_17 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 17 x * uc w x) = if (17 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_20 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 20 x * uc w x) = if (20 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_21 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 21 x * uc w x) = if (21 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_25 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 25 x * uc w x) = if (25 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_29 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 29 x * uc w x) = if (29 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_33 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 33 x * uc w x) = if (33 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_36 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 36 x * uc w x) = if (36 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_37 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 37 x * uc w x) = if (37 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_41 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 41 x * uc w x) = if (41 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_45 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 45 x * uc w x) = if (45 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_49 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 49 x * uc w x) = if (49 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_52 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 52 x * uc w x) = if (52 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_53 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 53 x * uc w x) = if (53 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_57 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 57 x * uc w x) = if (57 : X) = w then 192 else 0 := by
  revert w; decide +kernel
theorem orth_61 (w : X) : isRep w = true →
    sumF 64 (fun x => uc 61 x * uc w x) = if (61 : X) = w then 192 else 0 := by
  revert w; decide +kernel

/-- Distinct triple sums are orthogonal and each has squared norm `3 · 64 = 192`. -/
theorem lemma1_orthogonal (v w : X) : isRep v = true → isRep w = true →
    sumF 64 (fun x => uc v x * uc w x) = if v = w then 192 else 0 :=
  match v with
  | ⟨0, _⟩ => fun h => absurd h (show ¬ isRep (⟨0, by decide⟩ : X) = true by decide)
  | ⟨1, _⟩ => fun _ => orth_1 w
  | ⟨2, _⟩ => fun h => absurd h (show ¬ isRep (⟨2, by decide⟩ : X) = true by decide)
  | ⟨3, _⟩ => fun h => absurd h (show ¬ isRep (⟨3, by decide⟩ : X) = true by decide)
  | ⟨4, _⟩ => fun _ => orth_4 w
  | ⟨5, _⟩ => fun _ => orth_5 w
  | ⟨6, _⟩ => fun h => absurd h (show ¬ isRep (⟨6, by decide⟩ : X) = true by decide)
  | ⟨7, _⟩ => fun h => absurd h (show ¬ isRep (⟨7, by decide⟩ : X) = true by decide)
  | ⟨8, _⟩ => fun h => absurd h (show ¬ isRep (⟨8, by decide⟩ : X) = true by decide)
  | ⟨9, _⟩ => fun _ => orth_9 w
  | ⟨10, _⟩ => fun h => absurd h (show ¬ isRep (⟨10, by decide⟩ : X) = true by decide)
  | ⟨11, _⟩ => fun h => absurd h (show ¬ isRep (⟨11, by decide⟩ : X) = true by decide)
  | ⟨12, _⟩ => fun h => absurd h (show ¬ isRep (⟨12, by decide⟩ : X) = true by decide)
  | ⟨13, _⟩ => fun _ => orth_13 w
  | ⟨14, _⟩ => fun h => absurd h (show ¬ isRep (⟨14, by decide⟩ : X) = true by decide)
  | ⟨15, _⟩ => fun h => absurd h (show ¬ isRep (⟨15, by decide⟩ : X) = true by decide)
  | ⟨16, _⟩ => fun _ => orth_16 w
  | ⟨17, _⟩ => fun _ => orth_17 w
  | ⟨18, _⟩ => fun h => absurd h (show ¬ isRep (⟨18, by decide⟩ : X) = true by decide)
  | ⟨19, _⟩ => fun h => absurd h (show ¬ isRep (⟨19, by decide⟩ : X) = true by decide)
  | ⟨20, _⟩ => fun _ => orth_20 w
  | ⟨21, _⟩ => fun _ => orth_21 w
  | ⟨22, _⟩ => fun h => absurd h (show ¬ isRep (⟨22, by decide⟩ : X) = true by decide)
  | ⟨23, _⟩ => fun h => absurd h (show ¬ isRep (⟨23, by decide⟩ : X) = true by decide)
  | ⟨24, _⟩ => fun h => absurd h (show ¬ isRep (⟨24, by decide⟩ : X) = true by decide)
  | ⟨25, _⟩ => fun _ => orth_25 w
  | ⟨26, _⟩ => fun h => absurd h (show ¬ isRep (⟨26, by decide⟩ : X) = true by decide)
  | ⟨27, _⟩ => fun h => absurd h (show ¬ isRep (⟨27, by decide⟩ : X) = true by decide)
  | ⟨28, _⟩ => fun h => absurd h (show ¬ isRep (⟨28, by decide⟩ : X) = true by decide)
  | ⟨29, _⟩ => fun _ => orth_29 w
  | ⟨30, _⟩ => fun h => absurd h (show ¬ isRep (⟨30, by decide⟩ : X) = true by decide)
  | ⟨31, _⟩ => fun h => absurd h (show ¬ isRep (⟨31, by decide⟩ : X) = true by decide)
  | ⟨32, _⟩ => fun h => absurd h (show ¬ isRep (⟨32, by decide⟩ : X) = true by decide)
  | ⟨33, _⟩ => fun _ => orth_33 w
  | ⟨34, _⟩ => fun h => absurd h (show ¬ isRep (⟨34, by decide⟩ : X) = true by decide)
  | ⟨35, _⟩ => fun h => absurd h (show ¬ isRep (⟨35, by decide⟩ : X) = true by decide)
  | ⟨36, _⟩ => fun _ => orth_36 w
  | ⟨37, _⟩ => fun _ => orth_37 w
  | ⟨38, _⟩ => fun h => absurd h (show ¬ isRep (⟨38, by decide⟩ : X) = true by decide)
  | ⟨39, _⟩ => fun h => absurd h (show ¬ isRep (⟨39, by decide⟩ : X) = true by decide)
  | ⟨40, _⟩ => fun h => absurd h (show ¬ isRep (⟨40, by decide⟩ : X) = true by decide)
  | ⟨41, _⟩ => fun _ => orth_41 w
  | ⟨42, _⟩ => fun h => absurd h (show ¬ isRep (⟨42, by decide⟩ : X) = true by decide)
  | ⟨43, _⟩ => fun h => absurd h (show ¬ isRep (⟨43, by decide⟩ : X) = true by decide)
  | ⟨44, _⟩ => fun h => absurd h (show ¬ isRep (⟨44, by decide⟩ : X) = true by decide)
  | ⟨45, _⟩ => fun _ => orth_45 w
  | ⟨46, _⟩ => fun h => absurd h (show ¬ isRep (⟨46, by decide⟩ : X) = true by decide)
  | ⟨47, _⟩ => fun h => absurd h (show ¬ isRep (⟨47, by decide⟩ : X) = true by decide)
  | ⟨48, _⟩ => fun h => absurd h (show ¬ isRep (⟨48, by decide⟩ : X) = true by decide)
  | ⟨49, _⟩ => fun _ => orth_49 w
  | ⟨50, _⟩ => fun h => absurd h (show ¬ isRep (⟨50, by decide⟩ : X) = true by decide)
  | ⟨51, _⟩ => fun h => absurd h (show ¬ isRep (⟨51, by decide⟩ : X) = true by decide)
  | ⟨52, _⟩ => fun _ => orth_52 w
  | ⟨53, _⟩ => fun _ => orth_53 w
  | ⟨54, _⟩ => fun h => absurd h (show ¬ isRep (⟨54, by decide⟩ : X) = true by decide)
  | ⟨55, _⟩ => fun h => absurd h (show ¬ isRep (⟨55, by decide⟩ : X) = true by decide)
  | ⟨56, _⟩ => fun h => absurd h (show ¬ isRep (⟨56, by decide⟩ : X) = true by decide)
  | ⟨57, _⟩ => fun _ => orth_57 w
  | ⟨58, _⟩ => fun h => absurd h (show ¬ isRep (⟨58, by decide⟩ : X) = true by decide)
  | ⟨59, _⟩ => fun h => absurd h (show ¬ isRep (⟨59, by decide⟩ : X) = true by decide)
  | ⟨60, _⟩ => fun h => absurd h (show ¬ isRep (⟨60, by decide⟩ : X) = true by decide)
  | ⟨61, _⟩ => fun _ => orth_61 w
  | ⟨62, _⟩ => fun h => absurd h (show ¬ isRep (⟨62, by decide⟩ : X) = true by decide)
  | ⟨63, _⟩ => fun h => absurd h (show ¬ isRep (⟨63, by decide⟩ : X) = true by decide)
  | ⟨n+64, h⟩ => absurd h (by omega)

/-- **Lemma 2.** `L(a, b, c) = (ωc, a + c, b + c)`. -/
def Lmap (v : X) : X := mk (fmul 2 (d2 v)) (fadd (d0 v) (d2 v)) (fadd (d1 v) (d2 v))
def Lpow : Nat → X → X
  | 0, v => v
  | k+1, v => Lmap (Lpow k v)
def v0 : X := mk 1 0 0
/-- Same projective point. -/
def sameLine (v w : X) : Bool := (List.finRange 3).any (fun a => scal ⟨a.val + 1, by omega⟩ v == w)
def Lt (x : X) : X := mk (d1 x) (d2 x) (fadd (fmul 2 (d0 x)) (fadd (d1 x) (d2 x)))

theorem lemma2_cycle :
    -- `L³ = L² + L + ωI` and `L²¹ = ωI` on every vector
    (∀ v : X, Lpow 3 v = vadd (vadd (Lpow 2 v) (Lpow 1 v)) (scal 2 v)) ∧
    (∀ v : X, Lpow 21 v = scal 2 v) ∧
    -- the points `[Lⁱ v]`, `0 ≤ i < 21`, are distinct
    (∀ i j : Fin 21, sameLine (Lpow i.val v0) (Lpow j.val v0) = true → i = j) ∧
    -- the transpose induces the advance on characters: `χ_v(Lᵀx) = χ_{Lv}(x)`
    (∀ v x : X, chi v (Lt x) = chi (Lmap v) x) := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel⟩

/-! ## 3. The four signs and Theorem 2 -/

def H4 : Fin 4 → Fin 4 → Int := fun i j =>
  ([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]].getD i.val []).getD j.val 0
/-- `2R = 𝟙𝟙ᵀ − 2I` and `J = diag(−1, 1, 1, 1)`: `−J R J = H₄/2`. -/
def twoR : Fin 4 → Fin 4 → Int := fun i j => 1 - (if i = j then 2 else 0)
def Jd (i : Fin 4) : Int := if i = 0 then -1 else 1

theorem local_return (i j : Fin 4) : - (Jd i * twoR i j * Jd j) = H4 i j := by
  revert i j; decide +kernel

/-- The masks on the 21 directions in the Singer order: `U = 1 − 2D₂`, `E = (1 + U)/2`. -/
def Ud (i : Nat) : Int := if inS i then -1 else 1
def Ed (i : Nat) : Int := if inS i then 0 else 1

/-- Traces on `𝒱`: `tr(D₁ + sD₂ + D₃) = 1 + 4s + 16`, giving `13, 17, 21` for `U, E, I`;
    and `(CU)²¹ = I`, `(CE)²¹ = 0` by Theorem 1. -/
theorem mask_traces :
    sumF 21 (fun i => Ud i.val) = 13 ∧ sumF 21 (fun i => Ed i.val) = 17 ∧
    sumF 21 (fun i => Ud i.val * Ud i.val) = 21 ∧ sumF 21 (fun i => Ed i.val * Ed i.val) = 17 ∧
    cyc (fun i => Ud i) 0 21 = 1 ∧ cyc (fun i => Ed i) 0 21 = 0 := by decide +kernel

/-- Dual numbers `c₀ + c₁ e` with `e² = 0`, to read slopes at `e = 0`. -/
structure Dual where
  c0 : Int
  c1 : Int
deriving DecidableEq
def Dual.mul (p q : Dual) : Dual := ⟨p.c0 * q.c0, p.c0 * q.c1 + p.c1 * q.c0⟩

/-- `∏ (1 + aᵢ e)` to first order. -/
def linProd : List Int → Dual
  | [] => ⟨1, 0⟩
  | a :: l => Dual.mul ⟨1, a⟩ (linProd l)

theorem linProd_slope (l : List Int) : linProd l = ⟨1, l.foldr (· + ·) 0⟩ := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    simp only [linProd, ih, Dual.mul, List.foldr]
    congr 1 <;> omega

/-- **Theorem 2.** Multiplying every intensity by `1 + e Y_ii`: `F_E` has slope `17 𝒫` and the
    transparent `F_U(I, ·)` has slope `13`, so `𝓑 = (17/13) 𝒫`. -/
theorem theorem2_slopes :
    linProd ((List.range 21).map Ed) = ⟨1, 17⟩ ∧ linProd ((List.range 21).map Ud) = ⟨1, 13⟩ := by
  rw [linProd_slope, linProd_slope]; decide +kernel

/-- The curvature ratios `tr(Y²)/(tr Y)²`: `17/289 = 1/17` for `E`, `21/169` for `U`. -/
theorem curvature_ratios : (17 * 17 = 17 * 17 ∧ 17 * 17 = 289) ∧ (13 * 13 = 169) := by decide

/-! ## 4. An obstruction to identifying the route -/

/-- `T = UC⁻¹` gives `(CT)²¹ = CUC⁻¹`, the signs shifted by one place, which is not `I`;
    a 21-cycle is even and four reversals have positive sign. For `T = C` the step `C²`
    visits every position since `gcd(2, 21) = 1`. -/
theorem route_obstruction :
    (∃ i : Fin 21, Ud ((i.val + 20) % 21) ≠ 1) ∧ (20 % 2 = 0) ∧
    ((-1 : Int) ^ 4 = 1) ∧ (∀ j : Fin 21, ∃ k : Fin 21, (2 * k.val) % 21 = j.val) := by decide +kernel

/-! ## 5. The Singer set and Theorem 3 -/

/-- The last coordinates `cᵢ` of `Lⁱ v`; the zeros are `{0, 1, 4, 14, 16}`, and among them only
    index `0` has `b = 0`. -/
theorem singer_set :
    (∀ i : Fin 21, (d2 (Lpow i.val v0) = 0) ↔ (i.val = 0 ∨ inS i.val = true)) ∧
    (∀ i : Fin 21, d2 (Lpow i.val v0) = 0 → d1 (Lpow i.val v0) = 0 → i.val = 0) ∧
    ((List.range 21).map (fun i => (d2 (Lpow i v0)).val) =
      [0, 0, 1, 1, 0, 3, 1, 2, 2, 2, 3, 2, 2, 1, 0, 2, 0, 2, 1, 3, 1]) := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩

/-- The scan matrix `B_{ki} = 1_{i − k ∈ S}` and `A = B + I`. -/
def Bm (k i : Fin 21) : Int := if inS ((i.val + 21 - k.val) % 21) then 1 else 0
def Am (k i : Fin 21) : Int := Bm k i + (if k = i then 1 else 0)

/-- `D = S ∪ {0}` is a perfect difference set: every nonzero residue is `d − d'` exactly once,
    so `AᵀA = 4I + 𝟙𝟙ᵀ`; every row of `B` sums to 4. -/
theorem perfect_difference_set :
    (∀ r : Fin 21, r.val ≠ 0 →
      sumF 5 (fun a => sumF 5 (fun b =>
        let D : List Nat := [0, 1, 4, 14, 16]
        if a ≠ b ∧ (D.getD a.val 0 + 21 - D.getD b.val 0) % 21 = r.val then 1 else 0)) = 1) ∧
    (∀ i j : Fin 21, sumF 21 (fun k => Am k i * Am k j) = (if i = j then 4 else 0) + 1) ∧
    (∀ k : Fin 21, sumF 21 (fun i => Bm k i) = 4) := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩

def BinvTab : List (List Int) :=
  [[15288, 392, -7448, 4312, 392, 19992, 4312, 16856, -7448, -12152, -5096, -7448, 4312, -5096, -12936, -12152, 392, 19992, -12152, -5096, 19992],
  [19992, 15288, 392, -7448, 4312, 392, 19992, 4312, 16856, -7448, -12152, -5096, -7448, 4312, -5096, -12936, -12152, 392, 19992, -12152, -5096],
  [-5096, 19992, 15288, 392, -7448, 4312, 392, 19992, 4312, 16856, -7448, -12152, -5096, -7448, 4312, -5096, -12936, -12152, 392, 19992, -12152],
  [-12152, -5096, 19992, 15288, 392, -7448, 4312, 392, 19992, 4312, 16856, -7448, -12152, -5096, -7448, 4312, -5096, -12936, -12152, 392, 19992],
  [19992, -12152, -5096, 19992, 15288, 392, -7448, 4312, 392, 19992, 4312, 16856, -7448, -12152, -5096, -7448, 4312, -5096, -12936, -12152, 392],
  [392, 19992, -12152, -5096, 19992, 15288, 392, -7448, 4312, 392, 19992, 4312, 16856, -7448, -12152, -5096, -7448, 4312, -5096, -12936, -12152],
  [-12152, 392, 19992, -12152, -5096, 19992, 15288, 392, -7448, 4312, 392, 19992, 4312, 16856, -7448, -12152, -5096, -7448, 4312, -5096, -12936],
  [-12936, -12152, 392, 19992, -12152, -5096, 19992, 15288, 392, -7448, 4312, 392, 19992, 4312, 16856, -7448, -12152, -5096, -7448, 4312, -5096],
  [-5096, -12936, -12152, 392, 19992, -12152, -5096, 19992, 15288, 392, -7448, 4312, 392, 19992, 4312, 16856, -7448, -12152, -5096, -7448, 4312],
  [4312, -5096, -12936, -12152, 392, 19992, -12152, -5096, 19992, 15288, 392, -7448, 4312, 392, 19992, 4312, 16856, -7448, -12152, -5096, -7448],
  [-7448, 4312, -5096, -12936, -12152, 392, 19992, -12152, -5096, 19992, 15288, 392, -7448, 4312, 392, 19992, 4312, 16856, -7448, -12152, -5096],
  [-5096, -7448, 4312, -5096, -12936, -12152, 392, 19992, -12152, -5096, 19992, 15288, 392, -7448, 4312, 392, 19992, 4312, 16856, -7448, -12152],
  [-12152, -5096, -7448, 4312, -5096, -12936, -12152, 392, 19992, -12152, -5096, 19992, 15288, 392, -7448, 4312, 392, 19992, 4312, 16856, -7448],
  [-7448, -12152, -5096, -7448, 4312, -5096, -12936, -12152, 392, 19992, -12152, -5096, 19992, 15288, 392, -7448, 4312, 392, 19992, 4312, 16856],
  [16856, -7448, -12152, -5096, -7448, 4312, -5096, -12936, -12152, 392, 19992, -12152, -5096, 19992, 15288, 392, -7448, 4312, 392, 19992, 4312],
  [4312, 16856, -7448, -12152, -5096, -7448, 4312, -5096, -12936, -12152, 392, 19992, -12152, -5096, 19992, 15288, 392, -7448, 4312, 392, 19992],
  [19992, 4312, 16856, -7448, -12152, -5096, -7448, 4312, -5096, -12936, -12152, 392, 19992, -12152, -5096, 19992, 15288, 392, -7448, 4312, 392],
  [392, 19992, 4312, 16856, -7448, -12152, -5096, -7448, 4312, -5096, -12936, -12152, 392, 19992, -12152, -5096, 19992, 15288, 392, -7448, 4312],
  [4312, 392, 19992, 4312, 16856, -7448, -12152, -5096, -7448, 4312, -5096, -12936, -12152, 392, 19992, -12152, -5096, 19992, 15288, 392, -7448],
  [-7448, 4312, 392, 19992, 4312, 16856, -7448, -12152, -5096, -7448, 4312, -5096, -12936, -12152, 392, 19992, -12152, -5096, 19992, 15288, 392],
  [392, -7448, 4312, 392, 19992, 4312, 16856, -7448, -12152, -5096, -7448, 4312, -5096, -12936, -12152, 392, 19992, -12152, -5096, 19992, 15288]]
def Binv (i k : Fin 21) : Int := (BinvTab.getD i.val []).getD k.val 0

/-- **Theorem 3.** `B` is invertible: `B · adj B = adj B · B = 76832 I`, so the 21 sums determine
    every intensity; and `adj B · 𝟙 = (76832/4) 𝟙`, so uniform sums `4p⋆` force `pᵢ = p⋆`. -/
theorem scan_invertible :
    (∀ k l : Fin 21, sumF 21 (fun i => Bm k i * Binv i l) = if k = l then 76832 else 0) ∧
    (∀ k l : Fin 21, sumF 21 (fun i => Binv k i * Bm i l) = if k = l then 76832 else 0) ∧
    (∀ i : Fin 21, sumF 21 (fun k => Binv i k) = 19208) := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩

/-- Scaled by 8: from `pᵢ = 1/4`, setting `p₆ = 1/2`, `p₇ = 1/8` leaves shifts `0, 1, 20`
    unchanged and the product unchanged (`4 · 1 = 2 · 2`), while shift 2 (indices `3, 6, 16, 18`)
    rises from `1` to `5/4`. -/
def pEx (i : Nat) : Int := if i = 6 then 4 else if i = 7 then 1 else 2
def scan (p : Nat → Int) (k : Nat) : Int := sumF 21 (fun i => if inS ((i.val + 21 - k) % 21) then p i.val else 0)

theorem missed_change :
    scan pEx 0 = 8 ∧ scan pEx 1 = 8 ∧ scan pEx 20 = 8 ∧ scan pEx 2 = 10 ∧
    scan (fun _ => 2) 2 = 8 ∧ pEx 6 * pEx 7 = 2 * 2 := by decide +kernel

/-- First-order one-loop bookkeeping: `(1 + aδ)²/(1 + bδ) = 1 + (2a − b)δ + O(δ²)`. -/
theorem one_loop_order (a b : Int) :
    (Dual.mul (Dual.mul ⟨1, a⟩ ⟨1, a⟩) ⟨1, -b⟩) = ⟨1, 2 * a - b⟩ := by
  simp only [Dual.mul, Dual.mk.injEq]; constructor <;> omega

/-- Proof 36 uses the lift before quotienting by the three scalars. -/
theorem liftedPeriod :
    Lpow 63 v0 = v0 ∧ (∀ i : Fin 62, Lpow (i.val+1) v0 ≠ v0) := by
  decide +kernel

/-- In the projective cycle every norm bucket contains three stations.
    The scalar copies i, i+21 and i+42 have the same ninth power. -/
theorem normBuckets :
    (∀ g : Fin 7, ((List.finRange 21).filter (fun i => i.val % 7 == g.val)).length = 3) ∧
    (∀ i : Fin 21, ∀ k : Fin 3, (9 * (i.val + 21*k.val)) % 63 = 9*i.val % 63) := by
  decide +kernel

end HadamardGravity

#print axioms HadamardGravity.intensity_of_return
#print axioms HadamardGravity.iter_formula
#print axioms HadamardGravity.cyc_succ_left
#print axioms HadamardGravity.cyc_rotate
#print axioms HadamardGravity.cyc_start
#print axioms HadamardGravity.circuit_return
#print axioms HadamardGravity.grade_scans
#print axioms HadamardGravity.grade_example
#print axioms HadamardGravity.grade_recovery
#print axioms HadamardGravity.f4_field
#print axioms HadamardGravity.digits_mk
#print axioms HadamardGravity.fadd_six
#print axioms HadamardGravity.fmul_add_left
#print axioms HadamardGravity.dot_vadd
#print axioms HadamardGravity.ftr_add
#print axioms HadamardGravity.sgnF_add_tr
#print axioms HadamardGravity.chi_mul
#print axioms HadamardGravity.chi_sum
#print axioms HadamardGravity.sumF_congr
#print axioms HadamardGravity.vadd_eq_zero
#print axioms HadamardGravity.walsh_orthogonal
#print axioms HadamardGravity.chi_symm
#print axioms HadamardGravity.lemma1_triple_sums
#print axioms HadamardGravity.lemma1_turn
#print axioms HadamardGravity.lemma1_grades
#print axioms HadamardGravity.orth_1
#print axioms HadamardGravity.orth_4
#print axioms HadamardGravity.orth_5
#print axioms HadamardGravity.orth_9
#print axioms HadamardGravity.orth_13
#print axioms HadamardGravity.orth_16
#print axioms HadamardGravity.orth_17
#print axioms HadamardGravity.orth_20
#print axioms HadamardGravity.orth_21
#print axioms HadamardGravity.orth_25
#print axioms HadamardGravity.orth_29
#print axioms HadamardGravity.orth_33
#print axioms HadamardGravity.orth_36
#print axioms HadamardGravity.orth_37
#print axioms HadamardGravity.orth_41
#print axioms HadamardGravity.orth_45
#print axioms HadamardGravity.orth_49
#print axioms HadamardGravity.orth_52
#print axioms HadamardGravity.orth_53
#print axioms HadamardGravity.orth_57
#print axioms HadamardGravity.orth_61
#print axioms HadamardGravity.lemma1_orthogonal
#print axioms HadamardGravity.lemma2_cycle
#print axioms HadamardGravity.local_return
#print axioms HadamardGravity.mask_traces
#print axioms HadamardGravity.linProd_slope
#print axioms HadamardGravity.theorem2_slopes
#print axioms HadamardGravity.curvature_ratios
#print axioms HadamardGravity.route_obstruction
#print axioms HadamardGravity.singer_set
#print axioms HadamardGravity.perfect_difference_set
#print axioms HadamardGravity.scan_invertible
#print axioms HadamardGravity.missed_change
#print axioms HadamardGravity.one_loop_order

#print axioms HadamardGravity.liftedPeriod
#print axioms HadamardGravity.normBuckets
