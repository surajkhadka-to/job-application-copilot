---
description: Update a job's status in the tracker
argument-hint: [company] [applied | interview | offer | rejected | no reply | withdrawn] [note]
---

Update the tracker using the **tracker workflow (Level 4)** from CLAUDE.md:

$ARGUMENTS

- Find the row by company name (and role if there are several). If not found, say so.
  Never create a new row here.
- Map loose wording to an allowed status ("got an interview" → interview,
  "they said no" → rejected). If unclear, ask.
- Anything after the status goes into Notes (e.g. dates, interviewer names).
- Show the updated row.