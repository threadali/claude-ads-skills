"""Check a planned or live Meta ad set layout against its budget. Standard library only.

    python check_adsets.py plan.csv --monthly-budget 6000

The plan is a CSV with one row per ad set and these columns.
    Campaign, Objective, Ad set, Purpose, Audience, Event, Daily budget, Cost per result, Ads

    Purpose          prospecting, testing, retargeting or customers
    Cost per result  what one of that event costs or is expected to cost
    Ads              number of ads that will be live in the ad set

With campaign budget, write the campaign's budget on its first ad set and leave the others empty.
The script then judges the campaign as a whole and says so.

    --guide  results a week for each ad set (default 50, Meta's published guide)

It counts. It cannot tell whether two audiences are the same people or whether two ads are alike.
"""
import argparse
import csv
import re
import sys
from collections import OrderedDict

DAYS = 30.4
NEEDED = ("campaign", "objective", "ad set", "purpose", "audience", "event", "daily budget", "cost per result", "ads")


def number(text):
    text = re.sub(r"[^\d.]", "", text or "")
    return float(text) if text else 0.0


def main():
    parser = argparse.ArgumentParser(description="Check a Meta ad set layout against its budget.")
    parser.add_argument("plan")
    parser.add_argument("--monthly-budget", type=float)
    parser.add_argument("--guide", type=float, default=50.0)
    args = parser.parse_args()

    with open(args.plan, encoding="utf-8-sig", newline="") as handle:
        rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k}
                for r in csv.DictReader(handle)]
    missing = [c for c in NEEDED if not rows or c not in rows[0]]
    if missing:
        sys.exit("Missing column(s) or empty file: " + ", ".join(missing))

    campaigns = OrderedDict()
    for row in rows:
        campaigns.setdefault(row["campaign"], []).append(row)

    problems, looks, purposes = [], [], OrderedDict()
    total = 0.0
    print("| Ad set | Purpose | Event | Weekly budget | Results a week | Share of the guide | Spend per ad a week, in results |")
    print("|---|---|---|---|---|---|---|")
    for name, items in campaigns.items():
        empty = [r for r in items if not number(r["daily budget"])]
        if len(empty) == len(items):
            problems.append(f"{name} has no budget in any row")
            continue
        if empty:
            first = next(r for r in items if number(r["daily budget"]))
            units = [dict(first, **{"ad set": f"{name}, {len(items)} ad sets on campaign budget",
                                    "ads": str(sum(int(number(r['ads'])) for r in items)), "count": str(len(items))})]
        else:
            units = items
        for r in units:
            place = r["ad set"] if "campaign budget" in r["ad set"] else f"{name} / {r['ad set']}"
            weekly = number(r["daily budget"]) * 7
            total += number(r["daily budget"])
            purpose = r["purpose"].lower()
            purposes[purpose] = purposes.get(purpose, 0.0) + number(r["daily budget"])
            cost, ads = number(r["cost per result"]), number(r["ads"])
            if not cost:
                problems.append(f"{place} has no cost per result, so nothing can be worked out")
                continue
            need = args.guide * int(r.get("count", "1"))
            results = weekly / cost
            share = results / need
            each = results / ads if ads else 0.0
            print(f"| {place} | {purpose} | {r['event']} | {weekly:,.2f} | {results:.1f} | {share:.0%} | {each:.1f} |")
            if share < 0.5:
                problems.append(f"{place} can buy {results:.0f} {r['event']} a week, {share:.0%} of the guide")
            elif share < 0.9:
                looks.append(f"{place} reaches {share:.0%} of the guide. Expect slow learning, or merge it")
            if not ads:
                problems.append(f"{place} has no ads")
            elif each < 1:
                looks.append(f"{place} has {ads:.0f} ads and {each:.1f} results of spend for each a week. Most will never be judged")
        for r in items:
            if r["objective"].lower() in ("traffic", "engagement", "awareness", "reach") and \
                    r["purpose"].lower() in ("prospecting", "testing", "retargeting"):
                looks.append(f"{name} buys {r['objective'].lower()}. Right only when that is really the goal")
                break
        events = {r["event"].lower() for r in items}
        if len(events) > 1:
            looks.append(f"{name} mixes events ({', '.join(sorted(events))}), so its results cannot be added up")

    cold = {}
    for r in rows:
        if r["purpose"].lower() == "prospecting":
            cold.setdefault(r["event"].lower(), []).append(r["ad set"])
    for event, names in cold.items():
        if len(names) > 1:
            looks.append(f"{len(names)} prospecting ad sets chase {event} ({', '.join(names)}). Read whether they are different people")

    monthly = total * DAYS
    print("\n| Purpose | Share of budget |\n|---|---|")
    for purpose, amount in purposes.items():
        print(f"| {purpose} | {amount / total:.0%} |")
    print(f"\nPlan total {monthly:,.2f} a month at {DAYS} days.")
    if args.monthly_budget and monthly > args.monthly_budget * 1.03:
        problems.append(f"the plan spends {monthly - args.monthly_budget:,.2f} more than the monthly budget")
    for title, found in ((f"FAILED with {len(problems)} problem(s)" if problems else "OK, no problem found", problems),
                         (f"{len(looks)} thing(s) to look at", looks)):
        print(f"\n{title}")
        for item in found:
            print(f" - {item}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
