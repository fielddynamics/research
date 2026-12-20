import Std

namespace HexagonalAperture
set_option maxHeartbeats 0
set_option maxRecDepth 16384

-- x,y,z are barycentric numerators with denominator 3*n.
theorem overlap (n x : Int) :
    (0 ≤ x ∧ 0 ≤ 2*n-x) ↔ (-2*n ≤ 2*x-2*n ∧ 2*x-2*n ≤ 2*n) := by omega

theorem reflected_sum (n x y z : Int) (h : x+y+z = 3*n) :
    (2*n-x)+(2*n-y)+(2*n-z) = 3*n := by omega

theorem cuts (n x : Int) :
    (2*x > 3*n ↔ 2*x-2*n > n) ∧ (2*(2*n-x) > 3*n ↔ 2*x-2*n < -n) := by omega

theorem tip_lateral (n x : Int) (hn : 0 < n) (h : 2*n < x) : 3*n < 2*x := by omega

theorem corner (n x y z : Int) (hn : 0 < n) (h : x+y+z = 3*n)
    (hx : x = 0 ∨ x = 2*n) (hy : y = 0 ∨ y = 2*n) (hz : 0 ≤ z ∧ z ≤ 2*n) :
    z = n ∧ ((x = 0 ∧ y = 2*n) ∨ (y = 0 ∧ x = 2*n)) := by omega

-- First two barycentric coordinates in thirds.
def v (i : Fin 6) : Int × Int :=
  match i.val with
  | 0 => (2,0)
  | 1 => (1,0)
  | 2 => (0,1)
  | 3 => (0,2)
  | 4 => (1,2)
  | _ => (2,1)

def dist (a b : Int × Int) : Int :=
  let x := a.1-b.1
  let y := a.2-b.2
  x*x+x*y+y*y

theorem distinct : ∀ i j : Fin 6, v i = v j → i = j := by decide +kernel
theorem radius : ∀ i : Fin 6, dist (v i) (1,1) = 1 := by decide +kernel
theorem sides : ∀ i : Fin 6, dist (v i) (v (i+1)) = 1 := by decide +kernel

def cross (i : Fin 6) : Int :=
  let a := v i
  let b := v (i+1)
  (a.1-1)*(b.2-1)-(a.2-1)*(b.1-1)

theorem oriented_sectors : ∀ i : Fin 6, cross i = -1 := by decide +kernel
theorem area : 3 * (9 - 3 * 1) = 2 * 9 := by decide
theorem exposed : 4 * (36 / 4) = 9 * (36 / 9) := by decide

-- Half-edge 3*s. The selected face offsets have one negative component.
def off (i k : Fin 3) : Int := if i = k then -3 else 3
def faceA (i k : Fin 3) : Int := off i k - 1
def faceB (i k : Fin 3) : Int := 1 - off i k

theorem registration (a b s : Int) : a + s = b - s ↔ b - a = 2*s := by omega

theorem centroidOffset : ∀ k : Fin 3, off 0 k + off 1 k + off 2 k = 3 := by decide +kernel

theorem plane_and_inversion : ∀ i : Fin 3,
    faceA i 0 + faceA i 1 + faceA i 2 = 0 ∧
    ∀ k : Fin 3, faceB i k = -faceA i k := by decide +kernel

theorem corners3 : ∀ i k : Fin 3, (faceA i k + 1)^2 = 9 ∧
    (faceB i k - 1)^2 = 9 := by decide +kernel

def sqSide (i j : Fin 3) : Int :=
  (faceA i 0 - faceA j 0)^2 + (faceA i 1 - faceA j 1)^2 + (faceA i 2 - faceA j 2)^2

theorem face_metric : ∀ i j : Fin 3, i ≠ j → sqSide i j = 72 := by decide +kernel

-- d is the signed coordinate sum of an offset, w the apex weight,
-- s positive. The opposite sum is -d.
theorem support (s w d : Int) (hs : 0 < s) (hw : 0 ≤ w)
    (h : d = -(12*s*w)) : d ≤ 0 ∧ -d ≥ 0 ∧ (d = 0 ↔ w = 0) := by
  by_cases hz : w = 0
  · subst w
    simp at h
    omega
  · have ht : 0 < 12*s*w := Int.mul_pos (by omega) (by omega)
    omega

theorem cube_interval (s x : Int) :
    ((-4*s ≤ x ∧ x ≤ 2*s) ∧ (-2*s ≤ x ∧ x ≤ 4*s)) ↔
    (-2*s ≤ x ∧ x ≤ 2*s) := by omega

end HexagonalAperture

#print axioms HexagonalAperture.overlap
#print axioms HexagonalAperture.reflected_sum
#print axioms HexagonalAperture.cuts
#print axioms HexagonalAperture.tip_lateral
#print axioms HexagonalAperture.corner
#print axioms HexagonalAperture.distinct
#print axioms HexagonalAperture.radius
#print axioms HexagonalAperture.sides
#print axioms HexagonalAperture.oriented_sectors
#print axioms HexagonalAperture.area
#print axioms HexagonalAperture.exposed
#print axioms HexagonalAperture.registration
#print axioms HexagonalAperture.centroidOffset
#print axioms HexagonalAperture.plane_and_inversion
#print axioms HexagonalAperture.corners3
#print axioms HexagonalAperture.face_metric
#print axioms HexagonalAperture.support
#print axioms HexagonalAperture.cube_interval
