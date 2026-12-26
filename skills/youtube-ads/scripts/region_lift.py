"""Compare a region that saw the video ads with regions that did not.

Standard library only. Reads one CSV file, prints Markdown and changes nothing.

    python region_lift.py weeks.csv --spend 1500

Columns: Week, With ads, Without ads, Period
Week is any label, in order of time. With ads and Without ads hold the orders of each region
from the shop's own records. Period is before or during.

The share the ad region had before is carried forward to say how many orders it should have had.
The same sum is then done on every quiet stretch of equal length before the campaign. A result
counts only when it is larger than those quiet stretches and larger than chance makes with this
many orders, taken as twice the usual spread of counts.
"""
import argparse
import csv
import math
import sys


def gap(test, control, share):
    expected = share * control
    return test - expected, expected


def main():
    parser = argparse.ArgumentParser(description="Orders added in the region with ads, against quiet weeks.")
    parser.add_argument("weeks")
    parser.add_argument("--spend", type=float)
    args = parser.parse_args()
    before, during = [], []
    with open(args.weeks, encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        reader.fieldnames = [n.strip() for n in reader.fieldnames or []]
        missing = [n for n in ("Week", "With ads", "Without ads", "Period") if n not in reader.fieldnames]
        if missing:
            sys.exit("The file has no column called " + ", ".join(missing))
        for row in reader:
            try:
                pair = (float(row["With ads"]), float(row["Without ads"]))
            except (TypeError, ValueError):
                sys.exit(f"Week {row['Week']} has a number that cannot be read.")
            period = (row["Period"] or "").strip().lower()
            if period not in ("before", "during"):
                sys.exit(f"Week {row['Week']} needs before or during in Period.")
            (before if period == "before" else during).append(pair)
    size = len(during)
    if not size or len(before) < 2 * size:
        sys.exit("Give at least twice as many weeks before the campaign as during it.")
    if not sum(b for _, b in before) or not sum(b for _, b in during):
        sys.exit("The region without ads has no orders, so there is nothing to compare with.")

    share = sum(a for a, _ in before) / sum(b for _, b in before)
    seen = sum(a for a, _ in during)
    extra, expected = gap(seen, sum(b for _, b in during), share)
    if not expected:
        sys.exit("The region with ads had no orders before, so nothing can be expected from it.")

    quiet = []
    for start in range(len(before) - size + 1):
        part = before[start:start + size]
        rest = before[:start] + before[start + size:]
        base = sum(b for _, b in rest)
        if base:
            diff, exp = gap(sum(a for a, _ in part), sum(b for _, b in part), sum(a for a, _ in rest) / base)
            if exp:
                quiet.append(diff / exp)
    low, high = min(quiet), max(quiet)
    test_before, other_before = sum(a for a, _ in before), sum(b for _, b in before)
    spread = expected + share ** 2 * sum(b for _, b in during) + expected ** 2 * (1 / test_before + 1 / other_before)
    chance = 2 * math.sqrt(spread)
    needed = max(chance, high * expected)
    print("| Measure | Value |")
    print("|---|---|")
    print(f"| Weeks before and during | {len(before)} and {size} |")
    print(f"| Orders in the region with ads | {seen:,.0f} |")
    print(f"| Orders expected there without them | {expected:,.1f} |")
    print(f"| Difference | {extra:+,.1f}, or {extra / expected:+.0%} |")
    print(f"| Differences in {len(quiet)} quiet stretches of {size} week(s) | {low:+.0%} to {high:+.0%} |")
    print(f"| Difference that chance can make with this many orders | up to {chance:,.1f} either way |")
    if args.spend and extra > 0:
        print(f"| Cost per extra order, only if all of it is real | {args.spend / extra:,.2f} |")
    print()
    if min(-chance, low * expected) <= extra <= needed:
        print("**Not shown.** Quiet weeks or plain chance could do the same. This does not say that the ads did nothing. It says that this test cannot tell.")
        print(f"\nTo stand out here, the region would have needed more than about {expected + needed:,.0f} orders.")
    elif extra > 0:
        print("**Larger than quiet weeks and chance.** Fair evidence that something added orders there. Check that no sale, shop opening or stock change fell in the same weeks.")
    else:
        print("**Lower than quiet weeks and chance.** Look for a cause outside the ads first, such as stock, delivery or a rival's sale.")


if __name__ == "__main__":
    main()
