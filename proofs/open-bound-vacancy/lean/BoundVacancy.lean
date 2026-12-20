module

public import Mathlib.Analysis.SpecialFunctions.Log.Deriv
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Analysis.SpecificLimits.Normed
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

theorem select_work (x b h : ℝ) (hb : b < 1) (eq : b = x*(1-b)^2)
    (flux : x-h = x*b) : h = b/(1-b) := by
  apply (eq_div_iff (by linarith : 1-b ≠ 0)).2
  have he : h = x*(1-b) := by linarith
  rw [he, mul_assoc, ← sq, ← eq]

theorem ratio (q : ℝ) (hq : 0 < q) :
    (q*(1+q)-q/(1+q))/q^2 = 2-q/(1+q) := by
  field_simp
  ring

open Filter Topology
def err (q t : ℝ) := (t-1/(1+q))/(1+q*t)
def recover (q e : ℝ) := (1/(1+q)+e)/(1-q*e)

theorem error_step (q t : ℝ) (hq : 0 ≤ q) (ht : 0 ≤ t) :
    err q (1/(1+q*(1+q)*t)) = (-q/(1+q))*err q t := by
  unfold err
  field_simp
  ring

theorem recover_error (q t : ℝ) (hq : 0 ≤ q) (ht : 0 ≤ t) :
    recover q (err q t) = t := by
  have h : 1-q*err q t = (1+q/(1+q))/(1+q*t) := by
    unfold err
    field_simp
    ring
  unfold recover
  rw [h]
  unfold err
  field_simp
  ring

-- q ranges over all nonnegative odds. The corresponding drive is q*(1+q).
theorem global_limit (q : ℝ) (hq : 0 ≤ q) (t : ℕ → ℝ) (ht : 0 ≤ t 0)
    (step : ∀ n, t (n+1) = 1/(1+q*(1+q)*t n)) :
    Tendsto t atTop (𝓝 (1/(1+q))) := by
  have pos : ∀ n, 0 ≤ t n := by
    intro n
    induction n with
    | zero => exact ht
    | succ n ih => rw [step]; positivity
  have formula : ∀ n, err q (t n) = (-q/(1+q))^n*err q (t 0) := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      rw [step, error_step q (t n) hq (pos n), ih, pow_succ]
      ring
  have bound : |-q/(1+q)| < 1 := by
    rw [abs_div, abs_neg, abs_of_nonneg hq, abs_of_pos (by positivity : 0 < 1+q)]
    exact (div_lt_one (by positivity : 0 < 1+q)).2 (by linarith)
  have lim : Tendsto (fun n => err q (t n)) atTop (𝓝 0) := by
    rw [show (fun n => err q (t n)) = (fun n => (-q/(1+q))^n * err q (t 0)) from funext formula]
    simpa using (tendsto_pow_atTop_nhds_zero_of_abs_lt_one bound).mul_const (err q (t 0))
  have hrec : ContinuousAt (recover q) 0 := by
    unfold recover
    fun_prop (disch := norm_num)
  have eq : (recover q) ∘ (fun n => err q (t n)) = t :=
    funext (fun n => recover_error q (t n) hq (pos n))
  have result := hrec.tendsto.comp lim
  rw [eq] at result
  simpa [recover] using result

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
#print axioms BoundVacancy.select_work
#print axioms BoundVacancy.ratio
#print axioms BoundVacancy.error_step
#print axioms BoundVacancy.recover_error
#print axioms BoundVacancy.global_limit
