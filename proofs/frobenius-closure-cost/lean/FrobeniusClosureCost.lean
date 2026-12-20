import Std

/-! Proof 36. Integer loads allow arbitrary rational shares after clearing a
common denominator. Group and slot numbers are zero based. -/
namespace FrobeniusClosureCost

set_option maxRecDepth 16384
set_option maxHeartbeats 0

def mass : List Int → Int
  | [] => 0
  | a :: xs => a + mass xs

def energy : List Int → Int
  | [] => 0
  | a :: xs => a*a + energy xs

def residual (s : Int) : List Int → Int
  | [] => 0
  | a :: xs => (28*a-s)*(28*a-s) + residual s xs

theorem expandResidual (s : Int) (xs : List Int) :
    residual s xs = 784 * energy xs - 56 * s * mass xs + (xs.length : Int)*s*s := by
  induction xs with
  | nil => simp [residual, energy, mass]
  | cons a xs ih =>
    simp only [residual, energy, mass, List.length_cons, Int.natCast_succ, ih]
    grind

theorem closure (xs : List Int) (hn : xs.length = 28) :
    784 * energy xs = 28 * mass xs * mass xs + residual (mass xs) xs := by
  have h := expandResidual (mass xs) xs
  rw [hn] at h
  grind

theorem squareNonneg (a : Int) : 0 ≤ a*a := by
  by_cases h : 0 ≤ a
  · exact Int.mul_nonneg h h
  · have hn : a ≤ 0 := by omega
    exact Int.mul_nonneg_of_nonpos_of_nonpos hn hn

theorem residualNonneg (s : Int) (xs : List Int) : 0 ≤ residual s xs := by
  induction xs with
  | nil => exact Int.le_refl 0
  | cons a xs ih =>
    show 0 ≤ (28*a-s)*(28*a-s) + residual s xs
    exact Int.add_nonneg (squareNonneg _) ih

theorem residualZero (s : Int) (xs : List Int) :
    residual s xs = 0 ↔ ∀ a ∈ xs, 28*a = s := by
  induction xs with
  | nil => simp [residual]
  | cons a xs ih =>
    have hp := residualNonneg s xs
    have hq := squareNonneg (28*a-s)
    simp only [residual, List.mem_cons]
    constructor
    · intro h b hb
      have hz : (28*a-s)*(28*a-s) = 0 := by omega
      have ha : 28*a = s := by
        rcases Int.mul_eq_zero.mp hz with h0 | h0 <;> omega
      rcases hb with rfl | hb
      · exact ha
      · exact ih.mp (by omega) b hb
    · intro h
      have ha := h a (Or.inl rfl)
      have ht := ih.mpr (fun b hb => h b (Or.inr hb))
      rw [ha, ht]
      simp

/-- At unit mass in common-denominator coordinates, E ≥ 1/28. -/
theorem sharpMinimum (xs : List Int) (hn : xs.length = 28) :
    mass xs * mass xs ≤ 28 * energy xs ∧
    (28 * energy xs = mass xs * mass xs ↔ ∀ a ∈ xs, 28*a = mass xs) := by
  have h := closure xs hn
  rw [Int.mul_assoc] at h
  have hp := residualNonneg (mass xs) xs
  rw [← residualZero]
  omega

/-- Within one row, scaled Hadamard comparisons account for the entire excess. -/
theorem rowEnergy (a b c d : Int) :
    4*(a*a+b*b+c*c+d*d) =
      (a+b+c+d)^2 + (a+b-c-d)^2 + (a-b+c-d)^2 + (a-b-c+d)^2 := by
  grind

/-- Coefficient form of Theorem 2 for arbitrary ordered pairs of columns. -/
def sign (r j : Nat) : Int :=
  if r = 0 then (if j < 2 then 1 else -1)
  else if r = 1 then (if j % 2 = 0 then 1 else -1)
  else if j = 0 ∨ j = 3 then 1 else -1

def contrast (k j : Nat) : Int :=
  if k % 7 = j / 4 then sign (k % 3) (j % 4) else 0

def centered (g j : Nat) : Int := if g = j / 4 then 6 else -1

