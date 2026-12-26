"""Did Performance Max add sales, or take credit from other campaigns? Standard library only.

    python credit_check.py periods.csv --days-before 28 --days-after 28 --orders-before 210 --orders-after 224 --margin 45

The file has one row for each campaign type and period, with these columns.
    Period (before or after), Campaign type, Cost, Conversions, Value

Split search rows into Search brand and Search other. Put Performance Max in its own row.
Orders are the business's own count from every source, for the same days.
Everything is worked out per 28 days, so two periods of different length can be compared.

It compares two periods. It cannot know about a sale, a season or a price change between them.
"""
import argparse
import csv
import re
import sys
from collections import OrderedDict

SPAN = 28


def number(text):
    text = re.sub(r"[^\d.]", "", text or "")
    return float(text) if text else 0.0


def main():
    parser = argparse.ArgumentParser(description="Compare the whole account before and after Performance Max.")
    parser.add_argument("file")
    parser.add_argument("--days-before", type=float, required=True)
    parser.add_argument("--days-after", type=float, required=True)
    parser.add_argument("--orders-before", type=float)
    parser.add_argument("--orders-after", type=float)
    parser.add_argument("--margin", type=float, help="gross margin percent, to judge the extra value")
    args = parser.parse_args()

    days = {"before": args.days_before, "after": args.days_after}
    if min(days.values()) <= 0:
        parser.error("days must be above 0")
    types = OrderedDict()
    with open(args.file, encoding="utf-8-sig", newline="") as handle:
        for raw in csv.DictReader(handle):
            row = {(k or "").strip().lower(): (v or "").strip() for k, v in raw.items() if k}
            period = row.get("period", "").lower()
            if period not in days or not row.get("campaign type"):
                sys.exit("Each row needs Period (before or after) and Campaign type.")
            slot = types.setdefault(row["campaign type"], {p: [0.0, 0.0, 0.0] for p in days})
            for i, key in enumerate(("cost", "conversions", "value")):
                slot[period][i] += number(row.get(key)) * SPAN / days[period]
    if not types:
        sys.exit("The file has no rows.")

    print(f"All figures per {SPAN} days.\n")
    print("| Campaign type | Cost before | Cost after | Conversions before | Conversions after | Change |")
    print("|---|---|---|---|---|---|")
    total = {p: [0.0, 0.0, 0.0] for p in days}
    gained = lost = 0.0
    for name, slot in types.items():
        b, a = slot["before"], slot["after"]
        change = a[1] - b[1]
        if re.search(r"performance max|pmax", name, re.I):
            gained += change
        else:
            lost += min(change, 0)
        for p in days:
            total[p] = [x + y for x, y in zip(total[p], slot[p])]
        print(f"| {name} | {b[0]:,.2f} | {a[0]:,.2f} | {b[1]:.1f} | {a[1]:.1f} | {change:+.1f} |")
    b, a = total["before"], total["after"]
    cost, conv, value = (a[i] - b[i] for i in range(3))
    print(f"| All | {b[0]:,.2f} | {a[0]:,.2f} | {b[1]:.1f} | {a[1]:.1f} | {conv:+.1f} |")

    print("\n| Question | Answer |\n|---|---|")
    if gained > 0:
        print(f"| Performance Max gained | {gained:.1f} conversions |")
        print(f"| Other campaigns lost | {-lost:.1f} conversions, {min(-lost / gained, 9.99):.0%} of that gain |")
    print(f"| Extra cost in the whole account | {cost:+,.2f} |")
    print(f"| Extra conversions in the whole account | {conv:+.1f} |")
    if cost > 0 and conv > 0:
        print(f"| Cost of each extra conversion | {cost / conv:,.2f} |")
    if args.margin and cost > 0:
        profit = value * args.margin / 100 - cost
        print(f"| Extra value x margin, less extra cost | {profit:+,.2f} |")
    if args.orders_before is not None and args.orders_after is not None:
        ob, oa = args.orders_before * SPAN / days["before"], args.orders_after * SPAN / days["after"]
        print(f"| Extra orders in the business's own records | {oa - ob:+.1f} |")
        if cost > 0 and oa > ob:
            print(f"| Cost of each extra order | {cost / (oa - ob):,.2f} |")
    else:
        print("| Extra orders in the business's own records | not given, so credit moved from unpaid sources stays hidden |")
    print("\nTwo periods are not an experiment. Name any sale, season, price or tracking change between them.")


if __name__ == "__main__":
    main()
