/-! # Shell reflection and the limits of a common binding forecast (Proof 32)

Lean formalisation of the finite statements of Proof 32. Theorem 1 (shell reflection) is
proved for any function of the two loads, with values in any type. The six-pair shell, the
prefix contrasts of Lemma 1, the signed load and the six-target error floors are checked
exactly with a small rational type, from the 19 AME2020 mass excesses. The general minimax
arguments of Theorems 2 and 3 are covered only in the parts stated below; see
`../LEAN_AUDIT.md`.
-/

namespace ShellReflectionObstruction

set_option maxRecDepth 16384
set_option maxHeartbeats 0

/-! ## Theorem 1: reflection of a shell step -/

section Reflection
variable {β γ : Type} (L : Nat) (u : Nat → β) (hu : ∀ k, k ≤ L → u (L - k) = u k) (Φ : β → β → γ)
include hu

/-- Reflecting step `i` to `R(i) = L + 1 − i` swaps its two endpoint loads: the four corners of
    the reflected cell are the corners of the original cell with the first difference reversed.
    No symmetry of `Φ` is used. -/
theorem reflect_first (i j : Nat) (hi1 : 1 ≤ i) (hiL : i ≤ L) :
    Φ (u (L + 1 - i)) (u j) = Φ (u (i - 1)) (u j) ∧
    Φ (u (L + 1 - i - 1)) (u j) = Φ (u i) (u j) := by
  have h1 : L + 1 - i = L - (i - 1) := by omega
  have h2 : L + 1 - i - 1 = L - i := by omega
  rw [h2, h1, hu (i - 1) (by omega), hu i hiL]
  exact ⟨rfl, rfl⟩

theorem reflect_second (i j : Nat) (hj1 : 1 ≤ j) (hjL : j ≤ L) :
    Φ (u i) (u (L + 1 - j)) = Φ (u i) (u (j - 1)) ∧
    Φ (u i) (u (L + 1 - j - 1)) = Φ (u i) (u j) := by
  have h1 : L + 1 - j = L - (j - 1) := by omega
  have h2 : L + 1 - j - 1 = L - j := by omega
  rw [h2, h1, hu (j - 1) (by omega), hu j hjL]
  exact ⟨rfl, rfl⟩

end Reflection

/-- The mixed difference `ΔF(i, j)` of an integer-valued surface. -/
def mixed (F : Nat → Nat → Int) (i j : Nat) : Int := F i j - F (i - 1) j - F i (j - 1) + F (i - 1) (j - 1)

/-- **Theorem 1.** For `T(i, j) = Φ(U(i), U(j))`: `ΔT(R(i), j) = −ΔT(i, j)` and
    `ΔT(R(i), R(j)) = ΔT(i, j)`. -/
theorem shell_reflection {β : Type} (L : Nat) (u : Nat → β) (hu : ∀ k, k ≤ L → u (L - k) = u k)
    (Φ : β → β → Int) (i j : Nat) (hi1 : 1 ≤ i) (hiL : i ≤ L) (hj1 : 1 ≤ j) (hjL : j ≤ L) :
    mixed (fun a b => Φ (u a) (u b)) (L + 1 - i) j = - mixed (fun a b => Φ (u a) (u b)) i j ∧
    mixed (fun a b => Φ (u a) (u b)) (L + 1 - i) (L + 1 - j) = mixed (fun a b => Φ (u a) (u b)) i j := by
  obtain ⟨a1, a2⟩ := reflect_first L u hu Φ i j hi1 hiL
  obtain ⟨b1, b2⟩ := reflect_first L u hu Φ i (j - 1) hi1 hiL
  obtain ⟨c1, c2⟩ := reflect_second L u hu Φ (L + 1 - i) j hj1 hjL
  obtain ⟨e1, e2⟩ := reflect_second L u hu Φ (L + 1 - i - 1) j hj1 hjL
  obtain ⟨f1, f2⟩ := reflect_first L u hu Φ i (L + 1 - j) hi1 hiL
  obtain ⟨g1, g2⟩ := reflect_first L u hu Φ i (L + 1 - j - 1) hi1 hiL
  obtain ⟨k1, k2⟩ := reflect_second L u hu Φ (i - 1) j hj1 hjL
  obtain ⟨l1, l2⟩ := reflect_second L u hu Φ i j hj1 hjL
  simp only [mixed]
  constructor
  · rw [a1, a2, b1, b2]; omega
  · rw [f1, f2, g1, g2, k1, k2, l1, l2]; omega

