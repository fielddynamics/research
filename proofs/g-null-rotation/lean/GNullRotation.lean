/-! # The graded operator of G as Sierpiński blocks and null rotations (Proof 12)

Lean formalisation of the exact finite statements of *G's graded operator as Sierpiński blocks*.
All matrices are explicit integer matrices and every check is a kernel `decide` proof.
Real Lorentz transformations are represented in the light-cone coordinates
`u = (t + z, t − z, x, y)` of a Hermitian matrix `X = [[u₀, u₂ − i u₃], [u₂ + i u₃, u₁]]`,
in which `det X = u₀u₁ − u₂² − u₃²` has integer Gram matrix `2 · diag-form G₂`.
See `../LEAN_AUDIT.md` for coverage.
-/

namespace GNullRotation

set_option maxRecDepth 16384
set_option maxHeartbeats 0

def sumF : (n : Nat) → (Fin n → Int) → Int
  | 0, _ => 0
  | n+1, f => sumF n (fun i => f i.castSucc) + f (Fin.last n)

abbrev Mat (m n : Nat) := Fin m → Fin n → Int

def mmul {a b c : Nat} (X : Mat a b) (Y : Mat b c) : Mat a c :=
  fun i k => sumF b (fun j => X i j * Y j k)
def ofList (m n : Nat) (l : List (List Int)) : Mat m n :=
  fun i j => (l.getD i.val []).getD j.val 0
def eye (n : Nat) : Mat n n := fun i j => if i = j then 1 else 0
def zero (m n : Nat) : Mat m n := fun _ _ => 0
def tr {n : Nat} (X : Mat n n) : Int := sumF n (fun i => X i i)
def transp {m n : Nat} (X : Mat m n) : Mat n m := fun i j => X j i
def msub {m n : Nat} (X Y : Mat m n) : Mat m n := fun i j => X i j - Y i j
def mpow {n : Nat} (X : Mat n n) : Nat → Mat n n
  | 0 => eye n
  | k+1 => mmul (mpow X k) X
def mv {n : Nat} (X : Mat n n) (u : Fin n → Int) : Fin n → Int := fun i => sumF n (fun j => X i j * u j)

theorem lt_comm_mul {x n m : Nat} (h : x < n * m) : x < m * n := by
  rw [Nat.mul_comm]; exact h

/-- Kronecker product, first factor most significant. -/
def kron {n m : Nat} (X : Mat n n) (Y : Mat (m+1) (m+1)) : Mat (n*(m+1)) (n*(m+1)) :=
  fun i j =>
    X ⟨i.val / (m+1), Nat.div_lt_of_lt_mul (lt_comm_mul i.isLt)⟩
      ⟨j.val / (m+1), Nat.div_lt_of_lt_mul (lt_comm_mul j.isLt)⟩ *
    Y ⟨i.val % (m+1), Nat.mod_lt _ (Nat.succ_pos m)⟩ ⟨j.val % (m+1), Nat.mod_lt _ (Nat.succ_pos m)⟩

/-- Number of 1-bits of an index below 16. -/
def pc (n : Nat) : Nat := n % 2 + n / 2 % 2 + n / 4 % 2 + n / 8 % 2

/-- Binomial coefficients by Pascal's rule. -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _+1 => 0
  | n+1, k+1 => binom n k + binom n (k+1)

/-! ## Theorem 1: the Sierpiński blocks -/

def Amat : Mat 2 2 := ofList 2 2 [[1, 0], [1, 1]]
def S2 : Mat 4 4 := fun i j => if j.val &&& i.val = j.val then 1 else 0
def S4 : Mat 16 16 := fun i j => if j.val &&& i.val = j.val then 1 else 0

theorem S2_is_A_tensor_A (i j : Fin 4) : kron Amat Amat i j = S2 i j := by
  revert i j; decide +kernel

theorem S4_is_A_tensor4 (i j : Fin 16) : kron S2 S2 i j = S4 i j := by
  revert i j; decide +kernel

/-- Entry rule: `S₄(i, j) = 1` exactly when `binom i j` is odd (Lucas). -/
theorem S4_lucas (i j : Fin 16) : S4 i j = (if binom i.val j.val % 2 = 1 then 1 else 0) := by
  revert i j; decide +kernel

/-- The lowering operator `L = Σ_b N_b`: remove exactly one bit. -/
def L2 : Mat 4 4 := fun i j => if j.val &&& i.val = j.val ∧ pc i.val = pc j.val + 1 then 1 else 0
def L4 : Mat 16 16 := fun i j => if j.val &&& i.val = j.val ∧ pc i.val = pc j.val + 1 then 1 else 0

/-- `S₂ = e^{L}` with `L³ = 0`, `tr L = 0`: here `2 S₂ = 2 + 2L + L²`. -/
theorem S2_exp :
    (∀ i j, 2 * S2 i j = 2 * eye 4 i j + 2 * L2 i j + mpow L2 2 i j) ∧
    (∀ i j, mpow L2 3 i j = 0) ∧ tr L2 = 0 := by decide +kernel

/-- `S₄ = e^{L}` with `L⁵ = 0`, `tr L = 0`: `24 S₄ = 24 + 24L + 12L² + 4L³ + L⁴`. -/
theorem S4_exp :
    (∀ i j, 24 * S4 i j = 24 * eye 16 i j + 24 * L4 i j + 12 * mpow L4 2 i j +
        4 * mpow L4 3 i j + mpow L4 4 i j) ∧
    (∀ i j, mpow L4 5 i j = 0) ∧ tr L4 = 0 := by decide +kernel

/-- Traces `1, 4, 16` and filled areas `1, 9, 81`. -/
theorem traces_and_areas :
    tr (eye 1) = 1 ∧ tr S2 = 4 ∧ tr S4 = 16 ∧
    sumF 4 (fun i => sumF 4 (fun j => S2 i j)) = 9 ∧
    sumF 16 (fun i => sumF 16 (fun j => S4 i j)) = 81 := by decide +kernel

/-! ## Theorem 2: G reads the diagonal -/

