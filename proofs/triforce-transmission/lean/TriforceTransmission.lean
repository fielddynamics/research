import Std

namespace TriforceTransmission
set_option maxHeartbeats 0
set_option maxRecDepth 16384

-- Labels 1,2,3 are p,q,r. Zero denotes the central tile.
def left (i : Fin 6) : Nat := [1,3,3,2,2,1][i.val]!
def right (i : Fin 6) : Nat := [2,2,1,1,3,3][i.val]!
def sa (i : Fin 6) : Fin 6 := [5,2,1,4,3,0][i.val]!
def sb (i : Fin 6) : Fin 6 := [1,0,3,2,5,4][i.val]!
-- Pullback indices for S_B S_A.
def u (i : Fin 6) := sa (sb i)
def opp (i : Fin 6) := i+3

theorem first_pairs : ∀ i j : Fin 6, (left i = left j ∧ i ≠ j) ↔ sa i = j := by decide +kernel
theorem second_pairs : ∀ i j : Fin 6, (right i = right j ∧ i ≠ j) ↔ sb i = j := by decide +kernel
theorem swaps : ∀ i : Fin 6, sa (sa i) = i ∧ sb (sb i) = i := by decide +kernel
theorem clock : ∀ i : Fin 6, u (u (u i)) = i ∧ u i ≠ i := by decide +kernel
theorem reversal : ∀ i : Fin 6, opp (u (opp i)) = u (u i) := by decide +kernel

theorem wedge (a b : Int) :
    (a ≥ b-a ∧ b-a ≥ -b) ↔ (b ≤ 2*a ∧ a ≤ 2*b) := by omega

-- Areas scaled by 18 in tile units.
def sector (a b : Nat) (i : Fin 6) : Nat :=
  if a = 0 then (if b = 0 then 2 else if b = right i then 1 else 0)
  else if a = left i then (if b = 0 then 1 else if b = right i then 4 else 0)
  else 0

def raw (a b : Nat) :=
  let f := sector a b
  f 0 + f 1 + f 2 + f 3 + f 4 + f 5

def w (a b : Nat) : Nat :=
  if a = 0 then (if b = 0 then 6 else 1)
  else if b = 0 then 1 else if a = b then 0 else 2

theorem assembly : ∀ a b : Fin 4, raw a.val b.val = 2 * w a.val b.val := by decide +kernel

def bond (a b : Nat) : Int :=
  Int.ofNat (w a b + (if a = b ∧ a ≠ 0 then 4 else 0))

theorem symmetry : ∀ a b : Fin 4, bond a.val b.val = bond b.val a.val := by decide +kernel

def applyRow (i : Nat) (x y z t : Int) :=
  bond i 0*x + bond i 1*y + bond i 2*z + bond i 3*t

theorem uniform : ∀ i : Fin 4, applyRow i.val 1 1 1 1 = 9 := by decide +kernel
theorem radial : ∀ i : Fin 4, applyRow i.val 3 (-1) (-1) (-1) =
    5 * (if i.val = 0 then 3 else -1) := by decide +kernel
theorem circulating : ∀ i : Fin 4,
    applyRow i.val 0 1 (-1) 0 = 2 * ([0,1,-1,0] : List Int)[i.val]! ∧
    applyRow i.val 0 0 1 (-1) = 2 * ([0,0,1,-1] : List Int)[i.val]! := by decide +kernel

def sample (x : Nat → Int) (i : Fin 6) := x (left i) - x (right i)

theorem midpoint (x : Nat → Int) : sample x (u 1) = -sample x (u 0) := by
  change x 1 - x 3 = -(x 3 - x 1)
  omega

theorem endpoints (x : Nat → Int) :
    sample x (u (u 1)) = -sample x 0 ∧ sample x (u (u 0)) = -sample x 1 := by
  change x 2 - x 1 = -(x 1 - x 2) ∧ x 2 - x 3 = -(x 3 - x 2)
  omega

def num (a b : Int) := 21*a*a + 13*b*b
def den (a b : Int) := a*a + b*b

theorem complement (a b : Int) :
    num a b + num (-b) (-a) = 34 * den a b := by
  unfold num den
  grind

def seed (k : Nat) : Int := if k = 1 then 0 else 1
def reads (f : Fin 6 → Fin 6) (t : Int) : Prop :=
  let a := sample seed (f 1)
  let b := sample seed (f 0)
  den a b > 0 ∧ num a b = t * den a b

theorem cycle_read : reads id 13 ∧ reads u 17 ∧ reads (u ∘ u) 21 ∧ reads (u ∘ u ∘ u) 13 := by
  unfold reads
  decide +kernel

end TriforceTransmission

#print axioms TriforceTransmission.first_pairs
#print axioms TriforceTransmission.second_pairs
#print axioms TriforceTransmission.swaps
#print axioms TriforceTransmission.clock
#print axioms TriforceTransmission.reversal
#print axioms TriforceTransmission.wedge
#print axioms TriforceTransmission.assembly
#print axioms TriforceTransmission.symmetry
#print axioms TriforceTransmission.uniform
#print axioms TriforceTransmission.radial
#print axioms TriforceTransmission.circulating
#print axioms TriforceTransmission.midpoint
#print axioms TriforceTransmission.endpoints
#print axioms TriforceTransmission.complement
#print axioms TriforceTransmission.cycle_read