/-! ## A small exact rational type -/

/-- `n / d` with `d > 0`; equality and order by cross multiplication. -/
structure Q where
  n : Int
  d : Nat
deriving DecidableEq

namespace Q
def ofInt (z : Int) : Q := ⟨z, 1⟩
def add (p q : Q) : Q := ⟨p.n * q.d + q.n * p.d, p.d * q.d⟩
def neg (p : Q) : Q := ⟨-p.n, p.d⟩
def sub (p q : Q) : Q := add p (neg q)
def mul (p q : Q) : Q := ⟨p.n * q.n, p.d * q.d⟩
def div (p q : Q) : Q := if q.n = 0 then ⟨0, 1⟩ else
  ⟨p.n * q.d * (if q.n < 0 then -1 else 1), p.d * q.n.natAbs⟩
def abs (p : Q) : Q := ⟨p.n.natAbs, p.d⟩
def eq (p q : Q) : Prop := p.n * q.d = q.n * p.d
def lt (p q : Q) : Prop := p.n * q.d < q.n * p.d
def le (p q : Q) : Prop := p.n * q.d ≤ q.n * p.d
def max (p q : Q) : Q := if p.n * q.d ≤ q.n * p.d then q else p
instance (p q : Q) : Decidable (eq p q) := inferInstanceAs (Decidable (_ = _))
instance (p q : Q) : Decidable (lt p q) := inferInstanceAs (Decidable (_ < _))
instance (p q : Q) : Decidable (le p q) := inferInstanceAs (Decidable (_ ≤ _))
end Q

open Q

/-! ## The six-pair shell -/

/-- Loads `U(k) = k(6 − k)/6`: `0, 5/6, 4/3, 3/2, 4/3, 5/6, 0`. -/
def U (k : Nat) : Q := ⟨(k * (6 - k) : Nat), 6⟩

/-- `H(u, v) = uv/(u + v)`, with `H(0, 0) = 0`. -/
def H (p q : Q) : Q := div (mul p q) (add p q)
def TH (i j : Nat) : Q := H (U i) (U j)
def mixedQ (F : Nat → Nat → Q) (i j : Nat) : Q :=
  add (sub (sub (F i j) (F (i - 1) j)) (F i (j - 1))) (F (i - 1) (j - 1))
def hval (i : Nat) : Q := mixedQ TH i i

theorem loads :
    eq (U 0) ⟨0, 1⟩ ∧ eq (U 1) ⟨5, 6⟩ ∧ eq (U 2) ⟨4, 3⟩ ∧ eq (U 3) ⟨3, 2⟩ ∧
    eq (U 4) ⟨4, 3⟩ ∧ eq (U 5) ⟨5, 6⟩ ∧ eq (U 6) ⟨0, 1⟩ ∧ (∀ k : Fin 7, U (6 - k.val) = U k.val) := by
  decide +kernel

/-- The shared-load differences `5/12, 3/52, 1/204, 1/204, 3/52, 5/12`: equal within each
    reflected pair and distinct across the three pairs. -/
theorem shared_load_values :
    eq (hval 1) ⟨5, 12⟩ ∧ eq (hval 2) ⟨3, 52⟩ ∧ eq (hval 3) ⟨1, 204⟩ ∧
    eq (hval 4) ⟨1, 204⟩ ∧ eq (hval 5) ⟨3, 52⟩ ∧ eq (hval 6) ⟨5, 12⟩ ∧
    ¬ eq (hval 1) (hval 2) ∧ ¬ eq (hval 1) (hval 3) ∧ ¬ eq (hval 2) (hval 3) := by
  decide +kernel

/-- At each diagonal step with endpoint loads `u, v`, the shared-load difference equals
    `(u − v)²/(2(u + v))`. -/
theorem folded_form (i : Fin 6) :
    eq (hval (i.val + 1))
      (div (mul (sub (U (i.val + 1)) (U i.val)) (sub (U (i.val + 1)) (U i.val)))
        (mul ⟨2, 1⟩ (add (U (i.val + 1)) (U i.val)))) := by
  revert i; decide +kernel

/-! ## Lemma 1: the three invariant grades -/

