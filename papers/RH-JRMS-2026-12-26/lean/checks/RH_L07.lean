import Mathlib
set_option autoImplicit false
theorem RH_L07 (x : ℝ) (hx : 0 ≤ x) (h : x ≤ 1/2) : 2*x^2 ≤ x := by
  nlinarith [mul_nonneg hx (sub_nonneg.mpr h)]
#print axioms RH_L07
