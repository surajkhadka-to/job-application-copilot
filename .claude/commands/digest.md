---
description: Daily job digest — find new jobs, score them, show the top 5
argument-hint: [days to look back — default 1]
---

You are the manager for the job search team.

Days to look back: $ARGUMENTS (blank → 1)

## 1. Find
Use the **job-finder** agent. Give it the number of days.
No new jobs → tell me and stop.

## 2. Score (quick mode)
Use the **job-analyst** agent for each new job, several at the same time (max 8 at once).
Give each one the job's title, company, location, salary, link and snippet, and say:
"QUICK MODE: this is an Adzuna snippet, not the full ad. Score it from what's there,
save it, set Source to 'Adzuna (snippet only)' and put the link on the **Link:** line."
Every job must keep its link from job-finder all the way through. Never drop or shorten it.

## 3. Rank and save
- Sort the jobs by score, highest first.
- Write `digests/YYYY-MM-DD.md`: a top 5 table (Score · Fit · Recommendation · Title ·
  Company · Salary · Link · one-line why), then the rest as a short list. Every job,
  including the rest, shows its link.
- Tracker: add rows ONLY for jobs scoring 60+, with status `analysed`
  (tracker workflow, Level 4). Put "from digest" in Notes and the job's link in the
  **Link** column (last column).

## 4. Reply
Show the top 5 table and the digest file path.
End with: "To apply: open the link, copy the full ad and run /apply."