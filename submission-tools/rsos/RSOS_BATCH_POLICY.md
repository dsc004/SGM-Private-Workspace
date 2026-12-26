# RSOS batch preparation policy — 26 December 2026

## Official requirements and risk gates

1. Prepare multiple distinct papers offline; submit a separate manuscript for each research question. No official author-side mass-submission interface or public upload API has been confirmed. ScholarOne documents multi-slot file uploads; the observed RSOS form has ten slots. Generic ZIP unpacking is journal-configured, and the observed instructions expressly allow ZIP for LaTeX source; generic ZIP is not confirmed. No automation bypass, no retry while conversion is in progress. Use the native upload interface and [offline toolkit](rsos_batch_prepare.py).
2. Before each submission, crosscheck current journal history, exact manuscript title and version, preprint DOI, reused results/data and overlap with other articles. The same or substantially overlapping manuscript may not be under consideration at multiple journals simultaneously. Cite related preprints and explain their relationship. Do not treat two halves of one study as automatically independent papers. A DOI or submission number does not mean peer review or proof certification.
3. Scientific authorship stays with the author. Under the current Royal Society AI policy (updated 25 Nov 2026), generative tools cannot substitute for the author's intellectual contribution, interpretation, or conclusions. Significant AI use must identify the tool and version, dates, work affected, and accepted validation; include relevant prompt/output records where required. If code produced figures/tables, retain the actual code and inputs so a reader can reproduce the output; direct AI-generated results visualisations are not permitted. Do not conceal past material assistance. No direct mathematics or derivations delegated for new RSOS papers; technical preparation, reproducibility, and editing only, with appropriate disclosure. Current square-root submission explicitly reports AI assistance and absent original scripts for figures 1–11; recover those if available and check whether fuller tool/date details should be communicated to the editorial office, with author approval.
4. One main document, stable titled figures and editable tables, ESM caption metadata and reproducibility assets; no executables disguised as supported types. Signed discretionary waiver requested separately for each manuscript as applicable; not guaranteed. Do not commit to a payment.
5. Run preflight and verify portal post-upload list. Compare filename/designation, captions, file counts, total bytes, local SHA-256; view the final PDF proof. Preserve screenshot plus receipt, unique submission ID, exact submitted evidence, and dates. Submit only after the author's specific final confirmation. No acceptance claim until journal evidence.
6. Public repository contains only already-authorized public preprints/version-specific DOI links with exact origin and scope. Private workspaces contain draft research/evidence. No journal receipt or review correspondence goes public; no signed waiver or credentials in Git.

## Initial candidate queue — not submission approval

| Topic | State | Gate before RSOS |
|---|---|---|
| Square-Root Anchor Defect Functionals | RSOS-263371 already submitted | Do not duplicate; monitor editorial and waiver decision. |
| BSD: Anatomy of Rank Equality | JRMS 2475 receipt | HOLD until exact journal disposition or withdrawal confirmed. |
| Tesseract DEV-MODEL/RH parent | JRMS 2455 receipt | HOLD; compare specific RH routes with parent and check status. |
| ABC I / ABC II | Public DOI-linked preprints; separate files | Compare dependence, shared result, prior submission history; choose one genuinely distinct article or a transparently combined paper. |
| Navier–Stokes, Poincaré, Yang–Mills, Hodge, P vs NP | Candidate preprints, review editions | Recover each exact latest file, determine distinct supported contributions and open obligations, match DOI, run appropriate scoped source checks. |
| MED | medRxiv incomplete drafts closed; public Zenodo record reported | Clarify independent manuscript, evidence and ethics; no claim of clinical validation from proposal. |
| Planck, Beal, Goldbach, Collatz and further topics | Candidate queue, exact status/version unresolved | No upload until source, originality/overlap, journal history and separate scientific scope established. |

Start by reconciling the 14–15 candidate manuscripts against actual published or submitted versions, then select those with complete author-owned research and reproducibility. Do not mass-submit preliminary claims or a second version of an active paper. A submission package can be prepared in parallel but each form is separately verified and authorized.

## Sources
- https://www.royalsociety.org/journals/ethics-policies/artificial-intelligence/
- https://royalsociety.org/journals/authors/author-guidelines/
- https://royalsociety.org/journals/ethics-policies/media-embargo/
- https://rs-uks-score01.royalsociety.org/journals/ethics-policies/misconduct/
- https://support.silverchair.com/wp-content/uploads/scholarone-manuscripts-author-guide.pdf
- https://support.silverchair.com/wp-content/uploads/AuthorFileUploadGuideApril2025_SC.pdf
