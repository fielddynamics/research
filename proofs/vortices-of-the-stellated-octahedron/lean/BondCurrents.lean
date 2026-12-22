module

public import Mathlib.Tactic

public section

/-! Proof 16. Write each site as two real coordinates. The matrix entry is -t. -/
namespace BondCurrents
noncomputable section

def J (t a b c d : ℝ) := 2*t*(a*d-b*c)

theorem fromHamiltonian (t a b c d : ℝ) :
    2 * ((star (⟨c,d⟩ : ℂ)) * (-(t : ℂ)) * ⟨a,b⟩).im = J t a b c d := by
  simp [J, Complex.mul_im, Complex.mul_re]
  ring

theorem reverseBond (t a b c d : ℝ) : J t c d a b = -J t a b c d := by
  unfold J
  ring

theorem conjugate (t a b c d : ℝ) : J t a (-b) c (-d) = -J t a b c d := by
  unfold J
  ring

theorem standing (t a c : ℝ) : J t a 0 c 0 = 0 := by simp [J]

/-- Real and imaginary parts of one eigenvector row, with diagonal removed. -/
theorem siteBalance {ι : Type} (s : Finset ι) (t x y : ι → ℝ) (a b k : ℝ)
    (hx : ∑ i ∈ s, t i * x i = k*a) (hy : ∑ i ∈ s, t i * y i = k*b) :
    ∑ i ∈ s, J (t i) a b (x i) (y i) = 0 := by
  calc
    _ = 2*a*(∑ i ∈ s, t i * y i) - 2*b*(∑ i ∈ s, t i * x i) := by
      rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro i _
      unfold J
      ring
    _ = 0 := by rw [hx, hy]; ring

/-- Multiplying by -i and by exp(-2πi/3) gives the respective next sites. -/
theorem quarterTurn (h a b : ℝ) : J h a b b (-a) = -2*h*(a^2+b^2) := by
  unfold J
  ring

theorem thirdTurn (t a b : ℝ) :
    J t a b ((-a + Real.sqrt 3*b)/2) ((-b - Real.sqrt 3*a)/2) =
      -Real.sqrt 3*t*(a^2+b^2) := by
  unfold J
  ring

theorem cutCurrent (E D h a b u v : ℝ)
    (lock : u+v = (E-D)*(a^2+b^2)) :
    J h a b b (-a) + (u+v) = (E-D-2*h)*(a^2+b^2) := by
  rw [quarterTurn, lock]
  ring

end
end BondCurrents
#print axioms BondCurrents.fromHamiltonian
#print axioms BondCurrents.reverseBond
#print axioms BondCurrents.conjugate
#print axioms BondCurrents.standing
#print axioms BondCurrents.siteBalance
#print axioms BondCurrents.quarterTurn
#print axioms BondCurrents.thirdTurn
#print axioms BondCurrents.cutCurrent