def get4 (X : Mat 4 4) (a b : Nat) : Int := if h : a < 4 ∧ b < 4 then X ⟨a, h.1⟩ ⟨b, h.2⟩ else 0
def get16 (X : Mat 16 16) (a b : Nat) : Int := if h : a < 16 ∧ b < 16 then X ⟨a, h.1⟩ ⟨b, h.2⟩ else 0

/-- `M_s = S₀ ⊕ s S₂ ⊕ S₄` on the `1 + 4 + 16 = 21` slots. -/
def Ms (s : Int) : Mat 21 21 := fun i j =>
  if i.val = 0 ∧ j.val = 0 then 1
  else if 1 ≤ i.val ∧ i.val < 5 ∧ 1 ≤ j.val ∧ j.val < 5 then s * get4 S2 (i.val - 1) (j.val - 1)
  else if 5 ≤ i.val ∧ 5 ≤ j.val then get16 S4 (i.val - 5) (j.val - 5) else 0

/-- `tr M_s = f(4, s) = 1 + 4s + 16` at the three states. -/
theorem Ms_traces : tr (Ms 1) = 21 ∧ tr (Ms 0) = 17 ∧ tr (Ms (-1)) = 13 := by decide +kernel

/-- At each state `M_s` is lower triangular with diagonal `(1, s, s, s, s, 1, …, 1)`, so its
    spectrum is that of `I_s`. -/
theorem Ms_triangular (s : Fin 3) (i j : Fin 21) :
    (i.val < j.val → Ms ((s.val : Int) - 1) i j = 0) ∧
    Ms ((s.val : Int) - 1) i i = (if 1 ≤ i.val ∧ i.val < 5 then (s.val : Int) - 1 else 1) := by
  revert s i j; decide +kernel

/-- `S₄` is invertible (inverse `(−1)^{|i|−|j|}` on subsets), so `rank M₀ = 1 + 16 = 17`. -/
def S4inv : Mat 16 16 := fun i j =>
  if j.val &&& i.val = j.val then (if (pc i.val + pc j.val) % 2 = 0 then 1 else -1) else 0

theorem S4_invertible (i j : Fin 16) : mmul S4 S4inv i j = eye 16 i j ∧ mmul S4inv S4 i j = eye 16 i j := by
  revert i j; decide +kernel

/-! ## Theorem 3: the Sierpiński block is a null rotation -/

/-- Row-major `vec`, `v = (x₀₀, x₀₁, x₁₀, x₁₁)`: `(A ⊗ A) vec(X) = vec(A X Aᵀ)`, where
    `A X Aᵀ = [[x₀₀, x₀₀ + x₀₁], [x₀₀ + x₁₀, x₀₀ + x₀₁ + x₁₀ + x₁₁]]`, for every `2 × 2` matrix `X`. -/
theorem S2_vec (v : Fin 4 → Int) :
    mv S2 v 0 = v 0 ∧ mv S2 v 1 = v 0 + v 1 ∧ mv S2 v 2 = v 0 + v 2 ∧
    mv S2 v 3 = v 0 + v 1 + v 2 + v 3 := by
  simp (config := { decide := true }) [mv, sumF, S2]

/-- The action `X ↦ M X Mᵀ` of a real `M = [[a, b], [c, d]]` on `u = (t+z, t−z, x, y)`. -/
def lorU (a b c d : Int) : Mat 4 4 := ofList 4 4
  [[a*a, b*b, 2*a*b, 0], [c*c, d*d, 2*c*d, 0], [a*c, b*d, a*d + b*c, 0], [0, 0, 0, a*d - b*c]]

/-- The real and imaginary parts of `vec X` as integer matrices of `u`. -/
def Cre : Mat 4 4 := ofList 4 4 [[1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 1, 0], [0, 1, 0, 0]]
def Cim : Mat 4 4 := ofList 4 4 [[0, 0, 0, 0], [0, 0, 0, -1], [0, 0, 0, 1], [0, 0, 0, 0]]

def LamA : Mat 4 4 := lorU 1 0 1 1

/-- `Λ_A` is exactly `S₂` read in the coordinates `u`: `S₂ Cre = Cre Λ_A` and `S₂ Cim = Cim Λ_A`. -/
theorem LamA_represents_S2 (i j : Fin 4) :
    mmul S2 Cre i j = mmul Cre LamA i j ∧ mmul S2 Cim i j = mmul Cim LamA i j := by
  revert i j; decide +kernel

/-- `2 det X = uᵀ G₂ u` with `det X = u₀u₁ − u₂² − u₃²`. -/
def G2 : Mat 4 4 := ofList 4 4 [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, -2, 0], [0, 0, 0, -2]]

def det4 (X : Mat 4 4) : Int :=
  let m3 := fun (r0 r1 r2 c0 c1 c2 : Fin 4) =>
    X r0 c0 * (X r1 c1 * X r2 c2 - X r1 c2 * X r2 c1) -
    X r0 c1 * (X r1 c0 * X r2 c2 - X r1 c2 * X r2 c0) +
    X r0 c2 * (X r1 c0 * X r2 c1 - X r1 c1 * X r2 c0)
  X 0 0 * m3 1 2 3 1 2 3 - X 0 1 * m3 1 2 3 0 2 3 + X 0 2 * m3 1 2 3 0 1 3 - X 0 3 * m3 1 2 3 0 1 2

/-- `Λ_A` is a proper Lorentz transformation that keeps the future cone, `Λ_A ≠ 1`, and
    `(Λ_A − 1)³ = 0 ≠ (Λ_A − 1)²`: a null rotation. -/
theorem LamA_null_rotation :
    (∀ i j, mmul (transp LamA) (mmul G2 LamA) i j = G2 i j) ∧ det4 LamA = 1 ∧
    (let w := mv LamA (fun k => [1, 1, 0, 0].getD k.val 0); w 0 + w 1 > 0) ∧
    (∃ i j, LamA i j ≠ eye 4 i j) ∧
    (∀ i j, mpow (msub LamA (eye 4)) 3 i j = 0) ∧
    (∃ i j, mpow (msub LamA (eye 4)) 2 i j ≠ 0) := by decide +kernel

