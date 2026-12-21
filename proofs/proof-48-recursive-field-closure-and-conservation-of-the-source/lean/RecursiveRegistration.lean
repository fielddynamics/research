module

public import Mathlib.Analysis.SpecialFunctions.Log.Deriv
public import Mathlib.Tactic

public section

namespace RecursiveRegistration
noncomputable section

def density (t : ℝ) : ℝ := t^2/2 - t + Real.log (1+t)

theorem radialLaw (t : ℝ) (ht : 0 ≤ t) :
    HasDerivAt density (t * (t/(1+t))) t := by
  have hs : 0 < 1+t := by linarith
  have d := (((hasDerivAt_pow 2 t).div_const 2).sub (hasDerivAt_id' t)).add
    (((hasDerivAt_id' t).const_add 1).log hs.ne')
  convert d using 1
  · rfl
  norm_num
  field_simp
  ring

theorem growth (t : ℝ) (ht : 0 ≤ t) :
    t^2/4 - 1 ≤ density t ∧ density t ≤ t^2/2 := by
  unfold density
  have h := Real.log_nonneg (show 1 ≤ 1+t by linarith)
  have h' := Real.log_le_sub_one_of_pos (show 0 < 1+t by linarith)
  constructor
  · nlinarith [sq_nonneg (t-2)]
  · linarith

theorem strictResponse (s t : ℝ) (hs : 0 ≤ s) (hst : s < t) :
    s * (s/(1+s)) < t * (t/(1+t)) := by
  have ht : 0 < t := by linarith
  rw [← mul_div_assoc, ← mul_div_assoc]
  apply (div_lt_div_iff₀ (by positivity : 0 < 1+s) (by positivity : 0 < 1+t)).2
  have h : 0 < (t-s) * (t+s+s*t) := mul_pos (sub_pos.mpr hst) (by positivity)
  linarith

variable {X H J : Type*}

/-- Characterization by all real lower bounds of an admissible cost. -/
def Value (ok : X → Prop) (E : X → ℝ) (m : ℝ) : Prop :=
  ∀ b : ℝ, b ≤ m ↔ ∀ x, ok x → b ≤ E x

theorem minimumValue {ok : X → Prop} {E : X → ℝ} {x : X}
    (hx : ok x) (hmin : ∀ y, ok y → E x ≤ E y) : Value ok E (E x) := by
  intro b
  exact ⟨fun hb y hy => hb.trans (hmin y hy), fun hb => hb x hx⟩

theorem valueUnique {ok : X → Prop} {E : X → ℝ} {a b : ℝ}
    (ha : Value ok E a) (hb : Value ok E b) : a = b :=
  le_antisymm ((hb a).2 ((ha a).1 le_rfl)) ((ha b).2 ((hb b).1 le_rfl))

/-- Restriction gives the lower bound. Gluing local minimizers attains each cost. -/
theorem glue {ok : X → Prop} {legal : H → Prop} {E : X → ℝ} {W : H → ℝ}
    (restrictField : ∀ x, ok x → ∃ h, legal h ∧ W h ≤ E x)
    (assemble : ∀ h, legal h → ∃ x, ok x ∧ E x = W h)
    {m : ℝ} (hm : Value ok E m) : Value legal W m := by
  intro b
  rw [hm b]
  constructor
  · intro lower h hh
    obtain ⟨x, hx, eq⟩ := assemble h hh
    exact eq ▸ lower x hx
  · intro lower x hx
    obtain ⟨h, hh, bound⟩ := restrictField x hx
    exact (lower h hh).trans bound

/-- Only compatible pairs occur. Empty fibers do not enter the outer minimizations. -/
theorem orderIndependent (C : H → J → Prop) (E : H → J → ℝ)
    (L : H → ℝ) (R : J → ℝ)
    (hL : ∀ h, (∃ j, C h j) → Value (C h) (E h) (L h))
    (hR : ∀ j, (∃ h, C h j) → Value (fun h => C h j) (fun h => E h j) (R j))
    {a b : ℝ} (ha : Value (fun h => ∃ j, C h j) L a)
    (hb : Value (fun j => ∃ h, C h j) R b) : a = b := by
  apply le_antisymm
  · apply (hb a).2
    intro j hj
    apply (hR j hj a).2
    intro h hc
    have hh : ∃ z, C h z := ⟨j, hc⟩
    exact (hL h hh a).1 ((ha a).1 le_rfl h hh) j hc
  · apply (ha b).2
    intro h hh
    apply (hL h hh b).2
    intro j hc
    have hj : ∃ z, C z j := ⟨h, hc⟩
    exact (hR j hj b).1 ((hb b).1 le_rfl j hj) h hc

theorem shift {ok : X → Prop} {legal : H → Prop} {E : X → ℝ} {W : H → ℝ}
    (c mass : ℝ)
    (forward : ∀ x, ok x → ∃ y, legal y ∧ W y = E x + c * mass)
    (backward : ∀ y, legal y → ∃ x, ok x ∧ W y = E x + c * mass)
    {a b : ℝ} (ha : Value ok E a) (hb : Value legal W b) :
    b - a = c * mass := by
  have low : a + c * mass ≤ b := by
    apply (hb _).2
    intro y hy
    obtain ⟨x, hx, eq⟩ := backward y hy
    rw [eq]
    exact add_le_add_left ((ha _).1 le_rfl x hx) _
  have high : b - c * mass ≤ a := by
    apply (ha _).2
    intro x hx
    obtain ⟨y, hy, eq⟩ := forward x hx
    linarith [(hb b).1 le_rfl y hy]
  linarith

theorem addCharges (a a' b b' c m n : ℝ)
    (hA : a'-a = c*m) (hB : b'-b = c*n) :
    (a'+b')-(a+b) = c*(m+n) := by linarith

end
end RecursiveRegistration
#print axioms RecursiveRegistration.radialLaw
#print axioms RecursiveRegistration.growth
#print axioms RecursiveRegistration.strictResponse
#print axioms RecursiveRegistration.minimumValue
#print axioms RecursiveRegistration.valueUnique
#print axioms RecursiveRegistration.glue
#print axioms RecursiveRegistration.orderIndependent
#print axioms RecursiveRegistration.shift
#print axioms RecursiveRegistration.addCharges
