module

public import Mathlib.Analysis.SpecialFunctions.Log.Deriv
public import Mathlib.Tactic

public section

namespace FieldStiffness
open Real
noncomputable section

def cost (b : ℝ) := -b - log (1-b)
def energy (x : ℝ) := x^2/2 - x + log (1+x)

theorem work (b : ℝ) (hb : b < 1) : HasDerivAt cost (b/(1-b)) b := by
  have h : 1-b ≠ 0 := by linarith
  have d := (hasDerivAt_id' b).neg.sub (((hasDerivAt_id' b).const_sub 1).log h)
  convert d using 1
  · rfl
  field_simp
  ring

theorem eliminate (x : ℝ) (hx : 0 ≤ x) :
    x^2/2 - x*(x/(1+x)) + cost (x/(1+x)) = energy x := by
  have h : 1+x ≠ 0 := by positivity
  have hv : 1-x/(1+x) = (1+x)⁻¹ := by field_simp; ring
  unfold energy cost
  rw [hv, Real.log_inv]
  field_simp
  ring

theorem flux (x : ℝ) (hx : 0 ≤ x) :
    HasDerivAt energy (x^2/(1+x)) x := by
  have h : 1+x ≠ 0 := by positivity
  have d := (((hasDerivAt_pow 2 x).div_const 2).sub (hasDerivAt_id' x)).add
    (((hasDerivAt_id' x).const_add 1).log h)
  convert d using 1
  · rfl
  norm_num
  field_simp
  ring

theorem longitudinal (x : ℝ) (hx : 0 ≤ x) :
    HasDerivAt (fun t : ℝ => t^2/(1+t)) (x*(x+2)/(1+x)^2) x := by
  have h : 1+x ≠ 0 := by positivity
  have d := (hasDerivAt_pow 2 x).div ((hasDerivAt_id' x).const_add 1) h
  convert d using 1
  norm_num
  ring

theorem complement (x : ℝ) (hx : 0 ≤ x) :
    x/(1+x)+1/(1+x) = 1 ∧ x*(x+2)/(1+x)^2+1/(1+x)^2 = 1 := by
  have h : 1+x ≠ 0 := by positivity
  constructor <;> field_simp <;> ring

theorem remainder (x : ℝ) (hx : 0 ≤ x) :
    0 ≤ x^2-x^2/(1+x) ∧ x^2-x^2/(1+x) ≤ x^3 := by
  have h : 0 < 1+x := by positivity
  constructor <;> field_simp <;> nlinarith [pow_nonneg hx 3, pow_nonneg hx 4]

theorem dilation (t x : ℝ) (ht : 0 < t) : t^3*(x/t)^3 = x^3 := by
  field_simp

theorem circular (r g a m v : ℝ) (h : r^2*g^2 = m*(a+g)) (hv : v^2 = r*g) :
    v^4 = m*(a+g) := by
  rw [show v^4 = (v^2)^2 by ring, hv, mul_pow, h]

theorem growth (x : ℝ) (hx : 0 ≤ x) :
    x^2/4 - 1 ≤ energy x ∧ energy x ≤ x^2/2 := by
  unfold energy
  constructor
  · nlinarith [sq_nonneg (x-2), Real.log_nonneg (show 1 ≤ 1+x by linarith)]
  · linarith [Real.log_le_sub_one_of_pos (show 0 < 1+x by positivity)]

-- A regular radial solution cannot satisfy g ≤ C*r at arbitrarily small radii.
theorem centre_obstruction (k a r g C : ℝ) (hk : 0 < k)
    (hr : 0 < r) (hg : 0 ≤ g) (flux_eq : g^2 = k*r*(a+g))
    (small : C^2*r < k*a) : C*r < g := by
  have h : (C*r)^2 < g^2 := by
    nlinarith [mul_lt_mul_of_pos_right small hr,
      mul_nonneg (mul_nonneg hk.le hr.le) hg]
  by_contra! hle
  nlinarith [mul_nonneg (sub_nonneg.mpr hle) (show 0 ≤ C*r+g by linarith)]

theorem scaled_error (x ε : ℝ) (hx : 0 ≤ x) (he : 0 < ε) :
    x^2 - (ε*x)^2/(1+ε*x)/ε^2 = ε*x^3/(1+ε*x) ∧
    ε*x^3/(1+ε*x) ≤ ε*x^3 := by
  have h : 0 < 1+ε*x := by positivity
  constructor
  · field_simp
    ring
  · apply (div_le_iff₀ h).2
    nlinarith [mul_nonneg (show 0 ≤ ε*x^3 by positivity) (mul_nonneg he.le hx)]

end
end FieldStiffness
#print axioms FieldStiffness.work
#print axioms FieldStiffness.eliminate
#print axioms FieldStiffness.flux
#print axioms FieldStiffness.longitudinal
#print axioms FieldStiffness.complement
#print axioms FieldStiffness.remainder
#print axioms FieldStiffness.dilation
#print axioms FieldStiffness.circular
#print axioms FieldStiffness.growth
#print axioms FieldStiffness.centre_obstruction
#print axioms FieldStiffness.scaled_error