/-- The fixed vectors are spanned by `k = (1, 0, 0, −1)` (here `u = (0, 2, 0, 0)`, the state
    `|11⟩`) and the `y` axis, a plane since `rank(Λ_A − 1) = 2`; on it
    `q(αk + βy) = −β²`, so `k` is its only light ray. -/
def kVec : Fin 4 → Int := fun i => [0, 2, 0, 0].getD i.val 0
def yVec : Fin 4 → Int := fun i => [0, 0, 0, 1].getD i.val 0
def NA : Mat 4 4 := msub LamA (eye 4)
def NAPc : Mat 2 4 := ofList 2 4 [[0, 0, -2, 0], [0, -1, 1, 0]]
def NAQ : Mat 4 2 := ofList 4 2 [[1, 0], [0, 0], [0, 1], [0, 0]]
def NAB : Mat 4 2 := ofList 4 2 [[0, 0], [1, 2], [1, 0], [0, 0]]
def NAC : Mat 2 4 := ofList 2 4 [[1, 0, 0, 0], [0, 0, 1, 0]]

theorem LamA_fixed_plane :
    (∀ i, mv LamA kVec i = kVec i) ∧ (∀ i, mv LamA yVec i = yVec i) ∧
    (∀ i l, mmul (mmul NAPc NA) NAQ i l = if i = l then -2 else 0) ∧
    (∀ i l, mmul NAB NAC i l = NA i l) ∧
    sumF 4 (fun i => kVec i * mv G2 kVec i) = 0 ∧ sumF 4 (fun i => kVec i * mv G2 yVec i) = 0 ∧
    sumF 4 (fun i => yVec i * mv G2 yVec i) = -2 := by decide +kernel

/-- For any real `M`, the `y` axis is scaled by `det M`, so a real `M` with `det M = 1` fixes `y`. -/
theorem lorU_y_axis (a b c d : Int) :
    lorU a b c d 3 3 = a*d - b*c ∧ lorU a b c d 3 0 = 0 ∧ lorU a b c d 3 1 = 0 ∧
    lorU a b c d 3 2 = 0 ∧ lorU a b c d 0 3 = 0 ∧ lorU a b c d 1 3 = 0 ∧ lorU a b c d 2 3 = 0 :=
  ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

/-! ## Theorem 4: the Hadamard read -/

def H2 : Mat 2 2 := ofList 2 2 [[1, 1], [1, -1]]
/-- Sylvester's matrices in bit order: `H(i, j) = (−1)^{|i ∧ j|}`. -/
def H4 : Mat 4 4 := fun i j => if pc (i.val &&& j.val) % 2 = 0 then 1 else -1
def H16 : Mat 16 16 := fun i j => if pc (i.val &&& j.val) % 2 = 0 then 1 else -1
def D4 : Mat 4 4 := fun i j => if i = j then (-2) ^ pc i.val else 0
def D16 : Mat 16 16 := fun i j => if i = j then (-2) ^ pc i.val else 0
def S1 : Mat 2 2 := Amat
def D2 : Mat 2 2 := ofList 2 2 [[1, 0], [0, -2]]

/-- `H_{2^m} = S_m diag((−2)^{|x|}) S_mᵀ` for `m = 1, 2, 4`, and `H₄ = H₂ ⊗ H₂`. -/
theorem hadamard_factorisation :
    (∀ i j, mmul (mmul S1 D2) (transp S1) i j = H2 i j) ∧
    (∀ i j, mmul (mmul S2 D4) (transp S2) i j = H4 i j) ∧
    (∀ i j, mmul (mmul S4 D16) (transp S4) i j = H16 i j) ∧
    (∀ i j, kron H2 H2 i j = H4 i j) := by decide +kernel

/-- `H₂/√2` acts as the rotation by `π` about `(x̂ + ẑ)/√2`: `Λ_{H₂} = 2 R` with
    `R : t ↦ t, x ↦ z, z ↦ x, y ↦ −y`, `R² = 1`, `R` preserves the Lorentz form and fixes the axis. -/
def LamH : Mat 4 4 := lorU 1 1 1 (-1)
def R2 : Mat 4 4 := ofList 4 4 [[1, 1, 2, 0], [1, 1, -2, 0], [1, -1, 0, 0], [0, 0, 0, -2]]

theorem hadamard_half_turn :
    (∀ i j, LamH i j = R2 i j) ∧ (∀ i j, mmul R2 R2 i j = 4 * eye 4 i j) ∧
    (∀ i j, mmul (transp R2) (mmul G2 R2) i j = 4 * G2 i j) ∧
    (∀ i, mv R2 (fun k => [1, -1, 1, 0].getD k.val 0) i = 2 * [1, -1, 1, 0].getD i.val 0) := by
  decide +kernel

/-- The middle factor `diag(1, −2)/√2`: `Λ = diag(1, 4, −2, −2)/2`, a boost of rapidity `ln 2`
    along `z` (`u₀ ↦ u₀/2`, `u₁ ↦ 2u₁`) with a rotation by `π` about `z` (`x, y ↦ −x, −y`).
    In `(t, z)`: `t' = (5t − 3z)/4`, `z' = (−3t + 5z)/4`, i.e. `cosh = 5/4`, `sinh = 3/4`,
    and with `e^η = 2`: `4 cosh η = 2·2 + 2·½ = 5`, `4 sinh η = 2·2 − 2·½ = 3`
    (stated ×2 to stay in the integers). -/
theorem middle_factor_boost :
    (∀ i j, lorU 1 0 0 (-2) i j = ofList 4 4 [[1, 0, 0, 0], [0, 4, 0, 0], [0, 0, -2, 0], [0, 0, 0, -2]] i j) ∧
    (∀ t z : Int, (t + z) + 4 * (t - z) = 5 * t - 3 * z ∧ (t + z) - 4 * (t - z) = -3 * t + 5 * z) ∧
    (5 * 5 - 3 * 3 = (16 : Int)) ∧ ((2 * 2) * 2 + 2 = (2 * 5 : Int)) ∧ ((2 * 2) * 2 - 2 = (2 * 3 : Int)) := by
  refine ⟨by decide +kernel, fun t z => ⟨by omega, by omega⟩, by decide, by decide, by decide⟩

