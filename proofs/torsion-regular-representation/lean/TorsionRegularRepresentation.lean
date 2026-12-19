/-! # Torsion as the regular representation of S₄ (Proof 5)

Lean formalisation of the finite statements of *The Torsion Sector as the Regular
Representation of S₄*. Every check is a kernel `decide` proof over an explicit model:
labels are `Fin 4`, a torsion tensor is a function `t a b c`, antisymmetric in `b, c`,
and a permutation acts by `(σ·t)(σa, σb, σc) = t(a, b, c)`. No native code is used.
See `../LEAN_AUDIT.md` for what is and is not covered.
-/

namespace TorsionRegularRepresentation

set_option maxRecDepth 8192
set_option maxHeartbeats 0

abbrev L := Fin 4

/-- A finite sum over `Fin n`, defined by structural recursion so the kernel can evaluate it. -/
def sumF : (n : Nat) → (Fin n → Int) → Int
  | 0, _ => 0
  | n+1, f => sumF n (fun i => f i.castSucc) + f (Fin.last n)

/-! ## 1. The 24 permutations of the legs -/

/-- The permutations of `Fin 4` in lexicographic order; index `0` is the identity. -/
def permTab : List (List Nat) :=
  [[0, 1, 2, 3],
  [0, 1, 3, 2],
  [0, 2, 1, 3],
  [0, 2, 3, 1],
  [0, 3, 1, 2],
  [0, 3, 2, 1],
  [1, 0, 2, 3],
  [1, 0, 3, 2],
  [1, 2, 0, 3],
  [1, 2, 3, 0],
  [1, 3, 0, 2],
  [1, 3, 2, 0],
  [2, 0, 1, 3],
  [2, 0, 3, 1],
  [2, 1, 0, 3],
  [2, 1, 3, 0],
  [2, 3, 0, 1],
  [2, 3, 1, 0],
  [3, 0, 1, 2],
  [3, 0, 2, 1],
  [3, 1, 0, 2],
  [3, 1, 2, 0],
  [3, 2, 0, 1],
  [3, 2, 1, 0]]

def perm (p : Fin 24) (i : L) : L :=
  ⟨((permTab.getD p.val []).getD i.val 0) % 4, Nat.mod_lt _ (by decide)⟩

def inv (p : Fin 24) (i : L) : L :=
  if perm p 0 = i then 0 else if perm p 1 = i then 1 else if perm p 2 = i then 2 else 3

theorem perm_inv (p : Fin 24) (i : L) : perm p (inv p i) = i := by
  revert p i; decide +kernel

theorem inv_perm (p : Fin 24) (i : L) : inv p (perm p i) = i := by
  revert p i; decide +kernel

/-- The table lists 24 distinct injective maps, so it is all of `S₄`. -/
theorem perm_injective (p : Fin 24) (i j : L) : perm p i = perm p j → i = j := by
  revert p i j; decide +kernel

theorem perm_distinct (p q : Fin 24) : (∀ i, perm p i = perm q i) → p = q := by
  revert p q; decide +kernel

theorem perm_complete (a b c d : L) (h : a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d) :
    ∃ p : Fin 24, perm p 0 = a ∧ perm p 1 = b ∧ perm p 2 = c ∧ perm p 3 = d := by
  revert a b c d; decide +kernel

/-- Composition inside the table. -/
def comp (p q : Fin 24) : Fin 24 :=
  ((List.finRange 24).find? (fun r => decide (∀ i, perm r i = perm p (perm q i)))).getD 0

theorem perm_comp (p q : Fin 24) (i : L) : perm (comp p q) i = perm p (perm q i) := by
  revert p q i; decide +kernel

theorem perm_id (i : L) : perm 0 i = i := by revert i; decide +kernel

/-- Sign of a permutation, by counting inversions. -/
def sgn (p : Fin 24) : Int :=
  let inv2 := fun (i j : L) => if i.val < j.val ∧ (perm p j).val < (perm p i).val then 1 else 0
  if (sumF 4 fun i => sumF 4 fun j => inv2 i j) % 2 = 0 then 1 else -1

/-! ## 2. Tensors and the action -/

abbrev Tensor := L → L → L → Int

def act (p : Fin 24) (t : Tensor) : Tensor := fun a b c => t (inv p a) (inv p b) (inv p c)

theorem inv_comp (p q : Fin 24) (i : L) : inv (comp p q) i = inv q (inv p i) := by
  revert p q i; decide +kernel