/-- Base-four digits of an address `0 ≤ m < 64`, and the turn `(1 2 3)` on every digit. -/
def dig (m : Nat) (k : Nat) : Nat := match k with | 0 => m / 16 % 4 | 1 => m / 4 % 4 | _ => m % 4
def turnD (a : Nat) : Nat := if a = 0 then 0 else if a = 3 then 1 else a + 1
def turnInv (m : Nat) : Nat := 16 * turnD (turnD (dig m 0)) + 4 * turnD (turnD (dig m 1)) + turnD (turnD (dig m 2))
def turnInv2 (m : Nat) : Nat := turnInv (turnInv m)
def samePrefix (j m n : Nat) : Bool := m / 4 ^ (3 - j) == n / 4 ^ (3 - j)

/-- `192 (Q P_j)(m, n) = 4^j Σ_r [prefix_j(C^{−r} m) = prefix_j(n)]`. -/
def QP192 (j : Nat) (m n : Nat) : Int :=
  (4 ^ j : Nat) * ((if samePrefix j m n then 1 else 0) + (if samePrefix j (turnInv m) n then 1 else 0) +
    (if samePrefix j (turnInv2 m) n then 1 else 0))
def K192 (j m n : Nat) : Int := QP192 j m n - QP192 (j - 1) m n

def sum64 (f : Nat → Int) : Int := (List.range 64).foldl (fun acc m => acc + f m) 0

/-- The traces of `Q P_j` are `1, 2, 6, 22`, so the ranks of `K₁, K₂, K₃` are `1, 4, 16`. -/
theorem prefix_traces :
    sum64 (fun m => QP192 0 m m) = 192 * 1 ∧ sum64 (fun m => QP192 1 m m) = 192 * 2 ∧
    sum64 (fun m => QP192 2 m m) = 192 * 6 ∧ sum64 (fun m => QP192 3 m m) = 192 * 22 := by
  decide +kernel

/-- `K_j² = K_j` (stated for `192 K_j`), checked in four blocks of sixteen rows. -/
theorem K1_projection_0 : ∀ m : Fin 16, ∀ n : Fin 64,
    sum64 (fun k => K192 1 (m.val + 0) k * K192 1 k n.val) = 192 * K192 1 (m.val + 0) n.val := by decide +kernel
theorem K1_projection_1 : ∀ m : Fin 16, ∀ n : Fin 64,
    sum64 (fun k => K192 1 (m.val + 16) k * K192 1 k n.val) = 192 * K192 1 (m.val + 16) n.val := by decide +kernel
theorem K1_projection_2 : ∀ m : Fin 16, ∀ n : Fin 64,
    sum64 (fun k => K192 1 (m.val + 32) k * K192 1 k n.val) = 192 * K192 1 (m.val + 32) n.val := by decide +kernel
theorem K1_projection_3 : ∀ m : Fin 16, ∀ n : Fin 64,
    sum64 (fun k => K192 1 (m.val + 48) k * K192 1 k n.val) = 192 * K192 1 (m.val + 48) n.val := by decide +kernel
theorem K2_projection_0 : ∀ m : Fin 16, ∀ n : Fin 64,
    sum64 (fun k => K192 2 (m.val + 0) k * K192 2 k n.val) = 192 * K192 2 (m.val + 0) n.val := by decide +kernel
theorem K2_projection_1 : ∀ m : Fin 16, ∀ n : Fin 64,
    sum64 (fun k => K192 2 (m.val + 16) k * K192 2 k n.val) = 192 * K192 2 (m.val + 16) n.val := by decide +kernel
theorem K2_projection_2 : ∀ m : Fin 16, ∀ n : Fin 64,
    sum64 (fun k => K192 2 (m.val + 32) k * K192 2 k n.val) = 192 * K192 2 (m.val + 32) n.val := by decide +kernel
theorem K2_projection_3 : ∀ m : Fin 16, ∀ n : Fin 64,
    sum64 (fun k => K192 2 (m.val + 48) k * K192 2 k n.val) = 192 * K192 2 (m.val + 48) n.val := by decide +kernel
theorem K3_projection_0 : ∀ m : Fin 16, ∀ n : Fin 64,
    sum64 (fun k => K192 3 (m.val + 0) k * K192 3 k n.val) = 192 * K192 3 (m.val + 0) n.val := by decide +kernel
theorem K3_projection_1 : ∀ m : Fin 16, ∀ n : Fin 64,
    sum64 (fun k => K192 3 (m.val + 16) k * K192 3 k n.val) = 192 * K192 3 (m.val + 16) n.val := by decide +kernel
