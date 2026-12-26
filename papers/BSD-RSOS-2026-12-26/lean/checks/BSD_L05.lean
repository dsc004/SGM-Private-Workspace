import Mathlib
set_option autoImplicit false
theorem BSD_L05 (c e u : ℝ) : (1+e)*(c+u)-c = c*e+(1+e)*u := by ring
#print axioms BSD_L05