/-- The action is a left action of the group: `σ(τ t) = (στ) t`. -/
theorem act_comp (p q : Fin 24) (t : Tensor) (a b c : L) :
    act p (act q t) a b c = act (comp p q) t a b c := by
  simp only [act, inv_comp]

/-- `t_{a;bc} = f_a ⊗ f_b ∧ f_c`, antisymmetric in the last two slots. -/
def bt (a b c : L) : Tensor := fun x y z =>
  if x = a ∧ y = b ∧ z = c then 1 else if x = a ∧ y = c ∧ z = b then -1 else 0

/-- The twelve incident and twelve non-incident basis vectors, `b < c`. -/
def pairB (j : Fin 6) : L := match j.val with | 0 | 1 | 2 => 0 | 3 | 4 => 1 | _ => 2
def pairC (j : Fin 6) : L := match j.val with | 0 => 1 | 1 => 2 | 2 => 3 | 3 => 2 | 4 => 3 | _ => 3

def kA (k : Fin 24) : L := ⟨k.val / 6, by omega⟩
def kJ (k : Fin 24) : Fin 6 := ⟨k.val % 6, Nat.mod_lt _ (by decide)⟩
def basis (k : Fin 24) : Tensor := bt (kA k) (pairB (kJ k)) (pairC (kJ k))
def coord (t : Tensor) (k : Fin 24) : Int := t (kA k) (pairB (kJ k)) (pairC (kJ k))
def incident (k : Fin 24) : Bool := kA k = pairB (kJ k) || kA k = pairC (kJ k)

theorem basis_coord (k l : Fin 24) : coord (basis k) l = if k = l then 1 else 0 := by
  revert k l; decide +kernel

theorem incident_count :
    sumF 24 (fun k => if incident k then 1 else 0) = 12 := by decide +kernel

/-! ## 3. Lemma: two orbits, and the stabiliser `H = ⟨(23)⟩` -/

/-- Index of the transposition `(23)` in the table. -/
def tau : Fin 24 := 1

theorem tau_is_23 : perm tau 0 = 0 ∧ perm tau 1 = 1 ∧ perm tau 2 = 3 ∧ perm tau 3 = 2 := by
  decide +kernel

theorem tau_fixes_t001 (a b c : L) : act tau (bt 0 0 1) a b c = bt 0 0 1 a b c := by
  revert a b c; decide +kernel

theorem tau_negates_t023 (a b c : L) : act tau (bt 0 2 3) a b c = -bt 0 2 3 a b c := by
  revert a b c; decide +kernel

/-- The stabiliser of the line of `t_{0;01}` is `{e, (23)}`. -/
theorem stab_t001 (p : Fin 24) :
    ((∀ a b c, act p (bt 0 0 1) a b c = bt 0 0 1 a b c) ∨
     (∀ a b c, act p (bt 0 0 1) a b c = -bt 0 0 1 a b c)) ↔ (p = 0 ∨ p = tau) := by
  revert p; decide +kernel

/-- The stabiliser of the line of `t_{0;23}` is `{e, (23)}`. -/
theorem stab_t023 (p : Fin 24) :
    ((∀ a b c, act p (bt 0 2 3) a b c = bt 0 2 3 a b c) ∨
     (∀ a b c, act p (bt 0 2 3) a b c = -bt 0 2 3 a b c)) ↔ (p = 0 ∨ p = tau) := by
  revert p; decide +kernel

/-- Every incident basis vector lies, up to sign, in the orbit of `t_{0;01}`, and every
    non-incident one in the orbit of `t_{0;23}`; no orbit mixes the two families. -/
theorem two_orbits (k : Fin 24) :
    (incident k = true → ∃ p : Fin 24, ∃ neg : Bool,
        ∀ a b c, act p (bt 0 0 1) a b c = (if neg then -1 else 1) * basis k a b c) ∧
    (incident k = false → ∃ p : Fin 24, ∃ neg : Bool,
        ∀ a b c, act p (bt 0 2 3) a b c = (if neg then -1 else 1) * basis k a b c) := by
  revert k; decide +kernel

/-! ## 4. Theorem 1: the regular representation -/

def xi : Tensor := fun a b c => bt 0 0 1 a b c + bt 0 2 3 a b c

/-- Row `p` of the 24 × 24 matrix: the coordinates of `σ_p ξ`. -/
def Mx (p : Fin 24) (k : Fin 24) : Int := coord (act p xi) k

def Ntab : List (List Int) :=
  [[1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, -1],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1]]

