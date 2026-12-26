import Mathlib
set_option autoImplicit false
theorem RH_L03 (x w : ℝ) (hw : 0 < w) (h : x^2*w = 0) : x = 0 := by
  rcases mul_eq_zero.mp h with hx | hw0
  · rw [pow_two] at hx
    rcases mul_eq_zero.mp hx with h | h <;> exact h
  · exact (ne_of_gt hw hw0).elim
#print axioms RH_L03
