# RH / JRMS: complete dependency coverage register (26 December 2026)
Source: [RH_JRMS.pdf](https://chatgpt.com/library?file_id=libfile_d4eb4bd837b0819191d2b6db17bb0c0b), SHA256 5c7c564e8d0820336e1b326710779419f8746b15d591a25903a8fa4d400b9284.
Original six-script package [RH_BSD_certification.zip](https://chatgpt.com/library?file_id=libfile_1296d99986288191b496033b37604293), SHA256 5e6d2b33ba25764b4fc97649b3bc20b77ac11556a5c1fdca2e1eb18c3f66a7b0. Original RH-L01–03 statements preserved. New check sources formalize substatements, NOT full theorems. Each compiled separately; see verified execution log in RUN_2026-12-26.md.
| ID | Manuscript location and actual obligation | Formal status |
|---|---|---|
| RH-L01 | historical counterpart product | COMPILED; axiom audit PASS (51949571380) |
| RH-L02 | eq (1) nonnegative summand numerator | COMPILED; axiom audit PASS (51949571380) |
| RH-L03 | positive weight zero rigidity | COMPILED; axiom audit PASS (51949571380) |
| RH-L04 | theorem 1, squared moduli A±x | COMPILED; axiom audit PASS (51949571380) |
| RH-L05 | theorem 2, X=x² (given real component/norm formulas) | COMPILED; axiom audit PASS (51949571380) |
| RH-L06 | eq (7) rational pair sum equality, nonzero denominators | COMPILED; axiom audit PASS (51949571380) |
| RH-L07 | eq (7) 2x²≤x | COMPILED; axiom audit PASS (51949571380) |
| RH-A01 | completed xi definition; functional/conjugation symmetries and zero set correspondence | dependency unformalized |
| RH-A02 | eq (1) convergence via Riemann–von Mangoldt and dyadic estimates | unformalized |
| RH-A03 | eq (4) Hadamard logarithmic derivative, zeta/Gamma limits, absolute convergence | external classical identity not yet imported |
| RH-A04 | eq (5) lower real-part bound with A,x,a and T hypothesis | unformalized |
| RH-A05 | strict S_T positivity, residual tail and pair-count accounting (6) | unformalized |
| RH-A06 | BSY log-integral identity, B as right-half-plane contributions | external theorem not yet imported |
| RH-A07 | eq (7) arctanh identity and all upper/lower estimates | partially covered by finite algebra only |
| RH-A08 | Cauchy–Schwarz infinite weighted sum and C(a)B² ≤ S_T D, 0≤D≤B | unformalized |
| RH-A09 | theorem 1 displaced-zero lower bound with quartet and H,eta | unformalized |
| RH-A10 | even Taylor expansion, existence/uniqueness entire Q, surjectivity | unformalized |
| RH-A11 | eta positivity and branch-point exclusion; pullback zero multiplicity | unformalized |
| RH-A12 | eq (8) exact Q zero sum, real modulus identities, distance bounds | partially covered by finite algebra only |
| RH-A13 | corollary 3 radial cutoff smoothness, local logarithms, distributional Laplacian | unformalized |
| RH-A14 | weighted zero count equality, monotone convergence and O(log R/R) tail | unformalized |
| RH-A15 | external family 384 RH theorem exact statement and hypotheses mapping | external; NOT compiled/imported |
| RH-A16 | equivalent D=B=I_R=0, zeros of Q on ray; reverse implications | unformalized; conditional on correct dependencies |
**No theorem-level PASS, no independent RH proof.** Finite Python tests were rerun (784); they cannot replace above analytic proofs. All original sources kept separate from journal drafts. Do not substitute synthetic checks for Lean proof.
