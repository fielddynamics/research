module

public import Mathlib.Tactic

public section

namespace AngularInformation

/-- The cone of the triangle with vertices (1,1,1), (0,1,0), (0,0,1). -/
theorem cone (x y z : ℝ) :
    (0 ≤ x ∧ x ≤ y ∧ x ≤ z) ↔
    ∃ a b c : ℝ, 0 ≤ a ∧ 0 ≤ b ∧ 0 ≤ c ∧ x = a ∧ y = a+b ∧ z = a+c := by
  constructor
  · rintro ⟨hx, hy, hz⟩
    exact ⟨x, y-x, z-x, hx, sub_nonneg.mpr hy, sub_nonneg.mpr hz,
      rfl, by ring, by ring⟩
  · rintro ⟨a, b, c, ha, hb, hc, rfl, rfl, rfl⟩
    exact ⟨ha, le_add_of_nonneg_right hb, le_add_of_nonneg_right hc⟩

/-- The strictly negative moment test on the smallest-coordinate region. -/
theorem moment (x y z : ℝ) (hx : 0 < x) (hy : x ≤ y) (hz : x ≤ z)
    (hs : x^2 + y^2 + z^2 = 1) : x*(x^2 - 1/2) < 0 := by
  apply mul_neg_of_pos_of_neg hx
  nlinarith [mul_nonneg (sub_nonneg.mpr hy) (show 0 ≤ y+x by linarith),
    mul_nonneg (sub_nonneg.mpr hz) (show 0 ≤ z+x by linarith)]

/-- Zero readings on the four even sign combinations. -/
def zeroWalsh (a b c d : ℝ) : Prop :=
  a + b + c + d = 0 ∧ a + b - c - d = 0 ∧
  a - b + c - d = 0 ∧ a - b - c + d = 0

theorem separate {a b c d : ℝ} (h : zeroWalsh a b c d) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 := by
  rcases h with ⟨h₀,h₁,h₂,h₃⟩
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

/-- Eight octant means after column scaling, ordered 1,x,y,z,yz,zx,xy,xyz.
    For negative-product octants use the negatives of the even sign triples. -/
theorem octants {a b c d e f g h : ℝ}
    (pos : zeroWalsh (a+h) (b+e) (c+f) (d+g))
    (neg : zeroWalsh (a-h) (e-b) (f-c) (g-d)) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 ∧ e = 0 ∧ f = 0 ∧ g = 0 ∧ h = 0 := by
  rcases separate pos with ⟨h₁,h₂,h₃,h₄⟩
  rcases separate neg with ⟨h₅,h₆,h₇,h₈⟩
  exact ⟨by linarith, by linarith, by linarith, by linarith,
         by linarith, by linarith, by linarith, by linarith⟩

/-- Residual lateral rows grouped by smallest coordinate.
    A, B, -A-B are scaled diagonal coefficients. X,Y,Z are scaled symmetric
    and U,V,W scaled alternating cubic coefficients. -/
theorem lateral {A B X Y Z U V W : ℝ}
    (hx : zeroWalsh A (2*X) (-Y-V) (-Z+W))
    (hy : zeroWalsh B (-X+U) (2*Y) (-Z-W))
    (hz : zeroWalsh (-A-B) (-X-U) (-Y+V) (2*Z)) :
    A = 0 ∧ B = 0 ∧ X = 0 ∧ Y = 0 ∧ Z = 0 ∧ U = 0 ∧ V = 0 ∧ W = 0 := by
  rcases separate hx with ⟨ha,h₁,h₂,h₃⟩
  rcases separate hy with ⟨hb,h₄,h₅,_⟩
  rcases separate hz with ⟨_,_,_,h₆⟩
  exact ⟨ha, hb, by linarith, by linarith, by linarith,
         by linarith, by linarith, by linarith⟩

/-- Zero kernel for the 16 coefficients in the two-stage moment system.
    The reduction of integrals to these rows is proved in the paper. -/
theorem kernel {a b c d e f g h A B X Y Z U V W : ℝ}
    (pos : zeroWalsh (a+h) (b+e) (c+f) (d+g))
    (neg : zeroWalsh (a-h) (e-b) (f-c) (g-d))
    (residual : a = 0 → b = 0 → c = 0 → d = 0 → e = 0 → f = 0 → g = 0 → h = 0 →
      zeroWalsh A (2*X) (-Y-V) (-Z+W) ∧
      zeroWalsh B (-X+U) (2*Y) (-Z-W) ∧
      zeroWalsh (-A-B) (-X-U) (-Y+V) (2*Z)) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 ∧ e = 0 ∧ f = 0 ∧ g = 0 ∧ h = 0 ∧
    A = 0 ∧ B = 0 ∧ X = 0 ∧ Y = 0 ∧ Z = 0 ∧ U = 0 ∧ V = 0 ∧ W = 0 := by
  rcases octants pos neg with ⟨ha,hb,hc,hd,he,hf,hg,hh⟩
  rcases residual ha hb hc hd he hf hg hh with ⟨hx,hy,hz⟩
  exact ⟨ha,hb,hc,hd,he,hf,hg,hh,lateral hx hy hz⟩

#print axioms cone
#print axioms moment
#print axioms separate
#print axioms octants
#print axioms lateral
#print axioms kernel

end AngularInformation
