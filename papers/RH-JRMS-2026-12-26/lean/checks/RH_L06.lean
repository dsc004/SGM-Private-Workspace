import Mathlib
set_option autoImplicit false
theorem RH_L06 (x A : ℝ) (h₁ : 1+A+x ≠ 0) (h₂ : 1+A-x ≠ 0) :
    x^2 * (1/(1+A+x)+1/(1+A-x)) = 2*x^2*(1+A)/((1+A)^2-x^2) := by
  have h₃ : (1+A)^2-x^2 ≠ 0 := by
    rw [show (1+A)^2-x^2 = (1+A+x)*(1+A-x) by ring]
    exact mul_ne_zero h₁ h₂
  field_simp
  <;> ring
#print axioms RH_L06
