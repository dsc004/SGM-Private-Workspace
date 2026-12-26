import Mathlib
set_option autoImplicit false
theorem RH_L01 (x : ℝ) : (1/2+x)*(1/2-x) = 1/4-x^2 := by ring
#print axioms RH_L01
