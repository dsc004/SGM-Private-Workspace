import Mathlib
set_option autoImplicit false
theorem BSD_L06 (c e u B A : ℝ) (he : 0 ≤ e) (heB : e ≤ B) (hu : abs u ≤ A) (hA : 0 ≤ A) :
    abs ((1+e)*(c+u)-c) ≤ abs c * B+(1+B)*A := by
  rw [show (1+e)*(c+u)-c = c*e+(1+e)*u by ring]
  calc
    abs (c*e+(1+e)*u) ≤ abs (c*e) + abs ((1+e)*u) := abs_add_le _ _
    _ = abs c * e+(1+e)*abs u := by
      rw [abs_mul, abs_mul, abs_of_nonneg he, abs_of_nonneg (by linarith : 0 ≤ 1+e)]
    _ ≤ abs c * B+(1+B)*A := by
      exact add_le_add (mul_le_mul_of_nonneg_left heB (abs_nonneg c))
        (mul_le_mul (by linarith) hu (abs_nonneg u) (by linarith))
#print axioms BSD_L06
