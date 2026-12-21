module
public import Mathlib.Analysis.SpecificLimits.Normed
public import Mathlib.Tactic

public section
namespace DualChamber
noncomputable section

-- Four coordinates in central-first order.
structure Tile where
  c : ℝ
  p : ℝ
  q : ℝ
  r : ℝ

def mean (u : Tile) := (3*u.c + u.p + u.q + u.r)/6
def pair (u v : Tile) := (3*u.c*v.c + u.p*v.p + u.q*v.q + u.r*v.r)/6
def centered (u : Tile) : Tile :=
  ⟨u.c - mean u, u.p - mean u, u.q - mean u, u.r - mean u⟩
def port (u : Tile) : Tile :=
  ⟨(21*u.c+2*u.p+2*u.q+2*u.r)/27,
   (6*u.c+11*u.p+5*u.q+5*u.r)/27, (6*u.c+5*u.p+11*u.q+5*u.r)/27,
   (6*u.c+5*u.p+5*u.q+11*u.r)/27⟩
def serial (u v : Tile) := pair v (port u)
def variance (u : Tile) := pair (centered u) (centered u)

theorem split_serial (u v : Tile) :
    serial u v = mean u * mean v + serial (centered u) (centered v) := by
  simp only [serial, pair, port, centered, mean]
  ring

theorem uniform_serial (s t : ℝ) :
    serial ⟨s,s,s,s⟩ ⟨t,t,t,t⟩ = s*t := by
  simp only [serial, pair, port]
  ring

theorem sharp_bounds (u : Tile) :
    2/9*variance u ≤ serial u u - (mean u)^2 ∧
    serial u u - (mean u)^2 ≤ 5/9*variance u := by
  constructor
  · have h : serial u u - (mean u)^2 - 2/9*variance u = (u.c-mean u)^2/3 := by
      simp only [serial, pair, port, variance, centered, mean]
      ring
    exact sub_nonneg.mp (h.symm ▸ (by positivity : 0 ≤ (u.c-mean u)^2/3))
  · have h : 5/9*variance u - (serial u u - (mean u)^2) =
        ((u.p-u.q)^2 + (u.p-u.r)^2 + (u.q-u.r)^2)/54 := by
      simp only [serial, pair, port, variance, centered, mean]
      ring
    apply sub_nonneg.mp
    rw [h]
    positivity

theorem example_nonuniform :
    let u : Tile := ⟨3/4,1/4,1/4,1/4⟩
    mean u = 1/2 ∧ serial u u = 41/144 := by
  norm_num [mean, serial, pair, port]

theorem balance (x v : ℝ) (hx : 0 ≤ x) (hv : 0 ≤ v) :
    v = 1/(1+x*v) ↔ 1-v = x*serial ⟨v,v,v,v⟩ ⟨v,v,v,v⟩ := by
  rw [uniform_serial, eq_div_iff (by positivity : 1+x*v ≠ 0)]
  constructor <;> intro h <;> linarith

-- The scalar error coordinate and its inversion follow Proof 44, section 7.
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

def drive (q : ℝ) := q*(1+q)
def f (q t : ℝ) := 1/(1+drive q*t)
def orbit (q t : ℝ) : ℕ → ℝ
  | 0 => t
  | n+1 => f q (orbit q t n)

theorem orbit_pos (q t : ℝ) (hq : 0 ≤ q) (ht : 0 ≤ t) (n : ℕ) :
    0 ≤ orbit q t n := by
  induction n with
  | zero => exact ht
  | succ n ih =>
    rw [orbit]
    unfold f drive
    positivity

theorem decreasing (q a b : ℝ) (hq : 0 ≤ q) (ha : 0 ≤ a) (h : a ≤ b) :
    f q b ≤ f q a := by
  unfold f drive
  exact one_div_le_one_div_of_le (by positivity) (by gcongr)

-- I indexes all sites in both chambers. Enclosure is the interval property of
-- every row-stochastic average, including the off-diagonal two-chamber block.
variable {I : Type*}

def Encloses (P : (I → ℝ) → I → ℝ) : Prop :=
  ∀ (z : I → ℝ) (l h : ℝ), (∀ i, l ≤ z i ∧ z i ≤ h) → ∀ i, l ≤ P z i ∧ P z i ≤ h

