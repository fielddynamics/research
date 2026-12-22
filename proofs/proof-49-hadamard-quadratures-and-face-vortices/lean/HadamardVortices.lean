module

public import Mathlib.Tactic

public section

/-! Proof 49. Real coordinate identities for cyclic currents and the carrier addendum. -/
namespace HadamardVortices
noncomputable section

def det (a b c d : ℝ) := a*d-b*c

theorem edgeIntegral (a b c d u : ℝ) :
    det ((1-u)*a+u*c) ((1-u)*b+u*d) (c-a) (d-b) = det a b c d := by
  unfold det
  ring

theorem eyeIdentity (a b c d e f : ℝ) :
    det c d e f * a + det e f a b * c + det a b c d * e = 0 ∧
    det c d e f * b + det e f a b * d + det a b c d * f = 0 := by
  unfold det
  constructor <;> ring

theorem interiorWeights {u v w : ℝ}
    (h : (0 < u ∧ 0 < v ∧ 0 < w) ∨ (u < 0 ∧ v < 0 ∧ w < 0)) :
    0 < u/(u+v+w) ∧ 0 < v/(u+v+w) ∧ 0 < w/(u+v+w) ∧
    u/(u+v+w)+v/(u+v+w)+w/(u+v+w) = 1 := by
  have hn : u+v+w ≠ 0 := by rcases h with ⟨_,_,_⟩ | ⟨_,_,_⟩ <;> linarith
  rw [← add_div, ← add_div, div_self hn]
  rcases h with ⟨hu,hv,hw⟩ | ⟨hu,hv,hw⟩
  · exact ⟨by positivity, by positivity, by positivity, rfl⟩
  · have hs : u+v+w < 0 := by linarith
    exact ⟨div_pos_of_neg_of_neg hu hs, div_pos_of_neg_of_neg hv hs,
      div_pos_of_neg_of_neg hw hs, rfl⟩

theorem affineRotation (a b c d x y : ℝ) :
    det (a*x+b*y) (c*x+d*y) a c = -(det a b c d)*y ∧
    det (a*x+b*y) (c*x+d*y) b d = det a b c d*x := by
  unfold det
  constructor <;> ring

/-- Components (a,b),(c,d) of the even and (p,q),(r,s) of the odd field. -/
theorem equator (t a b c d p q r s : ℝ) :
    2*t*(det (a+p) (b+q) (c+r) (d+s) + det (c+r) (d+s) (a-p) (b-q)
        + det (a-p) (b-q) (c-r) (d-s) + det (c-r) (d-s) (a+p) (b+q)) =
    8*t*det p q r s := by
  unfold det
  ring

/-- The two factored minima, with 0 < a = 1/√2 < b = √(3/2). -/
theorem window {e a b : ℝ} (he : 0 < e) (ha : 0 < a) (hab : a < b) :
    (0 < (e-a)*(e-b) ∧ 0 < -(e-a)*(e+b)) ↔ e < a := by
  constructor
  · intro h
    by_contra! hh
    exact (not_lt.mpr (mul_nonpos_of_nonpos_of_nonneg
      (neg_nonpos.mpr (sub_nonneg.mpr hh)) (by linarith))) h.2
  · intro h
    exact ⟨mul_pos_of_neg_of_neg (by linarith) (by linarith),
      mul_pos (by linarith) (by linarith)⟩

/-- Fixed x,y,z order on every face. Each hypothesis on the octahedron
requires the three edge determinants to have a single strict sign. -/
def cyclic (a b c : ℝ) : Prop := (0 < a ∧ 0 < b ∧ 0 < c) ∨ (a < 0 ∧ b < 0 ∧ c < 0)

theorem sharedEdge (xy yz zx : Bool → Bool → ℝ)
    (h : ∀ x y z, cyclic (xy x y) (yz y z) (zx z x)) :
    (0 < xy true true ∧ -xy false true < 0 ∧ 0 < xy false false ∧ -xy true false < 0) ∨
    (xy true true < 0 ∧ 0 < -xy false true ∧ xy false false < 0 ∧ 0 < -xy true false) := by
  have a := h true true true
  have b := h false true true
  have c := h false false true
  have d := h true false true
  unfold cyclic at *
  rcases a with ⟨a1,a2,a3⟩ | ⟨a1,a2,a3⟩
  · left
    rcases b with ⟨b1,_,b3⟩ | ⟨_,b2,_⟩
    · rcases c with ⟨c1,_,_⟩ | ⟨_,_,c3⟩
      · rcases d with ⟨d1,_,_⟩ | ⟨_,_,d3⟩
        · exact ⟨a1, neg_neg_of_pos b1, c1, neg_neg_of_pos d1⟩
        · linarith
      · linarith
    · linarith
  · right
    rcases b with ⟨_,b2,_⟩ | ⟨b1,_,b3⟩
    · linarith
    · rcases c with ⟨_,_,c3⟩ | ⟨c1,_,_⟩
      · linarith
      · rcases d with ⟨_,_,d3⟩ | ⟨d1,_,_⟩
        · linarith
        · exact ⟨a1, neg_pos.mpr b1, c1, neg_pos.mpr d1⟩

theorem hybridBlock (g : ℝ) (hg : 0 < g) :
    (-2:ℝ)-2*1 = 2*(-2) ∧ -(-2:ℝ)-2*1-g*(-2/g) = 2*1 ∧
    -8*g+(2-4*g^2)*(-2/g) = 2*(-2/g) := by
  have hn := hg.ne'
  constructor
  · norm_num
  constructor <;> field_simp <;> ring

/-- C and B stand for the incidence operator and its transpose. -/
theorem carrierLift {V W : Type} [AddCommGroup V] [Module ℝ V]
    [AddCommGroup W] [Module ℝ W] (C : V →ₗ[ℝ] W) (B : W →ₗ[ℝ] V)
    (v : V) (s : ℝ) (h : B (C v) = (s^2) • v) :
    (-B (C v), -C (s • v)) = ((-s) • (s • v), (-s) • (C v)) := by
  rw [h, map_smul, neg_smul, neg_smul, smul_smul, sq]

end
end HadamardVortices
#print axioms HadamardVortices.edgeIntegral
#print axioms HadamardVortices.eyeIdentity
#print axioms HadamardVortices.interiorWeights
#print axioms HadamardVortices.affineRotation
#print axioms HadamardVortices.equator
#print axioms HadamardVortices.window
#print axioms HadamardVortices.sharedEdge
#print axioms HadamardVortices.hybridBlock
#print axioms HadamardVortices.carrierLift
