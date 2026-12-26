import Mathlib
set_option autoImplicit false
theorem RH_L05 (x g : ℝ) : ((x^2+g^2)-(g^2-x^2))/2 = x^2 := by ring
#print axioms RH_L05
