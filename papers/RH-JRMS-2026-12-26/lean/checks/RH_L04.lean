import Mathlib
set_option autoImplicit false
theorem RH_L04 (x g : ℝ) : (1/2+x)^2+g^2 = (1/4+x^2+g^2)+x ∧ (1/2-x)^2+g^2 = (1/4+x^2+g^2)-x := by
  constructor <;> ring
#print axioms RH_L04
