import re
import shutil
import sys
from pathlib import Path

jobs_folder = Path("jobs")
archive_folder = jobs_folder / "archive"
applications_folder = Path("applications")
MIN_SCORE = 60
ALWAYS_KEEP = []   # words from file names to always keep, e.g. ["acme"]

# Finds text like **73/100** and captures the number
score_pattern = re.compile(r"\*\*(\d{1,3})/100")


def read_score(job_file):
    """Open a job file and return its score, or None if no score is found."""
    text = job_file.read_text(encoding="utf-8")
    match = score_pattern.search(text)
    if match:
        return int(match.group(1))
    return None


go = "--go" in sys.argv
keep = []
move = []

for job_file in sorted(jobs_folder.glob("*.md")):
    score = read_score(job_file)
    has_application = (applications_folder / job_file.stem).exists()
    on_keep_list = any(word in job_file.name for word in ALWAYS_KEEP)

    if score is None or score >= MIN_SCORE or has_application or on_keep_list:
        keep.append((score, job_file.name))
    else:
        move.append((score, job_file.name))

print(f"KEEP ({len(keep)}):")
for score, name in keep:
    print(f"  {score}  {name}")

print(f"\nARCHIVE ({len(move)}):")
for score, name in move:
    print(f"  {score}  {name}")

if not go:
    print("\nDRY RUN: nothing was moved. Run again with --go to move the files.")
else:
    archive_folder.mkdir(exist_ok=True)
    for score, name in move:
        shutil.move(str(jobs_folder / name), str(archive_folder / name))
    print(f"\nMoved {len(move)} files to jobs/archive/")