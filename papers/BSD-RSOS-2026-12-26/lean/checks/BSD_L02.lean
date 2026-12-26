import Mathlib
set_option autoImplicit false
theorem BSD_L02 (r m d : ℕ) (h : r = m) (hd : d ≤ r) (hk : m ≤ d) : r = d := by omega
#print axioms BSD_L02
