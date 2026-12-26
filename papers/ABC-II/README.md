# ABC II — candidate, not submitted to RSOS

The author-public nine-page PDF was recovered byte-for-byte from [the ABC preprint repository](https://github.com/dsc004/ABC-Conjecture-Physmatoscopeia/blob/699574d4ce38d1ca0cf2a1748c17c5483eee924d/ABC_II_v1.1.pdf) (blob `e25a72741bf0597b06fbaf2016fe8d0578ac378d`); public DOI link 10.5281/zenodo.25361115 recorded by the author, fresh public resolver unavailable. The paper explicitly describes itself as companion to ABC I. See [submission screening](../../submission-tools/rsos/ABC_PRE_SUBMISSION_SCREEN.md).

[Lean project](lean/) contains the exact `Lean/ABC.lean` source from the public ABC repo at commit 699574d4ce38d1ca0cf2a1748c17c5483eee924d, Git blob `ffdd3e6edac9029573d534114633b1c3283fdab8`. The source imports Std and covers four integer polynomial identities from ABC II specifically. The previous repository CI run 50180105633 reported success at this head; the new isolated project has not been built here. No result on the abc conjecture follows from those four formal statements.

Run using `cd papers/ABC-II/lean` then `lake env lean ABC.lean` or `lake build`, with elan and Lean 4.26.0 installed. Retain run evidence and independent environmental manifest.
