module

public import Mathlib.Tactic

public section

/-! Proof 50. Scalar reductions and inequalities, after the incidence and Walsh split. -/
namespace TriforceRatio

theorem contacts : 24 + 12 + 8 = (44 : ℕ) ∧ 2*24 + 4*12 + 2*8 = (112 : ℕ) ∧
    24 + 12*6 + 8 = (104 : ℕ) ∧ 8*6 + 2*8 = (64 : ℕ) := by decide

theorem calibration (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    2*a = 4*b ↔ a^2 = 4*b^2 := by
  constructor
  · intro h
    rw [show a = 2*b by linarith]
    ring
  · intro h
    have hf : (a-2*b)*(a+2*b) = 0 := by nlinarith
    rcases mul_eq_zero.mp hf with h1 | h2 <;> linarith

/-- Subtracting two Walsh rows with the same membership bit. -/
theorem equalRows (L d x y k : ℝ) (h : L ≠ d)
    (hx : L*x = d*x+k) (hy : L*y = d*y+k) : x = y := by
  have hp : (L-d)*(x-y) = 0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp hp).resolve_left (sub_ne_zero.mpr h))

theorem firstBranch (a b c d : ℝ) :
    ¬ (0 < a*d-b*c ∧ 0 < c*b-d*a) := by
  rintro ⟨h,k⟩
  linarith

/-- A nonzero real component of a mixed Walsh coefficient suffices. -/
theorem originLaw (r z k y R : ℝ) (hy : y ≠ 0)
    (hR : R = (k-2*r)*y)
    (hY : (1+2*r)*y = 2*r*((3-k)*y+R)+z*y) :
    z = (1-2*r)^2 := by
  rw [hR] at hY
  have hz : (z-(1-2*r)^2)*y = 0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_right hy)

theorem selection (a b c : ℝ) (ha : 0 < a) (hb : 0 < b)
    (gain : 2*a = 4*b) :
    a^2*c^2 = (a^2-2*b^2)^2 ↔ (a^2 = 4*b^2 ∧ c^2 = b^2) := by
  have h := (calibration a b ha hb).mp gain
  rw [h]
  constructor
  · intro eq
    have hp : (4*b^2)*(c^2-b^2) = 0 := by linarith
    exact ⟨rfl, sub_eq_zero.mp ((mul_eq_zero.mp hp).resolve_left (by positivity))⟩
  · rintro ⟨_, hc⟩
    rw [hc]
    ring

theorem counterexample :
    (9:ℝ)*1 = (9-2*3)^2 ∧ (9:ℝ) ≠ 4*3 ∧ (4:ℝ)*4 ≠ (4-2*1)^2 := by norm_num

theorem singletonRows (r x y : ℝ) :
    -y-2*r*y = (1+2*r)*(-y) ∧
    x-2*r*y+2*r*(x+y) = (1+2*r)*x ∧
    2*r*(2*y-2*r*y+y)+(1-2*r)^2*y = (1+2*r)*y := by
  constructor
  · ring
  constructor <;> ring

theorem pathSigns (r : ℝ) (hr : 0 < r) (hu : r < 1) :
    let w := 2-r
    0 < 9-w^2 ∧ 0 < w^2-1 ∧ 0 < (w+3)*(3-w-2*r) ∧
      0 < (w-1)*(w+1+2*r) ∧ 0 < 2*(w+3) ∧ 0 < 2*(w-1) := by
  dsimp
  refine ⟨?_, ?_, mul_pos ?_ ?_, mul_pos ?_ ?_, ?_, ?_⟩
  · nlinarith
  · nlinarith
  all_goals linarith

/-- Along a two-endpoint path both substeps have the determinant of the pair. -/
theorem splitTip (a b c d : ℝ) :
    a*(b+d)-b*(a+c) = a*d-b*c ∧ (a+c)*d-(b+d)*c = a*d-b*c := by
  constructor <;> ring

end TriforceRatio
#print axioms TriforceRatio.contacts
#print axioms TriforceRatio.calibration
#print axioms TriforceRatio.equalRows
#print axioms TriforceRatio.firstBranch
#print axioms TriforceRatio.originLaw
#print axioms TriforceRatio.selection
#print axioms TriforceRatio.counterexample
#print axioms TriforceRatio.singletonRows
#print axioms TriforceRatio.pathSigns
#print axioms TriforceRatio.splitTip
