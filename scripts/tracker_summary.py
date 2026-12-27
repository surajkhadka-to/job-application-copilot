import csv
from collections import Counter

with open("tracker/applications.csv", encoding="utf-8-sig") as file:
    rows = list(csv.DictReader(file))

print(f"Jobs in tracker: {len(rows)}\n")

status_counts = Counter(row["Status"] for row in rows)

print("By status:")
for status, count in status_counts.most_common():
    print(f"  {status:<10} {count}")

active = [row for row in rows if row["Status"] != "withdrawn"]
scores = [int(row["Match score"]) for row in active]

average = sum(scores) / len(scores)
best = max(active, key=lambda row: int(row["Match score"]))

print(f"\nActive jobs: {len(active)}")
print(f"Average score: {average:.1f}")
print(f"Best match: {best['Company']} ({best['Match score']})")