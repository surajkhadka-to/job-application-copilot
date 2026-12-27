---
description: Show my job search summary — counts, follow-ups due, recent jobs
---

1. Run my Python script for the numbers. Do NOT count rows yourself:
   `python scripts/tracker_summary.py`
   Show its output exactly as printed.
   If it fails (e.g. the tracker is open in Excel), say so and stop.

2. Then read `tracker/applications.csv` and add:
   - Follow-ups due today or overdue (Next action date), at the top.
   - "Still to apply": jobs with status `drafted` for more than 3 days.
   - The 5 most recent active rows as a short table (Company · Role · Score · Status).
   - Ignore rows marked as TEST ENTRY in Notes.

3. End with ONE short suggestion for what to do next.