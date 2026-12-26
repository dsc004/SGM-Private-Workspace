import Mathlib
set_option autoImplicit false
theorem BSD_L01 (r m d k : ℕ) (h : r = m) (hd : d ≤ r) (hk : m ≤ k) : r-d ≤ k-d := by omega
#print axioms BSD_L01
