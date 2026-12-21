module

public import Mathlib.Tactic

public section

namespace AngularPort
noncomputable section

/-- One central and three lateral tile means in registered order. -/
@[ext] structure Face where
  c : ℝ
  l : ℝ
  m : ℝ
  n : ℝ

def mean (u : Face) := (3*u.c + u.l + u.m + u.n)/6

def pair (u v : Face) := (3*u.c*v.c + u.l*v.l + u.m*v.m + u.n*v.n)/6

def shift (u : Face) (d : ℝ) : Face := ⟨u.c+d, u.l+d, u.m+d, u.n+d⟩

def planar (u : Face) : Face :=
  ⟨(6*u.c+u.l+u.m+u.n)/9,
   (u.c+4*u.l+2*u.m+2*u.n)/9,
   (u.c+2*u.l+4*u.m+2*u.n)/9,
   (u.c+2*u.l+2*u.m+4*u.n)/9⟩

def port (u : Face) : Face :=
  ⟨(21*u.c+2*u.l+2*u.m+2*u.n)/27,
   (6*u.c+11*u.l+5*u.m+5*u.n)/27,
   (6*u.c+5*u.l+11*u.m+5*u.n)/27,
   (6*u.c+5*u.l+5*u.m+11*u.n)/27⟩

/-- Differences with the central tile determine every pairwise difference. -/
def sameContrast (u v : Face) : Prop :=
  u.l-u.c = v.l-v.c ∧ u.m-u.c = v.m-v.c ∧ u.n-u.c = v.n-v.c

theorem planar_defect (u : Face) :
    mean u - mean (planar u) = (3*u.c-u.l-u.m-u.n)/27 := by
  unfold mean planar
  dsimp
  ring

theorem correction (u : Face) :
    port u = shift (planar u) (mean u - mean (planar u)) := by
  rw [planar_defect]
  ext <;> dsimp [port, shift, planar] <;> ring

theorem conserved (u : Face) : mean (port u) = mean u := by
  dsimp [mean, port]
  ring

theorem contrasts (u : Face) : sameContrast (port u) (planar u) := by
  rw [correction]
  dsimp [sameContrast, shift]
  exact ⟨by ring, by ring, by ring⟩

theorem unique_output (u y : Face) (avg : mean y = mean u)
    (diff : sameContrast y (planar u)) : y = port u := by
  have h := conserved u
  obtain ⟨d₁, d₂, d₃⟩ := diff
  obtain ⟨e₁, e₂, e₃⟩ := contrasts u
  unfold mean at avg h
  ext <;> linarith

theorem reciprocal (u v : Face) : pair u (port v) = pair (port u) v := by
  dsimp [pair, port]
  ring

/-- With equal central and pooled weights, stationarity forces balance. -/
theorem pooled_balance (p q : ℝ)
    (stationary : (1-p)/2 + q/2 = 1/2) : p = q := by
  linarith

/-- Coordinates are uniform, radial and two lateral contrasts. -/
def modes (s r a b : ℝ) : Face :=
  ⟨s+r, s-r+a+b, s-r-a+b, s-r-2*b⟩

theorem reconstruct (u : Face) :
    modes (mean u) (u.c-mean u) ((u.l-u.m)/2) ((u.l+u.m-2*u.n)/6) = u := by
  ext <;> dsimp [modes, mean] <;> ring

theorem transmission (s r a b : ℝ) :
    port (modes s r a b) = modes s (5*r/9) (2*a/9) (2*b/9) := by
  ext <;> dsimp [port, modes] <;> ring

theorem orthogonal (s r a b t h d e : ℝ) :
    pair (modes s r a b) (modes t h d e) = s*t + r*h + a*d/3 + b*e := by
  dsimp [pair, modes]
  ring

def restore (u : Face) : Face :=
  modes (mean u) (9*(u.c-mean u)/5) (9*(u.l-u.m)/4) (3*(u.l+u.m-2*u.n)/4)

theorem left_inverse (u : Face) : restore (port u) = u := by
  ext <;> dsimp [restore, port, modes, mean] <;> ring

theorem right_inverse (u : Face) : port (restore u) = u := by
  ext <;> dsimp [restore, port, modes, mean] <;> ring

end
end AngularPort
#print axioms AngularPort.planar_defect
#print axioms AngularPort.correction
#print axioms AngularPort.conserved
#print axioms AngularPort.contrasts
#print axioms AngularPort.unique_output
#print axioms AngularPort.reciprocal
#print axioms AngularPort.pooled_balance
#print axioms AngularPort.reconstruct
#print axioms AngularPort.transmission
#print axioms AngularPort.orthogonal
#print axioms AngularPort.left_inverse
#print axioms AngularPort.right_inverse
