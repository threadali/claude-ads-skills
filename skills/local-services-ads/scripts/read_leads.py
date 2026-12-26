"""Read a lead list and print cost per booked job, by job type, area and hour.

Standard library only. Reads one CSV file, prints Markdown and changes nothing.

    python read_leads.py leads.csv --profit-per-job 400 --profit-share 0.40

Columns: Caller, Received, Job, Area, Answered, Charged, Credited, Booked
Received is written 2026-11-07 14:20. Answered and Booked hold yes or no.
Caller is any code that is the same for one person, such as A17. Leave names and phone
numbers out. One person who books twice from the same enquiry counts as one booked job.
"""
import argparse
import csv
import sys
from collections import defaultdict
from datetime import datetime

COLUMNS = ["Caller", "Received", "Job", "Area", "Answered", "Charged", "Credited", "Booked"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
BANDS = [(0, 8, "before 8"), (8, 12, "8 to 12"), (12, 17, "12 to 17"), (17, 24, "after 17")]


def number(text, where):
    try:
        return float(text.replace(",", "") or 0)
    except ValueError:
        sys.exit(f"{where} holds '{text}', which is not a number.")


def summary(rows):
    spend = sum(r["Charged"] - r["Credited"] for r in rows)
    jobs = len({r["Caller"] for r in rows if r["Booked"] == "yes"})
    return spend, jobs


def table(title, key, rows):
    groups = defaultdict(list)
    for row in rows:
        groups[row[key] or "empty"].append(row)
    print(f"\n## By {title}\n")
    print(f"| {title.capitalize()} | Leads | Not answered | Cost after credits | Booked jobs | Cost per booked job |")
    print("|---|---|---|---|---|---|")
    for name, part in sorted(groups.items(), key=lambda g: -summary(g[1])[0]):
        spend, jobs = summary(part)
        missed = sum(r["Answered"] != "yes" for r in part)
        print(f"| {name} | {len(part)} | {missed} | {spend:,.2f} | {jobs} | {f'{spend / jobs:,.2f}' if jobs else 'none booked'} |")


def main():
    parser = argparse.ArgumentParser(description="Cost per booked job from a lead list.")
    parser.add_argument("leads")
    parser.add_argument("--profit-per-job", type=float)
    parser.add_argument("--profit-share", type=float, help="share of that profit to spend on winning a job, such as 0.40")
    args = parser.parse_args()
    with open(args.leads, encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        reader.fieldnames = [n.strip() for n in reader.fieldnames or []]
        missing = [c for c in COLUMNS if c not in reader.fieldnames]
        if missing:
            sys.exit("The file has no column called " + ", ".join(missing))
        rows = [{c: (r[c] or "").strip() for c in COLUMNS} for r in reader]
    rows = [r for r in rows if r["Received"]]
    if not rows:
        sys.exit("The file has no leads.")
    for i, row in enumerate(rows, 2):
        try:
            row["when"] = datetime.strptime(row["Received"], "%Y-%m-%d %H:%M")
        except ValueError:
            sys.exit(f"Row {i} has the time '{row['Received']}'. Write it as 2026-11-07 14:20.")
        row["Charged"] = number(row["Charged"], f"Row {i}, Charged")
        row["Credited"] = number(row["Credited"], f"Row {i}, Credited")
        for name in ("Answered", "Booked"):
            row[name] = row[name].lower()
        row["Caller"] = row["Caller"] or f"row {i}"

    spend, jobs = summary(rows)
    charged, credited = sum(r["Charged"] for r in rows), sum(r["Credited"] for r in rows)
    callers = len({r["Caller"] for r in rows})
    first, last = min(r["when"] for r in rows), max(r["when"] for r in rows)
    print(f"## {first:%d %B %Y} to {last:%d %B %Y}\n")
    print("| Measure | Value |")
    print("|---|---|")
    print(f"| Leads | {len(rows)} from {callers} callers |")
    print(f"| Charged | {charged:,.2f} |")
    print(f"| Credited | {credited:,.2f} |")
    print(f"| Booked jobs, each caller once | {jobs} |")
    print(f"| Callers who booked | {jobs / callers:.0%} |")
    print(f"| Cost per booked job | {f'{spend / jobs:,.2f}' if jobs else 'none booked'} |")
    if args.profit_per_job and args.profit_share:
        limit = args.profit_per_job * args.profit_share
        print(f"| Most the business can pay for a job | {limit:,.2f} |")
        print(f"| Most it can pay for a lead at this booking rate | {limit * jobs / callers:,.2f} |")
    table("job type", "Job", rows)
    table("area", "Area", rows)

    print("\n## Leads not answered, by day and hour\n")
    print("| Day | " + " | ".join(b[2] for b in BANDS) + " |")
    print("|---|" + "---|" * len(BANDS))
    for d, day in enumerate(DAYS):
        cells = []
        for low, high, _ in BANDS:
            part = [r for r in rows if r["when"].weekday() == d and low <= r["when"].hour < high]
            cells.append(f"{sum(r['Answered'] != 'yes' for r in part)} of {len(part)}" if part else "")
        if any(cells):
            print(f"| {day} | " + " | ".join(cells) + " |")
    if jobs < 10:
        print(f"\nOnly {jobs} booked jobs in the file. The split by job type and area shows where to look and decides nothing yet.")


if __name__ == "__main__":
    main()
