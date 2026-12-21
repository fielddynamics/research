/-! ## Chapter 9 supplement. The four-corner inverse on any finite rectangle.
Indices in the difference name the lower corner, starting at zero. -/
namespace ShellReflectionObstruction.Grid

def delta (B : Nat → Nat → Int) (i j : Nat) : Int :=
  B (i+1) (j+1) - B i (j+1) - B (i+1) j + B i j

def sumTo (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => sumTo f n + f n

theorem row (B : Nat → Nat → Int) (i n : Nat) :
    sumTo (delta B i) n = B (i+1) n - B i n - B (i+1) 0 + B i 0 := by
  induction n with
  | zero => rw [sumTo]; omega
  | succ n ih => rw [sumTo, ih, delta]; omega

theorem inverse (B : Nat → Nat → Int) (m n : Nat) :
    B m n = B m 0 + B 0 n - B 0 0 +
      sumTo (fun i => sumTo (delta B i) n) m := by
  induction m with
  | zero => rw [sumTo]; omega
  | succ m ih =>
    rw [sumTo, row]
    omega

theorem prefix_zero (f : Nat → Int) (m : Nat) (h : ∀ i, i < m → f i = 0) :
    sumTo f m = 0 := by
  induction m with
  | zero => rfl
  | succ m ih =>
    rw [sumTo, h m (by omega), ih (fun i hi => h i (by omega)), Int.add_zero]

theorem kernel (B : Nat → Nat → Int) (m n : Nat) :
    (∀ i j, i < m → j < n → delta B i j = 0) ↔
      ∃ u v : Nat → Int, ∀ i j, i ≤ m → j ≤ n → B i j = u i + v j := by
  constructor
  · intro h
    refine ⟨fun i => B i 0, fun j => B 0 j - B 0 0, ?_⟩
    intro i j hi hj
    have H := inverse B i j
    rw [prefix_zero _ i (fun k hk =>
      prefix_zero _ j (fun l hl => h k l (by omega) (by omega)))] at H
    dsimp only
    omega
  · rintro ⟨u, v, h⟩ i j hi hj
    rw [delta, h (i+1) (j+1) hi hj, h i (j+1) (by omega) hj,
        h (i+1) j hi (by omega), h i j (by omega) (by omega)]
    omega

end ShellReflectionObstruction.Grid

#print axioms ShellReflectionObstruction.Grid.row
#print axioms ShellReflectionObstruction.Grid.inverse
#print axioms ShellReflectionObstruction.Grid.prefix_zero
#print axioms ShellReflectionObstruction.Grid.kernel