def Nx (k : Fin 24) (p : Fin 24) : Int := (Ntab.getD k.val []).getD p.val 0

/-- `N · M = 2 I`: twice every basis vector is an integer combination of the vectors
    `σξ`, so the 24 vectors `σξ` span the 24-dimensional torsion sector and are a basis. -/
theorem xi_orbit_spans (k l : Fin 24) :
    sumF 24 (fun p => Nx k p * Mx p l) = if k = l then 2 else 0 := by
  revert k l; decide +kernel

/-- The orbit vectors are also independent: `M · N = 2 I`. -/
theorem xi_orbit_independent (p q : Fin 24) :
    sumF 24 (fun k => Mx p k * Nx k q) = if p = q then 2 else 0 := by
  revert p q; decide +kernel

/-- `Φ(σ) = σξ` intertwines left multiplication: `Φ(ρσ) = ρ Φ(σ)`. -/
theorem phi_equivariant (r p : Fin 24) (a b c : L) :
    act (comp r p) xi a b c = act r (act p xi) a b c := (act_comp r p xi a b c).symm

/-- The sum and difference of `σξ` and `στξ` recover the two basis lines. -/
theorem xi_split (a b c : L) :
    xi a b c + act tau xi a b c = 2 * bt 0 0 1 a b c ∧
    xi a b c - act tau xi a b c = 2 * bt 0 2 3 a b c := by
  revert a b c; decide +kernel

/-! ## 5. Characters, Corollary 1 and Theorem 2 -/

/-- Number of fixed points, used to read off the conjugacy class. -/
def fixes (p : Fin 24) : Nat := sumF 4 (fun i => if perm p i = i then 1 else 0) |>.toNat

/-- Class index: 0 = e, 1 = (ab), 2 = (ab)(cd), 3 = (abc), 4 = (abcd). -/
def cls (p : Fin 24) : Nat :=
  if fixes p = 4 then 0 else if fixes p = 2 then 1 else if fixes p = 1 then 3
  else if sgn p = 1 then 2 else 4

/-- Character table of `S₄` on the classes e, (ab), (ab)(cd), (abc), (abcd). -/
def chiTriv (c : Nat) : Int := [1, 1, 1, 1, 1].getD c 0
def chiSgn  (c : Nat) : Int := [1, -1, 1, 1, -1].getD c 0
def chi22   (c : Nat) : Int := [2, 0, 2, -1, 0].getD c 0
def chiStd  (c : Nat) : Int := [3, 1, -1, 0, -1].getD c 0
def chiSStd (c : Nat) : Int := [3, -1, -1, 0, 1].getD c 0

theorem sgn_matches_class (p : Fin 24) : sgn p = chiSgn (cls p) := by revert p; decide +kernel

/-- Character of the torsion sector: the trace of `σ` on the 24 basis vectors. -/
def chiT (p : Fin 24) : Int := sumF 24 (fun k => coord (act p (basis k)) k)
def chiInc (p : Fin 24) : Int := sumF 24 (fun k => if incident k then coord (act p (basis k)) k else 0)
def chiNon (p : Fin 24) : Int := sumF 24 (fun k => if incident k then 0 else coord (act p (basis k)) k)

/-- The character of `T` is `(24, 0, 0, 0, 0)`: the regular character. -/
theorem chiT_regular (p : Fin 24) : chiT p = if p = 0 then 24 else 0 := by
  revert p; decide +kernel

/-- `χ_inc = (12, 2, 0, 0, 0)` and `χ_non = (12, −2, 0, 0, 0)`. -/
theorem chiInc_values (p : Fin 24) : chiInc p = [12, 2, 0, 0, 0].getD (cls p) 0 := by
  revert p; decide +kernel
theorem chiNon_values (p : Fin 24) : chiNon p = [12, -2, 0, 0, 0].getD (cls p) 0 := by
  revert p; decide +kernel

/-- `24 ×` the multiplicity of an irreducible character `ψ` in a character `χ`. -/
def mult24 (χ : Fin 24 → Int) (ψ : Nat → Int) : Int := sumF 24 (fun p => χ p * ψ (cls p))

/-- Corollary 1: each irreducible occurs in `T` with multiplicity equal to its dimension. -/
theorem corollary1_multiplicities :
    mult24 chiT chiTriv = 24 * 1 ∧ mult24 chiT chiSgn = 24 * 1 ∧ mult24 chiT chi22 = 24 * 2 ∧
    mult24 chiT chiStd = 24 * 3 ∧ mult24 chiT chiSStd = 24 * 3 := by decide +kernel

