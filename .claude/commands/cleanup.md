---
description: Tidy the jobs/ folder — archive low-scoring jobs using my Python script
---

Run my housekeeping script. Do NOT move or delete job files yourself.

1. Run `python scripts/archive_jobs.py` (dry run) and show me the KEEP and ARCHIVE lists.
2. Ask me: "Archive these N files?" Stop until I answer.
3. If I say yes, run `python scripts/archive_jobs.py --go` and show the result.