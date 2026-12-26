RSOS / SCHOLARONE BATCH PREPARATION TOOL — v1.0 (26 December 2026)
Python 3.10+; Windows, macOS, Linux; standard library only for preparation.
Does not log in, make network requests, upload, delete, submit or pay.

WHY IT EXISTS
RSOS-263371 successfully submitted on 26 December after extensive portal
uploads. The portal accepted ten slots per batch; generated CSV proof
previews substituted #### for long numbers. A Word version retained every
numeric cell, and the final 68-page proof showed all 17 complete tables.
The reusable tool preflights each new manuscript before opening ScholarOne.

1. Copy this script and manifest.example.json to the paper's separate folder.
   Use a different paper key and folder for each distinct research article.
   Rename the example manifest to manifest.json and set the exact title,
   figures/tables count, paths, numbered captions and ESM titles/descriptions.
   Explicitly list only the files meant for the journal. Do not place
   unpublished unrelated research in the manifest. A signed private waiver
   PDF may be listed only if the author approves it; set author_approved true.
   Put cover letter, declarations and paper-specific metadata in a separate
   author review folder, not in the upload set.

2. Windows PowerShell or Command Prompt, from the paper directory:
   py -3 rsos_batch_prepare.py prepare manifest.json --out READY
   (If py is unavailable, use python instead.)

   READY/upload_files contains the exact files to give to ScholarOne.
   READY/UPLOAD_REGISTER.csv lists designation, exact captions, link text,
   file lengths, SHA-256 hashes and source paths. BATCH_01.csv etc. map each
   file to the ten observed RSOS slots. Source CSVs designated Table are
   converted into editable DOCX (literal cells, not recalculated). The full
   data CSVs designated ESM remain byte-identical. Render/read each table
   before uploading; complex/wide tables may require human layout review.
   For a new draft, take Main Document first; if updating a draft, use
   its existing manuscript and skip files already verified.

3. ScholarOne Step 2: File Upload. Select the files in each batch, choose
   the exact designations, paste the registered caption/link text, then
   click Upload Selected Files once. Wait until the progress dialog clears.
   Read the actual file list; only then mark its rows UPLOADED with a
   screenshot filename, timestamp, or other observed receipt reference.
   Do NOT restart/uploads repeatedly while a progress dialog is active.
   A rejection from the site must be respected. The tool will not attempt
   to circumvent it or relabel executable files.

   Optional ZIP route:
   py -3 rsos_batch_prepare.py prepare manifest.json --out READY_ZIP --zip-confirmed
   ScholarOne's author guide documents ZIP unpacking ONLY if the journal
   enables it. RSOS's live instructions confirmed ZIP for LaTeX sources,
   not a generic bulk ZIP. Use the optional ZIP ONLY after verifying
   generic ZIP expansion on the actual journal's form or with its office.
   Private waiver stays separate. Do not submit a whole research/archive
   ZIP. Each unpacked file still needs its proper designation.

4. Copy PORTAL_RECEIPT_TEMPLATE.csv to portal_receipt.csv. Replace the rows
   with the ACTUAL portal observation. List unexpected files as well.
   Enter UPLOADED only for rows visibly confirmed by the site; keep evidence.
   py -3 rsos_batch_prepare.py reconcile READY/UPLOAD_REGISTER.json portal_receipt.csv --report reconcile.json

   Result checks names (ignoring a trailing displayed version such as
   (1.0)), designations, observed status, evidence, missing/extra items, and
   local checksums. It does NOT independently validate remote bytes.

5. View and download the portal's PDF proof; visually check tables,
   figures, text and metadata. Optional:
   py -3 rsos_batch_prepare.py proof downloaded_proof.pdf
   This detects pages with #### (possible overflow). PDF detection needs
   pdftotext or optional pypdf; it can also accept extracted plain text.
   It is a screen for formatting problems, not scientific certification.
   If CSV preview overflows, prefer editable Word tables. Retain source
   data and verification evidence. Do not delete original files.

6. Check Step 1 title + abstract verbatim from the paper, correct research
   category; Step 3 exact keywords; Step 4 sole or verified coauthors;
   Step 5 reviewer details/conflicts; Step 6 accurate declared AI use,
   data access, funding, publication history and ethics; signed waiver
   if applicable. Never substitute an assumed approval. Step 7 view proof,
   then author-authorized Submit. Save the official receipt, manuscript ID,
   date, proof, final file register and confirmation email in the
   journal-specific private archive. Record receipt versus acceptance.
   No fees or online submission are authorized by this script.

Official references:
Royal Society author guidelines:
https://royalsociety.org/journals/authors/author-guidelines/
ScholarOne author guide (Step 2, pages 16–20):
https://support.silverchair.com/wp-content/uploads/scholarone-manuscripts-author-guide.pdf
File upload guide, April 2025 (accepted formats, conversion and limits):
https://support.silverchair.com/wp-content/uploads/AuthorFileUploadGuideApril2025_SC.pdf

TEST_SCOPE: A local dry run using this actual manuscript's 38-file
structure, not a new journal submission: 4 batches, all 17 literal-cell
Word table roundtrips, all full ESM CSV hashes identical, duplicate
numbering rejection, negative receipt check, proof overflow detection,
and conditional ZIP excludes private waiver; Table 1 rendered in Word
compatible software. Each next manuscript still requires visual proof
review. No public author-side bulk submission API was verified.