theorem chamber_limit (q B : ℝ) (hq : 0 ≤ q) (hB : 0 ≤ B)
    (P : (I → ℝ) → I → ℝ) (hP : Encloses P) (z : ℕ → I → ℝ)
    (h0 : ∀ i, 0 ≤ z 0 i ∧ z 0 i ≤ B)
    (step : ∀ n i, z (n+1) i = f q (P (z n) i)) (i : I) :
    Tendsto (fun n => z n i) atTop (𝓝 (1/(1+q))) := by
  have trap : ∀ n j, min (orbit q 0 n) (orbit q B n) ≤ z n j ∧
      z n j ≤ max (orbit q 0 n) (orbit q B n) := by
    intro n
    induction n with
    | zero => simpa [orbit, min_eq_left hB, max_eq_right hB] using h0
    | succ n ih =>
      intro j
      obtain ⟨lo, hi⟩ := hP _ _ _ ih j
      have low := orbit_pos q 0 hq le_rfl n
      have high := orbit_pos q B hq hB n
      rw [step, orbit, orbit]
      rcases le_total (orbit q 0 n) (orbit q B n) with h | h
      · rw [min_eq_left h] at lo
        rw [max_eq_right h] at hi
        exact ⟨min_le_of_right_le (decreasing _ _ _ hq (low.trans lo) hi),
          le_max_of_le_left (decreasing _ _ _ hq low lo)⟩
      · rw [min_eq_right h] at lo
        rw [max_eq_left h] at hi
        exact ⟨min_le_of_left_le (decreasing _ _ _ hq (high.trans lo) hi),
          le_max_of_le_right (decreasing _ _ _ hq high lo)⟩
  have lim0 := global_limit q hq (orbit q 0) le_rfl (fun _ => rfl)
  have limB := global_limit q hq (orbit q B) hB (fun _ => rfl)
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le _ _ (fun n => (trap n i).1)
    (fun n => (trap n i).2)
  · simpa using lim0.min limB
  · simpa using lim0.max limB

/-- A stochastic matrix, including the block exchange of the two chambers,
    has the interval property used in the convergence theorem. -/
theorem stochastic_encloses [Fintype I] (K : I → I → ℝ) (pos : ∀ i j, 0 ≤ K i j)
    (rows : ∀ i, ∑ j, K i j = 1) :
    Encloses (fun z i => ∑ j, K i j * z j) := by
  intro z l h bound i
  constructor
  · calc
      l = ∑ j, K i j * l := by rw [← Finset.sum_mul, rows, one_mul]
      _ ≤ ∑ j, K i j * z j :=
        Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (bound j).1 (pos i j)
  · calc
      ∑ j, K i j * z j ≤ ∑ j, K i j * h :=
        Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (bound j).2 (pos i j)
      _ = h := by rw [← Finset.sum_mul, rows, one_mul]

/-- The serial read remains continuous as both tiles approach a common vacancy. -/
theorem serial_limit (u v : ℕ → Tile) (s : ℝ)
    (hu : ∀ g ∈ [Tile.c, Tile.p, Tile.q, Tile.r], Tendsto (fun n => g (u n)) atTop (𝓝 s))
    (hv : ∀ g ∈ [Tile.c, Tile.p, Tile.q, Tile.r], Tendsto (fun n => g (v n)) atTop (𝓝 s)) :
    Tendsto (fun n => serial (u n) (v n)) atTop (𝓝 (s*s)) := by
  have uc := hu Tile.c (by simp)
  have up := hu Tile.p (by simp)
  have uq := hu Tile.q (by simp)
  have ur := hu Tile.r (by simp)
  have vc := hv Tile.c (by simp)
  have vp := hv Tile.p (by simp)
  have vq := hv Tile.q (by simp)
  have vr := hv Tile.r (by simp)
  rw [← uniform_serial]
  simp only [serial, pair, port]
  have cc := ((((uc.const_mul 21).add (up.const_mul 2)).add (uq.const_mul 2)).add (ur.const_mul 2)).div_const 27
  have cp := ((((uc.const_mul 6).add (up.const_mul 11)).add (uq.const_mul 5)).add (ur.const_mul 5)).div_const 27
  have cq := ((((uc.const_mul 6).add (up.const_mul 5)).add (uq.const_mul 11)).add (ur.const_mul 5)).div_const 27
  have cr := ((((uc.const_mul 6).add (up.const_mul 5)).add (uq.const_mul 5)).add (ur.const_mul 11)).div_const 27
  exact (((((vc.const_mul 3).mul cc).add (vp.mul cp)).add (vq.mul cq)).add (vr.mul cr)).div_const 6

end
end DualChamber
#print axioms DualChamber.split_serial
#print axioms DualChamber.uniform_serial
#print axioms DualChamber.sharp_bounds
#print axioms DualChamber.example_nonuniform
#print axioms DualChamber.balance
#print axioms DualChamber.error_step
#print axioms DualChamber.recover_error
#print axioms DualChamber.global_limit
#print axioms DualChamber.orbit_pos
#print axioms DualChamber.decreasing
#print axioms DualChamber.chamber_limit
#print axioms DualChamber.stochastic_encloses
#print axioms DualChamber.serial_limit