/-! ## Theorem 5: the three states and the character -/

/-- `ρ(V) = 1 ⊕ V ⊕ (V ⊗ V)` with `Λ = S₂`; the tensor block of `ρ(±Λ)` is `S₄` either way. -/
def negS2 : Mat 4 4 := fun i j => - S2 i j

theorem tensor_block_even (i j : Fin 16) : kron S2 S2 i j = S4 i j ∧ kron negS2 negS2 i j = S4 i j := by
  revert i j; decide +kernel

/-- `Π₊ = ½(1 + ρ(−1))`, the projection onto the ranks even under total inversion. -/
def PiPlus : Mat 21 21 := fun i j => if i = j ∧ (i.val = 0 ∨ 5 ≤ i.val) then 1 else 0

/-- `M₀ = ½(M₊₁ + M₋₁) = ρ(Λ) Π₊`, and `M₀² ≠ M₀`. -/
theorem field_origin_state :
    (∀ i j, 2 * Ms 0 i j = Ms 1 i j + Ms (-1) i j) ∧
    (∀ i j, mmul (Ms 1) PiPlus i j = Ms 0 i j) ∧
    (∃ i j, mmul (Ms 0) (Ms 0) i j ≠ Ms 0 i j) := by decide +kernel

/-- Spatial parity `P = diag(1, −1, −1, −1)` (in `u`: swap `u₀, u₁`, negate `u₂, u₃`) does not
    give TetB: `tr(P Λ) = −1`, so the graded trace `1 + tr(PΛ) + tr(PΛ)²` is `1`. -/
def Pu : Mat 4 4 := ofList 4 4 [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]]

theorem parity_is_not_tetB :
    tr (mmul Pu LamA) = -1 ∧ tr (kron (mmul Pu LamA) (mmul Pu LamA)) = 1 ∧
    1 + tr (mmul Pu LamA) + tr (kron (mmul Pu LamA) (mmul Pu LamA)) = 1 := by decide +kernel

/-- `χ = |tr M|²` on vectors and `χ²` on tensors: the null rotation has `χ = 4 = K`, giving
    `21, 17, 13`; the half-turn `H₂/√2` has `χ = 0`. -/
theorem characters :
    tr LamA = 4 ∧ tr Amat * tr Amat = 4 ∧ tr (kron LamA LamA) = 16 ∧
    tr LamH = 0 ∧ tr H2 = 0 ∧
    1 + tr LamA + tr (kron LamA LamA) = 21 ∧ 1 - tr LamA + tr (kron LamA LamA) = 13 := by
  decide +kernel

/-- The vector trace of the action of any real `2 × 2` matrix is the square of its trace. -/
theorem trace_is_square (a b c d : Int) :
    a*a + d*d + (a*d + b*c) + (a*d - b*c) = (a + d) * (a + d) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add]
  rw [Int.mul_comm d a]
  omega

/-! ## Theorem 6: the chains -/

def nilS2 : Mat 4 4 := msub S2 (eye 4)
def nilS4 : Mat 16 16 := msub S4 (eye 16)

/-- Exchange of the two vector factors of the tensor block. -/
def Ex : Mat 16 16 := fun i j => if j.val = 4 * (i.val % 4) + i.val / 4 then 1 else 0
def symProj : Mat 16 16 := fun i j => eye 16 i j + Ex i j
def antiProj : Mat 16 16 := fun i j => eye 16 i j - Ex i j

theorem nilpotency_indices :
    (∀ i j, mpow nilS2 3 i j = 0) ∧ (∃ i j, mpow nilS2 2 i j ≠ 0) ∧
    (∀ i j, mpow nilS4 5 i j = 0) ∧ (∃ i j, mpow nilS4 4 i j ≠ 0) := by decide +kernel

theorem S4_commutes_with_exchange (i j : Fin 16) : mmul S4 Ex i j = mmul Ex S4 i j := by
  revert i j; decide +kernel

def S21Pc : Mat 2 4 := ofList 2 4 [[0, 1, 0, 0], [0, -1, 0, 1]]
def S21Q : Mat 4 2 := ofList 4 2 [[1, 0], [0, 1], [0, 0], [0, 0]]
def S21B : Mat 4 2 := ofList 4 2 [[0, 0], [1, 0], [1, 0], [1, 1]]
def S21C : Mat 2 4 := ofList 2 4 [[1, 0, 0, 0], [0, 1, 1, 0]]

def S22Pc : Mat 1 4 := ofList 1 4 [[0, 0, 0, 1]]
def S22Q : Mat 4 1 := ofList 4 1 [[1], [0], [0], [0]]
def S22B : Mat 4 1 := ofList 4 1 [[0], [0], [0], [2]]
def S22C : Mat 1 4 := ofList 1 4 [[1, 0, 0, 0]]

def S41Pc : Mat 10 16 := ofList 10 16 [[0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, -2, 0, 2, 0, 2, -2, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, -2, 0, 2, 0, -2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, -4, 0, 0, 2, 2, 0, 2, 0, 2, 0, -2, -2, 0], [0, -2, 0, -2, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -4, 2, 2, 0, 2, 0, -2, 0, 2, -2, 0], [0, 2, 0, 2, 0, 2, -6, 0, 0, -4, 0, 0, 0, 0, 4, 0], [0, 0, 0, 0, 0, 0, 2, -2, 0, 2, 0, -2, 0, -2, -2, 4], [0, -2, 0, -2, 0, -2, 2, 0, 0, 4, 0, 0, 0, 0, 0, 0], [0, 2, 0, 2, 0, 2, -4, -2, 0, -6, 0, 2, 0, 2, 2, 0]]
def S41Q : Mat 16 10 := ofList 16 10 [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]
def S41B : Mat 16 10 := ofList 16 10 [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0, 0, 0, 0, 0], [1, 1, 1, 0, 0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0, 0, 0, 0, 0], [1, 1, 0, 0, 1, 0, 0, 0, 0, 0], [1, 0, 1, 0, 1, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1, 0, 0, 0], [1, 0, 0, 0, 0, 0, 0, 0, 0, 0], [1, 1, 0, 0, 0, 0, 0, 0, 1, 0], [1, 0, 1, 0, 0, 0, 0, 0, 1, 0], [1, 1, 1, 1, 0, 0, 0, 0, 1, 1], [1, 0, 0, 0, 1, 0, 0, 0, 1, 0], [1, 1, 0, 0, 1, 1, 0, 0, 1, 1], [1, 0, 1, 0, 1, 0, 1, 0, 1, 0], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]]
def S41C : Mat 10 16 := ofList 10 16 [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0], [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0]]