/-- The Christoffel sector `V ⊗ Sym²V`: basis `f_a ⊗ f_b f_c`, `b ≤ c` (40 vectors),
    permuted without signs. -/
def symPairB (j : Fin 10) : L := match j.val with
  | 0 | 1 | 2 | 3 => 0 | 4 | 5 | 6 => 1 | 7 | 8 => 2 | _ => 3
def symPairC (j : Fin 10) : L := match j.val with
  | 0 => 0 | 1 => 1 | 2 => 2 | 3 => 3 | 4 => 1 | 5 => 2 | 6 => 3 | 7 => 2 | 8 => 3 | _ => 3
def sbt (a b c : L) : Tensor := fun x y z =>
  if x = a ∧ ((y = b ∧ z = c) ∨ (y = c ∧ z = b)) then 1 else 0
def symA (k : Fin 40) : L := ⟨k.val / 10, by omega⟩
def symJ (k : Fin 40) : Fin 10 := ⟨k.val % 10, Nat.mod_lt _ (by decide)⟩
def chiC (p : Fin 24) : Int := sumF 40 (fun k =>
  act p (sbt (symA k) (symPairB (symJ k)) (symPairC (symJ k))) (symA k) (symPairB (symJ k)) (symPairC (symJ k)))

/-- Theorem 2, first part: `sgn` occurs exactly once in `T` and not at all in `C`. -/
theorem sgn_once_in_T_not_in_C :
    mult24 chiT chiSgn = 24 ∧ mult24 chiC chiSgn = 0 := by decide +kernel

/-- `ε_{abcd}`. -/
def eps (a b c d : L) : Int :=
  if a = b ∨ a = c ∨ a = d ∨ b = c ∨ b = d ∨ c = d then 0 else
  let inv2 := (if b.val < a.val then 1 else 0) + (if c.val < a.val then 1 else 0) +
    (if d.val < a.val then 1 else 0) + (if c.val < b.val then 1 else 0) +
    (if d.val < b.val then 1 else 0) + (if d.val < c.val then 1 else 0)
  if inv2 % 2 = 0 then 1 else -1

/-- `ω^a_{bc} = Σ_d ε_{abcd}`. -/
def omega : Tensor := fun a b c => sumF 4 (fun d => eps a b c d)

/-- Theorem 2, second part: `σω = sgn(σ) ω`, `ω ≠ 0`, `ω` is antisymmetric in `b, c`, and
    `ω` lies in the non-incident half. -/
theorem omega_sign (p : Fin 24) (a b c : L) : act p omega a b c = sgn p * omega a b c := by
  revert p a b c; decide +kernel

theorem omega_props :
    omega 0 1 2 ≠ 0 ∧ (∀ a b c, omega a b c = -omega a c b) ∧
    (∀ a b c, omega a b c ≠ 0 → a ≠ b ∧ a ≠ c ∧ b ≠ c) := by decide +kernel

/-! ## 6. Theorem 3: vector, axial and tensor parts (indices lowered by `|η| = I`) -/

/-- The vector part generated by the leg vector `f_d`: `δ^a_b v_c − δ^a_c v_b`. -/
def tv (d : L) : Tensor := fun a b c =>
  (if a = b ∧ c = d then 1 else 0) - (if a = c ∧ b = d then 1 else 0)

/-- The axial part generated by `f_d`: `ε_{abcd}`. -/
def tax (d : L) : Tensor := fun a b c => eps a b c d

/-- **Theorem 3 (the sign pattern is axial).** `ω` is the axial torsion `ε_{abcd} w^d` with
`w = (1,1,1,1)`, and it is totally antisymmetric. -/
theorem omega_is_axial :
    (∀ a b c, omega a b c = sumF 4 (fun d => tax d a b c)) ∧
      (∀ a b c, omega a b c = -omega b a c ∧ omega a b c = -omega a c b) := by
  refine ⟨fun a b c => rfl, ?_⟩
  decide +kernel

theorem tv_incident (d a b c : L) : tv d a b c ≠ 0 → (a = b ∨ a = c) := by
  revert d a b c; decide +kernel

theorem tax_nonincident (d a b c : L) : tax d a b c ≠ 0 → (a ≠ b ∧ a ≠ c ∧ b ≠ c) := by
  revert d a b c; decide +kernel