theorem K3_projection_2 : ∀ m : Fin 16, ∀ n : Fin 64,
    sum64 (fun k => K192 3 (m.val + 32) k * K192 3 k n.val) = 192 * K192 3 (m.val + 32) n.val := by decide +kernel
theorem K3_projection_3 : ∀ m : Fin 16, ∀ n : Fin 64,
    sum64 (fun k => K192 3 (m.val + 48) k * K192 3 k n.val) = 192 * K192 3 (m.val + 48) n.val := by decide +kernel

theorem K_symmetric (j : Fin 3) : ∀ m n : Fin 64, K192 (j.val + 1) m.val n.val = K192 (j.val + 1) n.val m.val := by
  revert j; decide +kernel

/-- `G_j(i, k) = x_{4+i}ᵀ K_j x_{4+k}` with `x_p` the indicator of the first `p` addresses. -/
def G192 (j i k : Nat) : Int :=
  (List.range (4 + i)).foldl (fun acc m => acc + (List.range (4 + k)).foldl (fun a n => a + K192 j m n) 0) 0

/-- **Lemma 1.** At every one of the six steps `(ΔG_j(i, i)) = (3/64, 1/48, 1/4)`. -/
theorem prefix_contrasts (i : Fin 6) :
    (let s := i.val + 1
     G192 1 s s - G192 1 (s - 1) s - G192 1 s (s - 1) + G192 1 (s - 1) (s - 1) = 9 ∧
     G192 2 s s - G192 2 (s - 1) s - G192 2 s (s - 1) + G192 2 (s - 1) (s - 1) = 4 ∧
     G192 3 s s - G192 3 (s - 1) s - G192 3 s (s - 1) + G192 3 (s - 1) (s - 1) = 48) := by
  revert i; decide +kernel

/-! ## Theorem 2: the error floor for a common forecast -/

def gq (i : Nat) : Q := ⟨4, 8 + 2 * i - 1⟩

/-- On the diagonal the symmetry term `−(N − Z)²/(N + Z)` has mixed difference `g_i = 4/(z_i − 1)`,
    and the Wigner term `−W|N − Z|` has mixed difference `4W`. -/
def symTerm (Z N : Nat) : Q := neg (div ⟨((N : Int) - Z) * ((N : Int) - Z), 1⟩ ⟨(N + Z : Nat), 1⟩)

theorem symmetry_difference (i : Fin 6) :
    let z := 8 + 2 * (i.val + 1)
    eq (add (sub (sub (symTerm z z) (symTerm (z - 2) z)) (symTerm z (z - 2))) (symTerm (z - 2) (z - 2)))
      (gq (i.val + 1)) := by
  revert i; decide +kernel

theorem wigner_difference (W : Int) (z : Nat) (hz : 2 ≤ z) :
    let f := fun (Z N : Nat) => -W * (((N : Int) - Z).natAbs : Int)
    f z z - f (z - 2) z - f z (z - 2) + f (z - 2) (z - 2) = 4 * W := by
  intro f
  simp only [f]
  have h1 : ((z : Int) - (z : Int)).natAbs = 0 := by omega
  have h2 : (((z : Nat) : Int) - ((z - 2 : Nat) : Int)).natAbs = 2 := by omega
  have h3 : (((z - 2 : Nat) : Int) - ((z : Nat) : Int)).natAbs = 2 := by omega
  have h4 : (((z - 2 : Nat) : Int) - ((z - 2 : Nat) : Int)).natAbs = 0 := by omega
  rw [h1, h2, h3, h4]
  omega

/-- The two errors in a pair: one magnitude must reach half their difference, and the common
    correction at the midpoint attains it (stated for integers; it scales to any rationals). -/
theorem pair_minimax (p q c M : Int) :
    ((-M ≤ p - c ∧ p - c ≤ M) → (-M ≤ q - c ∧ q - c ≤ M) → (p - q ≤ 2 * M ∧ q - p ≤ 2 * M)) ∧
    (2 * c = p + q → 2 * (p - c) = p - q ∧ 2 * (q - c) = -(p - q)) := by
  constructor
  · intro h1 h2; omega
  · intro h; omega

/-! ## Theorem 3: a signed load -/

def sigma (i : Nat) : Q := ⟨2 * (i : Int) - 6, 6⟩
def sumSig (i j : Nat) : Q := add (sigma i) (sigma j)
def prodSig (i j : Nat) : Q := mul (sigma i) (sigma j)
def Psi (i j : Nat) : Q := mul (mul ⟨1, 2⟩ (add (sigma i) (sigma j))) (TH i j)
def sval (i : Nat) : Q := mixedQ Psi i i

