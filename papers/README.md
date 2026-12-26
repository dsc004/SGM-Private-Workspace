# Independent paper workspaces — private

One paper, one root; one specific source version and immutable source hashes. A common toolchain cache may be used for downloading dependencies, but each paper owns its `lean-toolchain`, `lakefile.toml`, `lake-manifest.json` (once resolved), actual Lean source, test logs, numeric inputs, data and manuscript/DOI records. No cross-paper write or automatic copying of theorems. Explicit cited dependencies and exact pinned commits only. Do not mark a generated scaffold as verified. The local environment lacks Lean/Lake: new builds must be run independently and record actual tool output. Keep confidential referee correspondence, signed waivers and credentials out of Git history.

- [Square-Root Anchor Defect Functionals](RSOS-263371/README.md) — isolated source copied exactly from reported verified commit; independent build pending.
- ABC I / ABC II — [already-public PDFs and their separate DOI links](https://github.com/dsc004/ABC-Conjecture-Physmatoscopeia). Create separate paper folders once the exact manuscript and applicable Lean source set are mapped; do not treat the existing combined ABC Lean file as proving either conjecture.
- Other papers: create one folder after selecting and checking the exact manuscript version. No invented source, test, DOI or acceptance status.

[RSOS submission workflow](../submission-tools/rsos/RSOS_BATCH_POLICY.md).