/-- `v ↦ T_v` is equivariant, and `w ↦ T_ax` is equivariant up to the sign of `σ`. -/
theorem tv_equivariant (p : Fin 24) (d a b c : L) : act p (tv d) a b c = tv (perm p d) a b c := by
  revert p d a b c; decide +kernel

theorem tax_equivariant (p : Fin 24) (d a b c : L) :
    act p (tax d) a b c = sgn p * tax (perm p d) a b c := by
  revert p d a b c; decide +kernel

/-- Character of `V` (fixed points) and of `sgn ⊗ V`. -/
def chiV (p : Fin 24) : Int := sumF 4 (fun i => if perm p i = i then 1 else 0)

theorem chiV_values (p : Fin 24) : chiV p = [4, 2, 0, 1, 0].getD (cls p) 0 := by
  revert p; decide +kernel

/-- Each half of the tensor part has character `(8, 0, 0, −1, 0)`, which is
    `[2,2] ⊕ std ⊕ (sgn ⊗ std)`. -/
theorem tensor_halves (p : Fin 24) :
    chiInc p - chiV p = [8, 0, 0, -1, 0].getD (cls p) 0 ∧
    chiNon p - sgn p * chiV p = [8, 0, 0, -1, 0].getD (cls p) 0 := by
  revert p; decide +kernel

def halfChi (p : Fin 24) : Int := chiInc p - chiV p

theorem tensor_half_decomposition :
    mult24 halfChi chiTriv = 0 ∧ mult24 halfChi chiSgn = 0 ∧ mult24 halfChi chi22 = 24 ∧
    mult24 halfChi chiStd = 24 ∧ mult24 halfChi chiSStd = 24 := by decide +kernel

/-- With the sign of `η` kept, lowering the first index by `η = diag(−1, 1, 1, 1)`, the axial
    tensor with lowered components `ε_{abc2}` is sent by `(01)` to one whose lowered components
    are not totally antisymmetric: `T_{013} = −1`, `T_{301} = +1`. -/
def etaD (a : L) : Int := if a = 0 then -1 else 1
def axUpper : Tensor := fun a b c => etaD a * eps a b c 2
def lowered (t : Tensor) : Tensor := fun a b c => etaD a * t a b c
def swap01 : Fin 24 := 6

theorem swap01_is_01 : perm swap01 0 = 1 ∧ perm swap01 1 = 0 ∧ perm swap01 2 = 2 ∧ perm swap01 3 = 3 := by
  decide +kernel

theorem axial_not_invariant_with_signed_eta :
    lowered (act swap01 axUpper) 0 1 3 = -1 ∧ lowered (act swap01 axUpper) 3 0 1 = 1 := by
  decide +kernel

/-! ## 7. Proposition: why four legs -/

def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1) * fact n

theorem four_legs_small :
    (∀ K : Fin 5, K.val * (K.val * (K.val - 1) / 2) = fact K.val ↔ (K.val = 2 ∨ K.val = 4)) := by
  decide +kernel

/-- For `K ≥ 5`, `K · K(K−1)/2 < K!`. -/
theorem four_legs_large (K : Nat) (h : 5 ≤ K) : K * (K * (K - 1) / 2) < fact K := by
  -- K·K(K−1)/2 ≤ K³/2, and K! grows faster: prove K * K * (K - 1) < 2 * fact K.
  have key : ∀ n, 5 ≤ n → n * n * (n - 1) < 2 * fact n := by
    intro n hn
    induction n with
    | zero => omega
    | succ m ih =>
      rcases Nat.lt_or_ge m 5 with hm | hm
      · have : m = 4 := by omega
        subst this; decide
      · have ih' := ih hm
        have hfact : fact (m+1) = (m+1) * fact m := rfl
        rw [hfact]
        have h1 : (m+1) * m ≤ m * m * (m - 1) := by
          have : m + 1 ≤ m * (m - 1) := by
            have : 4 ≤ m - 1 := by omega
            calc m + 1 ≤ m * 4 := by omega
              _ ≤ m * (m - 1) := Nat.mul_le_mul_left m this
          calc (m+1) * m = m * (m+1) := Nat.mul_comm _ _
            _ ≤ m * (m * (m-1)) := Nat.mul_le_mul_left m this
            _ = m * m * (m - 1) := by rw [Nat.mul_assoc]
        have h2 : (m+1) * (m+1) * (m+1-1) = (m+1) * ((m+1) * m) := by
          rw [Nat.add_sub_cancel, Nat.mul_assoc]
        rw [h2]
        have h3 : (m+1) * m < 2 * fact m := Nat.lt_of_le_of_lt h1 ih'
        calc (m+1) * ((m+1) * m) < (m+1) * (2 * fact m) :=
              Nat.mul_lt_mul_of_pos_left h3 (by omega)
          _ = 2 * ((m+1) * fact m) := by
              rw [← Nat.mul_assoc, Nat.mul_comm (m+1) 2, Nat.mul_assoc]
  have hk := key K h
  have : K * (K * (K - 1) / 2) ≤ K * K * (K - 1) / 2 := by
    rw [Nat.mul_assoc]; exact Nat.mul_div_le_mul_div_assoc K (K * (K - 1)) 2
  omega

