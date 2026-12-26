# BSD / RSOS: complete dependency coverage register (26 December 2026)
Source: [BSD_RSOS.pdf](https://chatgpt.com/library?file_id=libfile_3df136586f8c8191b514fa2fd8d68fe4), SHA256 b6cfc1f788dafe0112f11ca1171b70efa3d48ab6e6e4b819a01694d5499a5e54.
Original [certification package](https://chatgpt.com/library?file_id=libfile_1296d99986288191b496033b37604293), SHA256 5e6d2b33ba25764b4fc97649b3bc20b77ac11556a5c1fdca2e1eb18c3f66a7b0. Existing L01–03 statements preserved. All six listed elementary checks now compiled and passed their axiom audit; see RUN_2026-12-26.md.
| ID | Manuscript location and actual obligation | Formal status |
|---|---|---|
| BSD-L01 | theorem 1 eq (2) missing rank bound assuming W | COMPILED; axiom audit PASS (51950281720) |
| BSD-L02 | theorem 1 k=d equality assuming W | COMPILED; axiom audit PASS (51950281720) |
| BSD-L03 | rank residual difference | COMPILED; axiom audit PASS (51950281720) |
| BSD-L04 | theorem 1 d≤k from W and bounds | COMPILED; axiom audit PASS (51950281720) |
| BSD-L05 | theorem 2 product decomposition (5) | COMPILED; axiom audit PASS (51950281720) |
| BSD-L06 | theorem 2 product error bound under scalar error hypotheses | COMPILED; axiom audit PASS (51950281720) |
| BSD-A01 | elliptic curve Mordell–Weil finiteness, rank and independent subgroup dimension | unformalized/classical dependency |
| BSD-A02 | modularity and exact Mellin representation (1) | external dependency not imported |
| BSD-A03 | functional equation, parity, t→1/t and exponential moment expansion (3) | unformalized |
| BSD-A04 | regular nonzero completion factor and first nonzero derivative/order; admissibility and interval exclusion | unformalized |
| BSD-A05 | rank parity and finite-index inference; equality when k=d | partial natural-number substatements only |
| BSD-A06 | external W: exact family 386 weakBSD, normalization and uniqueness of meromorphic continuation | external; NOT compiled/imported |
| BSD-A07 | height Gram matrix SPD, dual eigenvalue bound, theta convergence | unformalized |
| BSD-A08 | Poisson summation and determinant normalization, Gaussian series bound | external/analytic dependency not imported |
| BSD-A09 | analytic remainder from parity and exponential series (4) | unformalized |
| BSD-A10 | theorem 2 quantitative error (5) and logarithmic exponent limit | scalar error bound only |
| BSD-A11 | sublattice determinant/index scaling and invariance | unformalized |
| BSD-A12 | full lattice exponent zero conditional on W, converse and ordinary leading term | unformalized |
| BSD-A13 | conductor-389 Weierstrass invariants, discriminant, finite field point counts and Fourier coefficients | Python evidence only |
| BSD-A14 | independence of supplied points and subgroup rank | unformalized |
| BSD-A15 | rational enclosure algorithm: pi, exp/atanh, signed interval arithmetic, Euler recurrence, truncation estimates, final enclosure | Python replay only |
| BSD-A16 | use of moment enclosure with W, no index or strong-BSD claim | conditional/unformalized |
Do not conflate a successful scalar proof with the five main manuscript statements or external rank theorem. General leading coefficient formula remains outside the claim.
