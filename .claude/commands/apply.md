---
description: Full application in one go — analyse, tailor resume, cover letter, log in tracker
argument-hint: [paste the full job ad text]
---

You are the manager. Use the agents for the work, then finish up.

Job ad:
$ARGUMENTS

## 1. Check the input
No job text pasted → ask me to paste the full ad and stop.

## 1b. Check the tracker isn't locked
Before starting any agents, test whether `tracker/applications.csv` can be written
(opening it in append mode and closing it right away changes nothing):

```
python -c "open('tracker/applications.csv','a').close()"
```

- Works → continue.
- `PermissionError` → the file is open in Excel. Tell me: "⚠️ The tracker is open in Excel.
  Close it, then say 'go'." Stop until I answer, then check again.

## 2. Analyse
Use the **job-analyst** agent. Give it the full job ad text.

## 3. Decide
- Recommendation is **Skip**, or there's a **dealbreaker** → show me the summary and
  ASK "Draft anyway?" before continuing. Stop until I answer.
- Otherwise → continue.

## 4. Draft (run both at the same time)
- Use the **resume-writer** agent. Give it the job analysis file path.
- Use the **cover-letter-writer** agent. Give it the job analysis file path.

## 5. Finish (you do this yourself)
- Write `applications/<folder>/notes.md` following template section 3, using what the
  agents returned (keywords, changes, gaps, checklist).
- Build PDFs of the resume and cover letter with `scripts/make_pdf.py`
  (`python scripts/make_pdf.py <in.md> <out.pdf> "<title>" [scale]`). Name them
  `<Name>-Resume-<Company>-<Role>.pdf` and `<Name>-Cover-Letter-<Company>-<Role>.pdf`
  in the application folder. The resume must be 1 page: if it isn't, retry with scale 0.95, then 0.92.
- Update the tracker (tracker workflow, Level 4 in CLAUDE.md): if the job is already there
  (match company + role, e.g. from /digest), UPDATE that row — new score, fit,
  recommendation, source, salary, status `drafted`, application folder, link,
  Next action "Review + apply". Otherwise add a new row.
- If the save still fails (I opened Excel during the run), don't lose the change: keep the
  row ready and put the warning at the **very top** of the reply (see step 6).

## 6. Reply
- If the tracker update failed, the **first line** of the reply is:
  "⚠️ Tracker NOT updated: the file is open in Excel. Close it and say 'done'." Then show the row.
- Otherwise, show the updated tracker row.
- Then a short summary: score · fit · recommendation · new summary line · cover letter word count ·
  gaps not covered · folder path · PDF file names · "Review and edit before applying."
  