# Square-Root Anchor Defect Functionals | RSOS-263371 (private)

Status: SUBMITTED; editorial decision and waiver pending. No version-specific public DOI confirmed for this article. Do not attach a related RH/ABC/BSD DOI to it.

The isolated Lean project in [lean/](lean/) preserves the exact source from [commit 566996699d1076d78a82398b3e29f958888843de](https://github.com/dsc004/SGM-V2.0-Mathlib-Lean/blob/566996699d1076d78a82398b3e29f958888843de/formal/SquareRootReview.lean), Git blob `bbf28993e2740ca44867268e2612c9722f7953e0`. The original workflow run 51848624000 / job 160295959252 reported success for 14 scoped statements. This separate Lake project uses the same pinned Lean 4.19.0 and Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The project has been configured, but its new isolated build has not been executed in this environment (Lean/Lake unavailable). No new mathematical results or proof claims are implied.

Run locally with elan installed:

```sh
cd papers/RSOS-263371/lean
lake update
lake exe cache get
lake env lean SquareRootReview.lean
lake build
```

Retain the generated `lake-manifest.json` and logs after the first successful independent build. Do not share a mutable .lake workspace with another paper. [Private submission evidence](../../submission-evidence/2026-12-26/README.md).
