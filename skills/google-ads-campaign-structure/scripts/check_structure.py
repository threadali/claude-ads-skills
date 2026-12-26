"""Check a planned Google Ads structure before anyone builds it. Standard library only.

    python check_structure.py plan.csv --monthly-budget 3000 --brand "example desk co"

The plan is a CSV with one row per keyword and these columns.
    Campaign, Daily budget, Cost per conversion, Bid strategy, Ad group, Keyword, Match type, Landing page

Cost per conversion is what one is expected to cost in that campaign, from the account or from the
unit economics. Leave it empty when nobody knows. Search campaigns only.

    --monthly-budget  total for the month, to compare with the plan
    --brand           company name, repeat for each spelling
    --floor           conversions a month before a target or broad match (default 30, a working rule)

It counts and compares. It cannot tell whether two keywords mean the same thing or whether a page fits.
"""
import argparse
import csv
import re
import sys
from collections import OrderedDict

DAYS = 30.4
NEEDED = ("campaign", "daily budget", "bid strategy", "ad group", "keyword", "match type", "landing page")


def number(text):
    text = re.sub(r"[^\d.]", "", text or "")
    return float(text) if text else None


def words(text):
    return re.sub(r"[^\w\s]", " ", text.lower()).split()


def load(path):
    with open(path, encoding="utf-8-sig", newline="") as handle:
        rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k}
                for r in csv.DictReader(handle)]
    missing = [c for c in NEEDED if not rows or c not in rows[0]]
    if missing:
        sys.exit("Missing column(s) or empty file: " + ", ".join(missing))
    return rows


def main():
    parser = argparse.ArgumentParser(description="Check a planned Google Ads structure.")
    parser.add_argument("plan")
    parser.add_argument("--monthly-budget", type=float)
    parser.add_argument("--brand", action="append", default=[])
    parser.add_argument("--floor", type=float, default=30.0)
    args = parser.parse_args()

    campaigns = OrderedDict()
    for row in load(args.plan):
        campaigns.setdefault(row["campaign"], []).append(row)

    problems, looks = [], []
    seen = {}
    total = 0.0
    print("| Campaign | Daily | Month | Conversions it can buy | Ad groups | Keywords | Match types |")
    print("|---|---|---|---|---|---|---|")
    for name, rows in campaigns.items():
        budgets = {number(r["daily budget"]) for r in rows} - {None}
        if len(budgets) != 1:
            problems.append(f"{name} has {len(budgets)} different daily budgets, it needs exactly one")
        daily = max(budgets) if budgets else 0.0
        month = daily * DAYS
        total += month
        costs = [number(r.get("cost per conversion", "")) for r in rows]
        costs = [c for c in costs if c]
        buys = month / max(costs) if costs else None
        matches = sorted({r["match type"].lower() for r in rows})
        groups = OrderedDict()
        for r in rows:
            groups.setdefault(r["ad group"], []).append(r)
        shown = f"{buys:.0f}" if buys is not None else "unknown"
        print(f"| {name} | {daily:,.2f} | {month:,.2f} | {shown} | {len(groups)} | {len(rows)} | {', '.join(matches)} |")

        bids = {r["bid strategy"].lower() for r in rows}
        if len(bids) > 1:
            problems.append(f"{name} has {len(bids)} bid strategies, a campaign holds one")
        if any("target" in b for b in bids) and (buys is None or buys < args.floor):
            problems.append(f"{name} starts on a target and can buy {shown} conversions a month, under the floor of {args.floor:.0f}")
        if "broad" in matches and (buys is None or buys < args.floor):
            problems.append(f"{name} uses broad match and can buy {shown} conversions a month, under the floor of {args.floor:.0f}")
        if buys is not None and buys < args.floor / 3:
            looks.append(f"{name} can buy only {shown} conversions a month. Merge it, or write why it stays apart")
        if re.search(r"\s", name):
            looks.append(f"{name} has a space in its name")

        pages = {}
        for group, items in groups.items():
            urls = {i["landing page"] for i in items}
            if "" in urls:
                problems.append(f"{name} / {group} has a keyword with no landing page")
            if len(urls - {""}) > 1:
                problems.append(f"{name} / {group} sends keywords to {len(urls - {''})} pages, so it holds more than one theme")
            for url in urls - {""}:
                pages.setdefault(url, []).append(group)
            if len(items) > 20:
                looks.append(f"{name} / {group} holds {len(items)} keywords. Read whether one ad answers them all")
        for url, names in pages.items():
            if len(names) > 1:
                looks.append(f"{name} has {len(names)} ad groups on one page ({', '.join(names)}). Merge them or find closer pages")

        brand_rows = []
        for r in rows:
            text = " ".join(words(r["keyword"]))
            key = (" ".join(sorted(text.split())), r["match type"].lower())
            place = f"{name} / {r['ad group']}"
            if key in seen:
                problems.append(f"'{r['keyword']}' ({r['match type'].lower()}) is in {seen[key]} and in {place}")
            else:
                seen[key] = place
            if any(f" {' '.join(words(b))} " in f" {text} " for b in args.brand):
                brand_rows.append(r["keyword"])
        if brand_rows and len(brand_rows) < len(rows):
            problems.append(f"{name} mixes brand and other keywords ({', '.join(brand_rows[:3])})")

    fields = {n: n.count("_") for n in campaigns}
    if len(set(fields.values())) > 1:
        looks.append("campaign names do not have the same number of fields")

    print(f"\nPlan total {total:,.2f} a month at {DAYS} days.")
    if args.monthly_budget:
        gap = total - args.monthly_budget
        print(f"Budget {args.monthly_budget:,.2f}, so the plan is {abs(gap):,.2f} {'over' if gap > 0 else 'under'}.")
        if gap > args.monthly_budget * 0.03:
            problems.append(f"the plan spends {gap:,.2f} more than the monthly budget")
    for title, items in ((f"FAILED with {len(problems)} problem(s)" if problems else "OK, no problem found", problems),
                         (f"{len(looks)} thing(s) to look at", looks)):
        print(f"\n{title}")
        for item in items:
            print(f" - {item}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
