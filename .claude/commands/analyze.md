---
description: Analyse a job ad against my resume (score, gaps, fit) and log it in the tracker
argument-hint: [paste the full job ad text]
---

Job ad:
$ARGUMENTS

- No text pasted → ask me to paste the full job ad, then stop.
- Only a link → try to read it. If that fails or only gives a summary, ask me to paste the text.

1. Use the **job-analyst** agent. Give it the full job ad text.
2. Update the tracker (tracker workflow, Level 4 in CLAUDE.md): if the job is already there
   (match company + role), UPDATE that row with the new score, fit, recommendation, source
   and link. Otherwise add a new row with status `analysed`.
3. Reply with the agent's short summary plus the tracker row.