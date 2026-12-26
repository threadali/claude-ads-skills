"""Put several ad channels side by side on your own ranges. Standard library only.

    python compare_channels.py channels.csv --budget 3000 --target-cost 126.90

One row per channel, with these columns.
    Channel, CPC low, CPC high, Rate low, Rate high, Clicks available, Quality, Source

    Clicks available  clicks a month that really exist for the wanted searches or audience, empty when unknown
    Quality           percent of these conversions worth a normal one, 100 when they are all alike
    Source            where the ranges come from, such as account history or a keyword tool with its date

    --floor  conversions a month one channel needs before it can be read (default 30, a working rule)

The middle is the geometric middle of each range, as in forecast.py. The order is by middle cost.
These are sums on stated ranges and not a prediction.
"""
import argparse
import csv
import math
import re
import sys


def number(text, default=None):
    text = re.sub(r"[^\d.]", "", text or "")
    return float(text) if text else default


def main():
    p = argparse.ArgumentParser(description="Compare ad channels on stated ranges.")
    p.add_argument("file")
    p.add_argument("--budget", type=float, required=True)
    p.add_argument("--target-cost", type=float, required=True)
    p.add_argument("--floor", type=float, default=30.0)
    a = p.parse_args()

    rows = []
    with open(a.file, encoding="utf-8-sig", newline="") as handle:
        for raw in csv.DictReader(handle):
            r = {(k or "").strip().lower(): (v or "").strip() for k, v in raw.items() if k}
            name = r.get("channel", "")
            vals = [number(r.get(k)) for k in ("cpc low", "cpc high", "rate low", "rate high")]
            if not name:
                continue
            if any(not v for v in vals):
                rows.append((math.inf, name, None, r))
                continue
            cl, ch, rl, rh = vals
            quality = number(r.get("quality"), 100.0) / 100
            if cl > ch or rl > rh or quality <= 0:
                sys.exit(f"{name}: a low value is above its high value, or quality is zero")
            cost = lambda c, rate: c / (rate / 100) / quality
            mid_cpc = math.sqrt(cl * ch)
            mid = cost(mid_cpc, math.sqrt(rl * rh))
            available = number(r.get("clicks available"))
            spend = min(a.budget, available * mid_cpc) if available is not None else a.budget
            rows.append((mid, name, (cost(cl, rh), mid, cost(ch, rl), spend, spend / mid, available), r))
    if not rows:
        sys.exit("No channel rows found.")
    rows.sort(key=lambda x: x[0])

    print("| Channel | Best cost | Middle cost | Worst cost | It can take | Conversions at the middle | Reading | Source |")
    print("|---|---|---|---|---|---|---|---|")
    for _, name, d, r in rows:
        source = r.get("source") or "NOT GIVEN"
        if d is None:
            print(f"| {name} | | | | | | Not checked, a range is missing | {source} |")
            continue
        best, mid, worst, spend, conv, available = d
        if worst <= a.target_cost:
            read = "Pays across the range"
        elif mid <= a.target_cost:
            read = "Pays at the middle, loses at the worst"
        elif best <= a.target_cost:
            read = "Pays only at the good end"
        else:
            read = "Does not pay on these ranges"
        if best <= a.target_cost and conv < a.floor:
            read += f", and under {a.floor:.0f} a month"
        take = f"{spend:,.0f}" + ("" if available is not None else ", demand unknown")
        print(f"| {name} | {best:,.2f} | {mid:,.2f} | {worst:,.2f} | {take} | {conv:.0f} | {read} | {source} |")

    buys = a.budget / a.target_cost
    print(f"\nAt the target cost of {a.target_cost:,.2f} the budget buys about {buys:.0f} conversions a month.")
    print(f"With a floor of {a.floor:.0f} for each channel that supports {max(1, int(buys // a.floor))} channel(s).")
    print("Costs are divided by quality, so channels with weaker leads are compared fairly.")


if __name__ == "__main__":
    main()
