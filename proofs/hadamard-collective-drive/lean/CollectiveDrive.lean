module

public import Mathlib.Tactic

public section

namespace CollectiveDrive
noncomputable section

-- Coordinates here are normalized face sums, after applying U^T.
def read (a b c d : ℝ) : ℝ × ℝ × ℝ :=
  ((a+b-c-d)/2, (a-b+c-d)/2, (a-b-c+d)/2)

def sq (u : ℝ × ℝ × ℝ) := u.1^2 + u.2.1^2 + u.2.2^2

theorem reconstruct (x y z : ℝ) :
    read ((x+y+z)/2) ((x-y-z)/2) ((-x+y-z)/2) ((-x-y+z)/2) = (x,y,z) := by
  simp only [read, Prod.mk.injEq]
  exact ⟨by ring, by ring, by ring⟩

theorem energy (a b c d : ℝ) :
    sq (read a b c d) + (a+b+c+d)^2/4 = a^2+b^2+c^2+d^2 := by
  simp only [sq, read]
  ring

theorem turn (a b c d : ℝ) : sq (read a d b c) = sq (read a b c d) := by
  simp only [sq, read]
  ring

def avg (a b c d : ℝ) :=
  let t := (b+c+d)/3
  read a t t t

theorem axial (a b c d : ℝ) :
    avg a b c d = ((3*a-b-c-d)/6,(3*a-b-c-d)/6,(3*a-b-c-d)/6) := by
  simp only [avg, read, Prod.mk.injEq]
  exact ⟨by ring, by ring, by ring⟩

theorem loss (a b c d : ℝ) :
    sq (read a b c d) - sq (avg a b c d) =
      ((b-c)^2 + (c-d)^2 + (d-b)^2)/3 := by
  simp only [avg, sq, read]
  ring

theorem no_recovery : ¬ ∃ f : (ℝ × ℝ × ℝ) → ℝ,
    ∀ a b c d, f (avg a b c d) = sq (read a b c d) := by
  rintro ⟨f,h⟩
  have h₀ := h 0 0 0 0
  have h₁ := h 0 1 (-1) 0
  norm_num [avg, sq, read] at h₀ h₁
  linarith

theorem balance (x b : ℝ) (hx : 0 ≤ x) (h : b = (1-b)*x) :
    b = x/(1+x) ∧ 21-8*(1-b) = (13+21*x)/(1+x) := by
  have hp : 0 < 1+x := by positivity
  constructor
  · apply (eq_div_iff hp.ne').2
    linarith
  · apply (eq_div_iff hp.ne').2
    linarith

end
end CollectiveDrive
#print axioms CollectiveDrive.reconstruct
#print axioms CollectiveDrive.energy
#print axioms CollectiveDrive.turn
#print axioms CollectiveDrive.axial
#print axioms CollectiveDrive.loss
#print axioms CollectiveDrive.no_recovery
#print axioms CollectiveDrive.balance