theorem signed_load :
    (∀ i : Fin 6, eq (mixedQ sumSig (i.val + 1) (i.val + 1)) ⟨0, 1⟩) ∧
    (∀ i : Fin 6, eq (mixedQ prodSig (i.val + 1) (i.val + 1)) ⟨1, 9⟩) ∧
    eq (sval 1) ⟨-5, 18⟩ ∧ eq (sval 2) ⟨1, 78⟩ ∧ eq (sval 3) ⟨2, 153⟩ ∧
    (∀ i : Fin 6, eq (sval (6 - i.val)) (neg (sval (i.val + 1)))) := by
  decide +kernel

/-! ## Application to AME2020 -/

/-- Mass excesses in keV (AME2020), as exact rationals. -/
def massExcess : Nat → Nat → Q
  | 8, 8 => ⟨-473700217, 100000⟩
  | 8, 10 => ⟨-39140817, 50000⟩
  | 10, 8 => ⟨5317617, 1000⟩
  | 10, 10 => ⟨-704193217, 100000⟩
  | 10, 12 => ⟨-2006179, 250⟩
  | 12, 10 => ⟨-199993, 500⟩
  | 12, 12 => ⟨-6966789, 500⟩
  | 12, 14 => ⟨-2026818, 125⟩
  | 14, 12 => ⟨-7141003, 1000⟩
  | 14, 14 => ⟨-2149279711, 100000⟩
  | 14, 16 => ⟨-12216481, 500⟩
  | 16, 14 => ⟨-7029627, 500⟩
  | 16, 16 => ⟨-1300776857, 50000⟩
  | 16, 18 => ⟨-29931689, 1000⟩
  | 18, 16 => ⟨-18378293, 1000⟩
  | 18, 18 => ⟨-15115771, 500⟩
  | 18, 20 => ⟨-34714827, 1000⟩
  | 20, 18 => ⟨-22058503, 1000⟩
  | 20, 20 => ⟨-17423201, 500⟩
  | _, _ => ⟨0, 1⟩

/-- `y_i = −ΔΔ(i, i)` in MeV. -/
def yv (i : Nat) : Q :=
  let z := 8 + 2 * i
  div (neg (add (sub (sub (massExcess z z) (massExcess (z - 2) z)) (massExcess z (z - 2)))
    (massExcess (z - 2) (z - 2)))) ⟨1000, 1⟩

def dv (i : Nat) : Q := sub (yv i) (yv (7 - i))
def rv (i : Nat) : Q := sub (gq i) (gq (7 - i))
def tv (i : Nat) : Q := sub (sval i) (sval (7 - i))

/-- The six targets and the three pair contrasts of the table. -/
theorem table_values :
    eq (yv 1) ⟨1631373500, 100000000⟩ ∧ eq (yv 2) ⟨1255080817, 100000000⟩ ∧
    eq (yv 3) ⟨1207082811, 100000000⟩ ∧ eq (yv 4) ⟨901611825, 100000000⟩ ∧
    eq (yv 5) ⟨793709714, 100000000⟩ ∧ eq (yv 6) ⟨830461400, 100000000⟩ ∧
    eq (rv 1) ⟨40, 171⟩ ∧ eq (rv 2) ⟨24, 187⟩ ∧ eq (rv 3) ⟨8, 195⟩ := by decide +kernel

def qv (a : Q) (i : Nat) : Q := sub (dv i) (mul a (rv i))
def Efloor (a : Q) : Q := mul ⟨1, 2⟩ (Q.max (abs (qv a 1)) (Q.max (abs (qv a 2)) (abs (qv a 3))))

/-- **Corollary.** At `a = 23.29 MeV` the floor is `1.280584` (to six places), set by the
    neon–calcium pair. -/
theorem floor_at_fixed_a :
    eq (Efloor ⟨2329, 100⟩) ⟨437959691, 342000000⟩ ∧
    eq (Efloor ⟨2329, 100⟩) (mul ⟨1, 2⟩ (abs (qv ⟨2329, 100⟩ 1))) ∧
    le ⟨12805835, 10000000⟩ (Efloor ⟨2329, 100⟩) ∧ lt (Efloor ⟨2329, 100⟩) ⟨12805845, 10000000⟩ := by
  decide +kernel

