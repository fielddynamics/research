module

public import Mathlib.Analysis.SpecialFunctions.Log.Deriv
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Tactic

public section

namespace BoundVacancy
open Real
noncomputable section

def vacancy (x : ℝ) := 2/(1+√(1+4*x))
def cost (b : ℝ) := b/(1-b) + log (1-b)

theorem solution (x : ℝ) (hx : 0 ≤ x) :
    0 < vacancy x ∧ vacancy x ≤ 1 ∧ 1-vacancy x = x*(vacancy x)^2 := by
  have h : (√(1+4*x))^2 = 1+4*x := Real.sq_sqrt (by positivity)
  have hp : 0 < 1+√(1+4*x) := by positivity
  have ht : 1 ≤ √(1+4*x) := by nlinarith [Real.sqrt_nonneg (1+4*x)]
  unfold vacancy
  refine ⟨by positivity, (div_le_iff₀ hp).2 (by linarith), ?_⟩
  field_simp
  nlinarith

theorem unique (x a b : ℝ) (hx : 0 ≤ x) (ha : a < 1) (hb : b < 1)
    (ea : a = x*(1-a)^2) (eb : b = x*(1-b)^2) : a = b := by
  have hp : 0 < 1+x*(2-a-b) := by
    have : 0 < 2-a-b := by linarith
    positivity
  have h : (a-b)*(1+x*(2-a-b)) = 0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right hp.ne')

theorem comparison (x b : ℝ) (hx : 0 < x) (hb : 0 < b) (hu : b < 1)
    (eq : b = x*(1-b)^2) : b < x/(1+x) := by
  apply (lt_div_iff₀ (by positivity : 0 < 1+x)).2
  linarith [mul_pos (mul_pos hx hb) (sub_pos.mpr hu)]

theorem work (b : ℝ) (hb : b < 1) :
    HasDerivAt cost (b/(1-b)^2) b := by
  have h : 1-b ≠ 0 := by linarith
  have v := (hasDerivAt_id' b).const_sub 1
  have d := ((hasDerivAt_id' b).div v h).add (v.log h)
  convert d using 1
  · rfl
  field_simp
  ring

theorem curvature (b : ℝ) (hb : b < 1) :
    HasDerivAt (fun t : ℝ => t/(1-t)^2) ((1+b)/(1-b)^3) b := by
  have h : 1-b ≠ 0 := by linarith
  have v := ((hasDerivAt_id' b).const_sub 1).pow 2
  have d := (hasDerivAt_id' b).div v (pow_ne_zero 2 h)
  convert d using 1
  norm_num
  field_simp
  ring

theorem alternate_work (x b : ℝ) (hb : b < 1) :
    b/(1-b)-x*(1-b) = 0 ↔ b = x*(1-b)^2 := by
  rw [sub_eq_zero, div_eq_iff (by linarith : 1-b ≠ 0), mul_assoc, sq]

theorem threshold (b : ℝ) (hb : b < 1) :
    2*b/(1-b) < 1 ↔ b < 1/3 := by
  rw [div_lt_iff₀ (by linarith : 0 < 1-b)]
  constructor <;> intro h <;> linarith

theorem correction_cost (q : ℝ) :
    HasDerivAt (fun t : ℝ => t^2/2 + t^3/3) (q*(1+q)) q := by
  have d := ((hasDerivAt_pow 2 q).div_const 2).add ((hasDerivAt_pow 3 q).div_const 3)
  convert d using 1
  norm_num
  ring

theorem correction_flux (x b q : ℝ) (hb : b < 1) (eq : b = x*(1-b)^2)
    (hq : q = x*(1-b)) : x-q = x*b ∧ x-q = q^2 ∧ q-b = b^2/(1-b) := by
  have h : q*(1-b) = b := by rw [hq, mul_assoc, ← sq, ← eq]
  have hx : x-q = x*b := by rw [hq]; ring
  refine ⟨hx, ?_, ?_⟩
  · rw [hx, hq, mul_pow]
    linear_combination x * eq
  · apply (eq_div_iff (by linarith : 1-b ≠ 0)).2
    linarith

end
end BoundVacancy
#print axioms BoundVacancy.solution
#print axioms BoundVacancy.unique
#print axioms BoundVacancy.comparison
#print axioms BoundVacancy.work
#print axioms BoundVacancy.curvature
#print axioms BoundVacancy.alternate_work
#print axioms BoundVacancy.threshold
#print axioms BoundVacancy.correction_cost
#print axioms BoundVacancy.correction_flux