def dot : Nat → (Nat → Int) → (Nat → Int) → Int
  | 0, _, _ => 0
  | n+1, f, g => dot n f g + f n * g n

theorem splitGram : ∀ i j : Fin 28,
    (if i = j then (196 : Int) else 0) - 7 =
    dot 7 (fun g => centered g i.val) (fun g => centered g j.val) +
    49 * dot 21 (fun k => contrast k i.val) (fun k => contrast k j.val) := by
  decide +kernel

def reflect (i : Nat) := 8*i % 63

theorem reflectionClocks : ∀ i : Fin 63,
    reflect (reflect i.val) = i.val ∧ reflect i.val % 7 = i.val % 7 ∧
    (reflect i.val + i.val) % 9 = 0 ∧ (reflect i.val = i.val ↔ i.val % 9 = 0) := by
  decide +kernel

theorem normGroups : ∀ i j : Fin 63,
    (9*i.val % 63 = 9*j.val % 63 ↔ i.val % 7 = j.val % 7) := by
  decide +kernel

theorem orbitCounts : ∀ g : Fin 7,
    ((List.finRange 63).filter (fun i => i.val % 7 == g.val && reflect i.val == i.val)).length = 1 ∧
    ((List.finRange 63).filter (fun i => i.val % 7 == g.val && decide (i.val < reflect i.val))).length = 4 := by
  decide +kernel

/-- The slot order [3,1,2,4] gives the local permutation [0,2,3,1]. -/
def route (i : Nat) : Nat :=
  4*((i/4+1)%7) + (if i%4 = 0 then 0 else 1 + i%4 % 3)

def invert (i : Nat) : Nat := 4*(i/4) + (i%4+2)%4

theorem comparisonShift : ∀ k : Fin 21, ∀ i : Fin 28,
    contrast k.val (route i.val) = contrast ((k.val+20)%21) i.val := by
  decide +kernel

def advance : Nat → Nat → Nat
  | 0, i => i
  | n+1, i => route (advance n i)

theorem permutations : ∀ i : Fin 28,
    invert (invert i.val) = i.val ∧ invert i.val < 28 ∧ route i.val < 28 ∧
    advance 21 i.val = i.val := by decide +kernel

/-- The orbits of zero and its chamber inverse cover the 28 slots. -/
theorem reach : ∀ i : Fin 28, ∃ n : Fin 21,
    advance n.val 0 = i.val ∨ advance n.val (invert 0) = i.val := by decide +kernel

theorem equalWeights {α : Type} (w : Nat → α)
    (hr : ∀ i : Nat, i < 28 → w (route i) = w i)
    (hi : ∀ i : Nat, i < 28 → w (invert i) = w i)
    (j : Fin 28) : w j.val = w 0 := by
  have carry (i : Nat) (h : i < 28) (n : Nat) :
      advance n i < 28 ∧ w (advance n i) = w i := by
    induction n with
    | zero => exact ⟨h, rfl⟩
    | succ n ih =>
      exact ⟨(permutations ⟨advance n i, ih.1⟩).2.2.1,
             (hr _ ih.1).trans ih.2⟩
  obtain ⟨n, hn⟩ := reach j
  rcases hn with h | h
  · rw [← h]
    exact (carry 0 (by decide) n.val).2
  · rw [← h]
    exact (carry (invert 0) (by decide) n.val).2.trans (hi 0 (by decide))

end FrobeniusClosureCost

#print axioms FrobeniusClosureCost.expandResidual
#print axioms FrobeniusClosureCost.closure
#print axioms FrobeniusClosureCost.squareNonneg
#print axioms FrobeniusClosureCost.residualNonneg
#print axioms FrobeniusClosureCost.residualZero
#print axioms FrobeniusClosureCost.sharpMinimum
#print axioms FrobeniusClosureCost.rowEnergy
#print axioms FrobeniusClosureCost.splitGram
#print axioms FrobeniusClosureCost.reflectionClocks
#print axioms FrobeniusClosureCost.normGroups
#print axioms FrobeniusClosureCost.orbitCounts
#print axioms FrobeniusClosureCost.comparisonShift
#print axioms FrobeniusClosureCost.permutations
#print axioms FrobeniusClosureCost.reach
#print axioms FrobeniusClosureCost.equalWeights