/-- With `a` free: the bound `|r₁d₃ − r₃d₁|/(2(r₁ + r₃)) = 214504323/305600000`, attained at
    `a⋆ = (d₁ + d₃)/(r₁ + r₃)`, where `q₁ = −q₃` and `|q₂| < 0.56 < |q₁|`. -/
def aStar : Q := div (add (dv 1) (dv 3)) (add (rv 1) (rv 3))

theorem floor_free_a :
    eq (div (abs (sub (mul (rv 1) (dv 3)) (mul (rv 3) (dv 1)))) (mul ⟨2, 1⟩ (add (rv 1) (rv 3))))
      ⟨214504323, 305600000⟩ ∧
    eq (qv aStar 1) (neg (qv aStar 3)) ∧
    lt (abs (qv aStar 2)) ⟨56, 100⟩ ∧ lt ⟨56, 100⟩ (abs (qv aStar 1)) ∧
    eq (Efloor aStar) ⟨214504323, 305600000⟩ ∧
    le ⟨7019115, 10000000⟩ (Efloor aStar) ∧ lt (Efloor aStar) ⟨7019125, 10000000⟩ := by
  decide +kernel

/-- With `a` and the signed coefficient `b` free: `|w · d|/(2‖w‖₁)` with `w = r × t` gives
    `0.558491` (to six places). -/
def wv : Nat → Q
  | 1 => sub (mul (rv 2) (tv 3)) (mul (rv 3) (tv 2))
  | 2 => sub (mul (rv 3) (tv 1)) (mul (rv 1) (tv 3))
  | _ => sub (mul (rv 1) (tv 2)) (mul (rv 2) (tv 1))

def signedFloor : Q :=
  div (abs (add (add (mul (wv 1) (dv 1)) (mul (wv 2) (dv 2))) (mul (wv 3) (dv 3))))
    (mul ⟨2, 1⟩ (add (add (abs (wv 1)) (abs (wv 2))) (abs (wv 3))))

theorem floor_signed :
    eq signedFloor ⟨1252685644920923, 2242983040000000⟩ ∧
    le ⟨5584905, 10000000⟩ signedFloor ∧ lt signedFloor ⟨5584915, 10000000⟩ ∧
    -- `w` eliminates both fitted directions
    eq (add (add (mul (wv 1) (rv 1)) (mul (wv 2) (rv 2))) (mul (wv 3) (rv 3))) ⟨0, 1⟩ ∧
    eq (add (add (mul (wv 1) (tv 1)) (mul (wv 2) (tv 2))) (mul (wv 3) (tv 3))) ⟨0, 1⟩ := by
  decide +kernel

end ShellReflectionObstruction

#print axioms ShellReflectionObstruction.reflect_first
#print axioms ShellReflectionObstruction.reflect_second
#print axioms ShellReflectionObstruction.shell_reflection
#print axioms ShellReflectionObstruction.loads
#print axioms ShellReflectionObstruction.shared_load_values
#print axioms ShellReflectionObstruction.folded_form
#print axioms ShellReflectionObstruction.prefix_traces
#print axioms ShellReflectionObstruction.K1_projection_0
#print axioms ShellReflectionObstruction.K1_projection_1
#print axioms ShellReflectionObstruction.K1_projection_2
#print axioms ShellReflectionObstruction.K1_projection_3
#print axioms ShellReflectionObstruction.K2_projection_0
#print axioms ShellReflectionObstruction.K2_projection_1
#print axioms ShellReflectionObstruction.K2_projection_2
#print axioms ShellReflectionObstruction.K2_projection_3
#print axioms ShellReflectionObstruction.K3_projection_0
#print axioms ShellReflectionObstruction.K3_projection_1
#print axioms ShellReflectionObstruction.K3_projection_2
#print axioms ShellReflectionObstruction.K3_projection_3
#print axioms ShellReflectionObstruction.K_symmetric
#print axioms ShellReflectionObstruction.prefix_contrasts
#print axioms ShellReflectionObstruction.symmetry_difference
#print axioms ShellReflectionObstruction.wigner_difference
#print axioms ShellReflectionObstruction.pair_minimax
#print axioms ShellReflectionObstruction.signed_load
#print axioms ShellReflectionObstruction.table_values
#print axioms ShellReflectionObstruction.floor_at_fixed_a
#print axioms ShellReflectionObstruction.floor_free_a
#print axioms ShellReflectionObstruction.floor_signed