def S42Pc : Mat 6 16 := ofList 6 16 [[0, 0, 0, -96, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 96, 0, 0, 0, -32, 0, 0, 0, -32, 0, -32, 64, 0], [0, 0, 0, 96, 0, 0, 0, -32, 0, 0, 0, -32, 0, 64, -32, 0], [0, 0, 0, -480, 0, 0, 0, 96, 0, 0, 0, 96, 0, 96, 96, -96], [0, 0, 0, 96, 0, 0, 0, -32, 0, 0, 0, 64, 0, -32, -32, 0], [0, 0, 0, 96, 0, 0, 0, 64, 0, 0, 0, -32, 0, -32, -32, 0]]
def S42Q : Mat 16 6 := ofList 16 6 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]]
def S42B : Mat 16 6 := ofList 16 6 [[0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [2, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [2, 0, 0, 0, 0, 0], [2, 0, 0, 0, 0, 0], [6, 2, 2, 0, 2, 0], [0, 0, 0, 0, 0, 0], [2, 0, 0, 0, 0, 0], [2, 0, 0, 0, 0, 0], [6, 2, 2, 0, 0, 2], [2, 0, 0, 0, 0, 0], [6, 2, 0, 0, 2, 2], [6, 0, 2, 0, 2, 2], [14, 6, 6, 2, 6, 6]]
def S42C : Mat 6 16 := ofList 6 16 [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0]]

def S43Pc : Mat 2 16 := ofList 2 16 [[0, 0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, -36, 0, 0, 0, 0, 0, 0, 0, 6]]
def S43Q : Mat 16 2 := ofList 16 2 [[1, 0], [0, 1], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0]]
def S43B : Mat 16 2 := ofList 16 2 [[0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [6, 0], [0, 0], [0, 0], [0, 0], [6, 0], [0, 0], [6, 0], [6, 0], [36, 6]]
def S43C : Mat 2 16 := ofList 2 16 [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 1, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0]]

def S44Pc : Mat 1 16 := ofList 1 16 [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]]
def S44Q : Mat 16 1 := ofList 16 1 [[1], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0]]
def S44B : Mat 16 1 := ofList 16 1 [[0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [24]]
def S44C : Mat 1 16 := ofList 1 16 [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]

def Sym0Pc : Mat 10 16 := ofList 10 16 [[8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 16, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 16, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8]]
def Sym0Q : Mat 16 10 := ofList 16 10 [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]]
def Sym0B : Mat 16 10 := ofList 16 10 [[2, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 2, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 1, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 2, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 1, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 2]]
def Sym0C : Mat 10 16 := ofList 10 16 [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]]

def Sym1Pc : Mat 6 16 := ofList 6 16 [[0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, -8, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, -8, 0, 16, 0, -8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 8, 0, -32, 0, 8, 0, 0, 0, 0, 0, 16, 0, 0, 0, 0], [0, 0, 0, 8, 0, -8, 0, 8, 0, 0, 0, -8, 0, 0, 0, 0], [0, 0, 0, 8, 0, 0, 0, -8, 0, 0, 0, -8, 0, 0, 0, 8]]
def Sym1Q : Mat 16 6 := ofList 16 6 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]]
def Sym1B : Mat 16 6 := ofList 16 6 [[0, 0, 0, 0, 0, 0], [2, 0, 0, 0, 0, 0], [2, 0, 0, 0, 0, 0], [2, 1, 1, 0, 0, 0], [2, 0, 0, 0, 0, 0], [2, 2, 0, 0, 0, 0], [2, 1, 1, 0, 0, 0], [2, 2, 1, 1, 2, 0], [2, 0, 0, 0, 0, 0], [2, 1, 1, 0, 0, 0], [2, 0, 2, 0, 0, 0], [2, 1, 2, 1, 0, 0], [2, 1, 1, 0, 0, 0], [2, 2, 1, 1, 2, 0], [2, 1, 2, 1, 0, 0], [2, 2, 2, 2, 2, 2]]
def Sym1C : Mat 6 16 := ofList 6 16 [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 2, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0]]

def Sym2Pc : Mat 4 16 := ofList 4 16 [[0, 0, 0, 48, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, -96, 0, 0, 0, 64, 0, 0, 0, -32, 0, 0, 0, 0], [0, 0, 0, -96, 0, 0, 0, -32, 0, 0, 0, 64, 0, 0, 0, 0], [0, 0, 0, 240, 0, 0, 0, -96, 0, 0, 0, -96, 0, 0, 0, 48]]
def Sym2Q : Mat 16 4 := ofList 16 4 [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
def Sym2B : Mat 16 4 := ofList 16 4 [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [4, 0, 0, 0], [0, 0, 0, 0], [4, 0, 0, 0], [4, 0, 0, 0], [12, 4, 2, 0], [0, 0, 0, 0], [4, 0, 0, 0], [4, 0, 0, 0], [12, 2, 4, 0], [4, 0, 0, 0], [12, 4, 2, 0], [12, 2, 4, 0], [28, 12, 12, 4]]
def Sym2C : Mat 4 16 := ofList 4 16 [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0]]

def Sym3Pc : Mat 2 16 := ofList 2 16 [[0, 0, 0, 0, 0, 0, 0, 12, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, -72, 0, 0, 0, 0, 0, 0, 0, 12]]
def Sym3Q : Mat 16 2 := ofList 16 2 [[1, 0], [0, 1], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0]]
def Sym3B : Mat 16 2 := ofList 16 2 [[0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [12, 0], [0, 0], [0, 0], [0, 0], [12, 0], [0, 0], [12, 0], [12, 0], [72, 12]]
def Sym3C : Mat 2 16 := ofList 2 16 [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 1, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0]]

