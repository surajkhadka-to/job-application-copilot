---
description: Draft a tailored resume + cover letter for an analysed job
argument-hint: [company name — leave blank for the most recent job]
---

Job: $ARGUMENTS

1. Find the job analysis in `jobs/`:
   - blank → the most recent job that hasn't been drafted yet
   - several match → list them and ask which one
   - none → tell me to run /analyze first, then stop
2. Use the **resume-writer** and **cover-letter-writer** agents at the same time.
   Give each one the job analysis file path.
3. Write `applications/<folder>/notes.md` (template section 3) from what they returned.
4. Build PDFs of resume.md and cover-letter.md with `scripts/make_pdf.py` (same naming and
   1-page rule as in /apply step 5).
5. Update the tracker row: status `drafted`, application folder, Next action "Review + apply".
6. Reply: new summary line · cover letter word count · gaps not covered · folder path · PDF file names ·
   "Review and edit before applying."