import Mathlib
set_option autoImplicit false
theorem BSD_L04 (r m d k : ℕ) (hr : r = m) (hd : d ≤ r) (hk : m ≤ k) : d ≤ k := by omega
#print axioms BSD_L04