def Sym4Pc : Mat 1 16 := ofList 1 16 [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]]
def Sym4Q : Mat 16 1 := ofList 16 1 [[1], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0]]
def Sym4B : Mat 16 1 := ofList 16 1 [[0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [48]]
def Sym4C : Mat 1 16 := ofList 1 16 [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]

def Anti0Pc : Mat 6 16 := ofList 6 16 [[0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0]]
def Anti0Q : Mat 16 6 := ofList 16 6 [[0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]]
def Anti0B : Mat 16 6 := ofList 16 6 [[0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [-1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, -1, 0, 0, 0, 0], [0, 0, 0, -1, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1], [0, 0, -1, 0, 0, 0], [0, 0, 0, 0, -1, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 0, 0]]
def Anti0C : Mat 6 16 := ofList 6 16 [[0, 1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 1, 0, 0, -1, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, -1, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, -1, 0]]

def Anti1Pc : Mat 4 16 := ofList 4 16 [[0, 0, 0, -2, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, -2, 0, 0, -2, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 2, 0, 0, 0, -2, 0, 0, 0, -2, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 2, -2, 0, 0, 0, 2, 0, 0, 0, 0]]
def Anti1Q : Mat 16 4 := ofList 16 4 [[0, 0, 0, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
def Anti1B : Mat 16 4 := ofList 16 4 [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [1, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [-1, 1, 0, 0], [0, 1, 1, 1], [0, 0, 0, 0], [1, -1, 0, 0], [0, 0, 0, 0], [1, 0, 1, -1], [-1, -1, 0, 0], [0, -1, -1, -1], [-1, 0, -1, 1], [0, 0, 0, 0]]
def Anti1C : Mat 4 16 := ofList 4 16 [[0, 1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 1, 0, 0, -1, 0, 0, 0, 0, 0, 0]]

def Anti2Pc : Mat 2 16 := ofList 2 16 [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -2, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, -2, 0, 0, 0, 0, 0, 0, 0, 0]]
def Anti2Q : Mat 16 2 := ofList 16 2 [[0, 0], [1, 0], [0, 1], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0]]
def Anti2B : Mat 16 2 := ofList 16 2 [[0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 2], [0, 0], [0, 0], [0, 0], [2, 0], [0, 0], [0, -2], [-2, 0], [0, 0]]
def Anti2C : Mat 2 16 := ofList 2 16 [[0, 1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0]]

/-- rank ((S2 − 1)^1) = 2: a nonsingular 2 × 2 minor and a factorisation through 2 columns. -/
theorem rank_S2_1 :
    (∀ i l, mmul (mmul S21Pc (mpow nilS2 1)) S21Q i l = if i = l then 1 else 0) ∧
    (∀ i l, mmul S21B S21C i l = 1 * (mpow nilS2 1) i l) := by
  constructor <;> decide +kernel

/-- rank ((S2 − 1)^2) = 1: a nonsingular 1 × 1 minor and a factorisation through 1 columns. -/
theorem rank_S2_2 :
    (∀ i l, mmul (mmul S22Pc (mpow nilS2 2)) S22Q i l = if i = l then 2 else 0) ∧
    (∀ i l, mmul S22B S22C i l = 1 * (mpow nilS2 2) i l) := by
  constructor <;> decide +kernel

/-- rank ((S4 − 1)^1) = 10: a nonsingular 10 × 10 minor and a factorisation through 10 columns. -/
theorem rank_S4_1 :
    (∀ i l, mmul (mmul S41Pc (mpow nilS4 1)) S41Q i l = if i = l then 4 else 0) ∧
    (∀ i l, mmul S41B S41C i l = 1 * (mpow nilS4 1) i l) := by
  constructor <;> decide +kernel

/-- rank ((S4 − 1)^2) = 6: a nonsingular 6 × 6 minor and a factorisation through 6 columns. -/
theorem rank_S4_2 :
    (∀ i l, mmul (mmul S42Pc (mpow nilS4 2)) S42Q i l = if i = l then -192 else 0) ∧
    (∀ i l, mmul S42B S42C i l = 1 * (mpow nilS4 2) i l) := by
  constructor <;> decide +kernel

/-- rank ((S4 − 1)^3) = 2: a nonsingular 2 × 2 minor and a factorisation through 2 columns. -/
theorem rank_S4_3 :
    (∀ i l, mmul (mmul S43Pc (mpow nilS4 3)) S43Q i l = if i = l then 36 else 0) ∧
    (∀ i l, mmul S43B S43C i l = 1 * (mpow nilS4 3) i l) := by
  constructor <;> decide +kernel

/-- rank ((S4 − 1)^4) = 1: a nonsingular 1 × 1 minor and a factorisation through 1 columns. -/
theorem rank_S4_4 :
    (∀ i l, mmul (mmul S44Pc (mpow nilS4 4)) S44Q i l = if i = l then 24 else 0) ∧
    (∀ i l, mmul S44B S44C i l = 1 * (mpow nilS4 4) i l) := by
  constructor <;> decide +kernel

/-- rank ((S4 − 1)^0) on the symmetric part = 10: a nonsingular 10 × 10 minor and a factorisation through 10 columns. -/
theorem rank_Sym_0 :
    (∀ i l, mmul (mmul Sym0Pc (mmul (mpow nilS4 0) symProj)) Sym0Q i l = if i = l then 16 else 0) ∧
    (∀ i l, mmul Sym0B Sym0C i l = 1 * (mmul (mpow nilS4 0) symProj) i l) := by
  constructor <;> decide +kernel

/-- rank ((S4 − 1)^1) on the symmetric part = 6: a nonsingular 6 × 6 minor and a factorisation through 6 columns. -/
theorem rank_Sym_1 :
    (∀ i l, mmul (mmul Sym1Pc (mmul (mpow nilS4 1) symProj)) Sym1Q i l = if i = l then 16 else 0) ∧
    (∀ i l, mmul Sym1B Sym1C i l = 1 * (mmul (mpow nilS4 1) symProj) i l) := by
  constructor <;> decide +kernel

/-- rank ((S4 − 1)^2) on the symmetric part = 4: a nonsingular 4 × 4 minor and a factorisation through 4 columns. -/
theorem rank_Sym_2 :
    (∀ i l, mmul (mmul Sym2Pc (mmul (mpow nilS4 2) symProj)) Sym2Q i l = if i = l then 192 else 0) ∧
    (∀ i l, mmul Sym2B Sym2C i l = 1 * (mmul (mpow nilS4 2) symProj) i l) := by
  constructor <;> decide +kernel

/-- rank ((S4 − 1)^3) on the symmetric part = 2: a nonsingular 2 × 2 minor and a factorisation through 2 columns. -/
theorem rank_Sym_3 :
    (∀ i l, mmul (mmul Sym3Pc (mmul (mpow nilS4 3) symProj)) Sym3Q i l = if i = l then 144 else 0) ∧
    (∀ i l, mmul Sym3B Sym3C i l = 1 * (mmul (mpow nilS4 3) symProj) i l) := by
  constructor <;> decide +kernel

/-- rank ((S4 − 1)^4) on the symmetric part = 1: a nonsingular 1 × 1 minor and a factorisation through 1 columns. -/
theorem rank_Sym_4 :
    (∀ i l, mmul (mmul Sym4Pc (mmul (mpow nilS4 4) symProj)) Sym4Q i l = if i = l then 48 else 0) ∧
    (∀ i l, mmul Sym4B Sym4C i l = 1 * (mmul (mpow nilS4 4) symProj) i l) := by
  constructor <;> decide +kernel

/-- rank ((S4 − 1)^0) on the antisymmetric part = 6: a nonsingular 6 × 6 minor and a factorisation through 6 columns. -/
theorem rank_Anti_0 :
    (∀ i l, mmul (mmul Anti0Pc (mmul (mpow nilS4 0) antiProj)) Anti0Q i l = if i = l then 1 else 0) ∧
    (∀ i l, mmul Anti0B Anti0C i l = 1 * (mmul (mpow nilS4 0) antiProj) i l) := by
  constructor <;> decide +kernel

/-- rank ((S4 − 1)^1) on the antisymmetric part = 4: a nonsingular 4 × 4 minor and a factorisation through 4 columns. -/
theorem rank_Anti_1 :
    (∀ i l, mmul (mmul Anti1Pc (mmul (mpow nilS4 1) antiProj)) Anti1Q i l = if i = l then -4 else 0) ∧
    (∀ i l, mmul Anti1B Anti1C i l = 1 * (mmul (mpow nilS4 1) antiProj) i l) := by
  constructor <;> decide +kernel

/-- rank ((S4 − 1)^2) on the antisymmetric part = 2: a nonsingular 2 × 2 minor and a factorisation through 2 columns. -/
theorem rank_Anti_2 :
    (∀ i l, mmul (mmul Anti2Pc (mmul (mpow nilS4 2) antiProj)) Anti2Q i l = if i = l then -4 else 0) ∧
    (∀ i l, mmul Anti2B Anti2C i l = 1 * (mmul (mpow nilS4 2) antiProj) i l) := by
  constructor <;> decide +kernel

/-- Reading the ranks: `S₂ − 1` has ranks `4, 2, 1, 0` (chains `3 + 1`); `S₄ − 1` has ranks
    `16, 10, 6, 2, 1, 0` (chains `5 + 3 + 3 + 3 + 1 + 1`); on the symmetric 10 the ranks are
    `10, 6, 4, 2, 1, 0` (`5 + 3 + 1 + 1`) and on the antisymmetric 6 they are `6, 4, 2, 0` (`3 + 3`).
    The chain count of length at least `j` is `r_{j−1} − r_j`. -/
theorem chain_lengths :
    (4 - 2 = 2 ∧ 2 - 1 = 1 ∧ 1 - 0 = 1) ∧
    (16 - 10 = 6 ∧ 10 - 6 = 4 ∧ 6 - 2 = 4 ∧ 2 - 1 = 1 ∧ 1 - 0 = 1) ∧
    (1 + (3 + 1) + (5 + 3 + 3 + 3 + 1 + 1) = 21) ∧ (5 + 3 + 1 + 1 = 10) ∧ (3 + 3 = 6) := by decide

/-! ## Theorem 7: the tetrad frame -/

/-- The Hadamard tetrad frame: a row of ones over the TetA corners
    `(1,1,1), (1,−1,−1), (−1,1,−1), (−1,−1,1)`. -/
def eFrame : Mat 4 4 := ofList 4 4 [[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]]
def Rswap : Mat 4 4 := ofList 4 4 [[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]]
def etaM : Mat 4 4 := ofList 4 4 [[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]]
def Jm : Mat 4 4 := fun _ _ => 1

theorem tetrad_frame :
    (∀ i j, mmul Rswap H4 i j = eFrame i j) ∧
    (∀ i j, mmul Rswap (mmul (mmul S2 D4) (transp S2)) i j = eFrame i j) ∧
    (∀ i j, mmul (transp eFrame) (mmul etaM eFrame) i j = 2 * Jm i j - 4 * eye 4 i j) ∧
    (∀ i j, 2 * Jm i j - 4 * eye 4 i j = Jm i j - (4 * eye 4 i j - Jm i j)) := by decide +kernel

/-! ## Theorem 8: a Newman–Penrose null tetrad -/

/-- Gaussian integers as pairs `(re, im)`. -/
structure GI where
  re : Int
  im : Int
deriving DecidableEq

def GI.mul (p q : GI) : GI := ⟨p.re * q.re - p.im * q.im, p.re * q.im + p.im * q.re⟩
def GI.add (p q : GI) : GI := ⟨p.re + q.re, p.im + q.im⟩
def GI.neg (p : GI) : GI := ⟨-p.re, -p.im⟩
def gi (r : Int) : GI := ⟨r, 0⟩

/-- Leg `(a, b)` of `H₂ ⊗ H₂` read as the matrix `X = h_a h_bᵀ`. -/
def hcol (a : Fin 2) (i : Fin 2) : Int := H2 i a
def leg (a b : Fin 2) : Mat 2 2 := fun i j => hcol a i * hcol b j

/-- `x^μ = ½ tr(σ_μ X)` for real `X`: `x⁰ = (X₀₀+X₁₁)/2`, `x¹ = (X₀₁+X₁₀)/2`,
    `x² = i(X₀₁−X₁₀)/2`, `x³ = (X₀₀−X₁₁)/2`. -/
def comps (X : Mat 2 2) : Fin 4 → GI := fun μ =>
  match μ.val with
  | 0 => gi ((X 0 0 + X 1 1) / 2)
  | 1 => gi ((X 0 1 + X 1 0) / 2)
  | 2 => ⟨0, (X 0 1 - X 1 0) / 2⟩
  | _ => gi ((X 0 0 - X 1 1) / 2)

/-- The complex bilinear Minkowski product with signature `(+,−,−,−)`. -/
def mink (p q : Fin 4 → GI) : GI :=
  (GI.mul (p 0) (q 0)).add ((GI.mul (p 1) (q 1)).add ((GI.mul (p 2) (q 2)).add (GI.mul (p 3) (q 3)))).neg

def lV : Fin 4 → GI := comps (leg 0 0)
def mV : Fin 4 → GI := comps (leg 0 1)
def mbV : Fin 4 → GI := comps (leg 1 0)
def nV : Fin 4 → GI := comps (leg 1 1)

theorem null_tetrad :
    -- every leg has det X = 0 and the components are exact (all entries even)
    (∀ a b, leg a b 0 0 * leg a b 1 1 - leg a b 0 1 * leg a b 1 0 = 0) ∧
    (∀ a b, (leg a b 0 0 + leg a b 1 1) % 2 = 0 ∧ (leg a b 0 1 + leg a b 1 0) % 2 = 0 ∧
      (leg a b 0 1 - leg a b 1 0) % 2 = 0 ∧ (leg a b 0 0 - leg a b 1 1) % 2 = 0) ∧
    -- l = (1, 1, 0, 0), n = (1, −1, 0, 0), m = (0, 0, −i, 1), m̄ = (0, 0, i, 1)
    (lV 0 = gi 1 ∧ lV 1 = gi 1 ∧ lV 2 = gi 0 ∧ lV 3 = gi 0) ∧
    (nV 0 = gi 1 ∧ nV 1 = gi (-1) ∧ nV 2 = gi 0 ∧ nV 3 = gi 0) ∧
    (mV 0 = gi 0 ∧ mV 1 = gi 0 ∧ mV 2 = ⟨0, -1⟩ ∧ mV 3 = gi 1) ∧
    (mbV 0 = gi 0 ∧ mbV 1 = gi 0 ∧ mbV 2 = ⟨0, 1⟩ ∧ mbV 3 = gi 1) ∧
    -- l·n = 2, m·m̄ = −2, every other product 0
    mink lV nV = gi 2 ∧ mink mV mbV = gi (-2) ∧
    mink lV lV = gi 0 ∧ mink nV nV = gi 0 ∧ mink mV mV = gi 0 ∧ mink mbV mbV = gi 0 ∧
    mink lV mV = gi 0 ∧ mink lV mbV = gi 0 ∧ mink nV mV = gi 0 ∧ mink nV mbV = gi 0 := by
  decide +kernel

/-- The Hadamard combinations `l ± n`, `m + m̄`, `i(m − m̄)` are `2t, 2x, 2z, 2y`. -/
theorem hadamard_combinations (μ : Fin 4) :
    (lV μ).add (nV μ) = gi (if μ = 0 then 2 else 0) ∧
    (lV μ).add (nV μ).neg = gi (if μ = 1 then 2 else 0) ∧
    (mV μ).add (mbV μ) = gi (if μ = 3 then 2 else 0) ∧
    GI.mul ⟨0, 1⟩ ((mV μ).add (mbV μ).neg) = gi (if μ = 2 then 2 else 0) := by
  revert μ; decide +kernel

end GNullRotation

#print axioms GNullRotation.lt_comm_mul
#print axioms GNullRotation.S2_is_A_tensor_A
#print axioms GNullRotation.S4_is_A_tensor4
#print axioms GNullRotation.S4_lucas
#print axioms GNullRotation.S2_exp
#print axioms GNullRotation.S4_exp
#print axioms GNullRotation.traces_and_areas
#print axioms GNullRotation.Ms_traces
#print axioms GNullRotation.Ms_triangular
#print axioms GNullRotation.S4_invertible
#print axioms GNullRotation.S2_vec
#print axioms GNullRotation.LamA_represents_S2
#print axioms GNullRotation.LamA_null_rotation
#print axioms GNullRotation.LamA_fixed_plane
#print axioms GNullRotation.lorU_y_axis
#print axioms GNullRotation.hadamard_factorisation
#print axioms GNullRotation.hadamard_half_turn
#print axioms GNullRotation.middle_factor_boost
#print axioms GNullRotation.tensor_block_even
#print axioms GNullRotation.field_origin_state
#print axioms GNullRotation.parity_is_not_tetB
#print axioms GNullRotation.characters
#print axioms GNullRotation.trace_is_square
#print axioms GNullRotation.nilpotency_indices
#print axioms GNullRotation.S4_commutes_with_exchange
#print axioms GNullRotation.rank_S2_1
#print axioms GNullRotation.rank_S2_2
#print axioms GNullRotation.rank_S4_1
#print axioms GNullRotation.rank_S4_2
#print axioms GNullRotation.rank_S4_3
#print axioms GNullRotation.rank_S4_4
#print axioms GNullRotation.rank_Sym_0
#print axioms GNullRotation.rank_Sym_1
#print axioms GNullRotation.rank_Sym_2
#print axioms GNullRotation.rank_Sym_3
#print axioms GNullRotation.rank_Sym_4
#print axioms GNullRotation.rank_Anti_0
#print axioms GNullRotation.rank_Anti_1
#print axioms GNullRotation.rank_Anti_2
#print axioms GNullRotation.chain_lengths
#print axioms GNullRotation.tetrad_frame
#print axioms GNullRotation.null_tetrad
#print axioms GNullRotation.hadamard_combinations