/-- At `K = 2` the torsion sector has basis `t_{0;01}`, `t_{1;01}`; the transposition sends
    `t_{0;01}` to `t_{1;10} = −t_{1;01}`, so the character is `(2, 0)`: the regular character of
    `S₂`, and `dim T = 2 = 2!`. -/
abbrev T2 := Fin 2 → Fin 2 → Fin 2 → Int
def bt2 (a b c : Fin 2) : T2 := fun x y z =>
  if x = a ∧ y = b ∧ z = c then 1 else if x = a ∧ y = c ∧ z = b then -1 else 0
def swap2 (t : T2) : T2 := fun a b c => t (1 - a) (1 - b) (1 - c)

theorem two_legs_regular :
    (bt2 0 0 1 0 0 1 + bt2 1 0 1 1 0 1 = 2) ∧
    (swap2 (bt2 0 0 1) 0 0 1 + swap2 (bt2 1 0 1) 1 0 1 = 0) ∧
    (∀ a b c, swap2 (bt2 0 0 1) a b c = -bt2 1 0 1 a b c) := by decide +kernel

end TorsionRegularRepresentation

#print axioms TorsionRegularRepresentation.perm_inv
#print axioms TorsionRegularRepresentation.inv_perm
#print axioms TorsionRegularRepresentation.perm_injective
#print axioms TorsionRegularRepresentation.perm_distinct
#print axioms TorsionRegularRepresentation.perm_complete
#print axioms TorsionRegularRepresentation.perm_comp
#print axioms TorsionRegularRepresentation.perm_id
#print axioms TorsionRegularRepresentation.inv_comp
#print axioms TorsionRegularRepresentation.act_comp
#print axioms TorsionRegularRepresentation.basis_coord
#print axioms TorsionRegularRepresentation.incident_count
#print axioms TorsionRegularRepresentation.tau_is_23
#print axioms TorsionRegularRepresentation.tau_fixes_t001
#print axioms TorsionRegularRepresentation.tau_negates_t023
#print axioms TorsionRegularRepresentation.stab_t001
#print axioms TorsionRegularRepresentation.stab_t023
#print axioms TorsionRegularRepresentation.two_orbits
#print axioms TorsionRegularRepresentation.xi_orbit_spans
#print axioms TorsionRegularRepresentation.xi_orbit_independent
#print axioms TorsionRegularRepresentation.phi_equivariant
#print axioms TorsionRegularRepresentation.xi_split
#print axioms TorsionRegularRepresentation.sgn_matches_class
#print axioms TorsionRegularRepresentation.chiT_regular
#print axioms TorsionRegularRepresentation.chiInc_values
#print axioms TorsionRegularRepresentation.chiNon_values
#print axioms TorsionRegularRepresentation.corollary1_multiplicities
#print axioms TorsionRegularRepresentation.sgn_once_in_T_not_in_C
#print axioms TorsionRegularRepresentation.omega_sign
#print axioms TorsionRegularRepresentation.omega_props
#print axioms TorsionRegularRepresentation.tv_incident
#print axioms TorsionRegularRepresentation.tax_nonincident
#print axioms TorsionRegularRepresentation.omega_is_axial
#print axioms TorsionRegularRepresentation.tv_equivariant
#print axioms TorsionRegularRepresentation.tax_equivariant
#print axioms TorsionRegularRepresentation.chiV_values
#print axioms TorsionRegularRepresentation.tensor_halves
#print axioms TorsionRegularRepresentation.tensor_half_decomposition
#print axioms TorsionRegularRepresentation.swap01_is_01
#print axioms TorsionRegularRepresentation.axial_not_invariant_with_signed_eta
#print axioms TorsionRegularRepresentation.four_legs_small
#print axioms TorsionRegularRepresentation.four_legs_large
#print axioms TorsionRegularRepresentation.two_legs_regular

