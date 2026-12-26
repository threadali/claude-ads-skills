"""How much could be luck? Reads the same ad export as read_creative_test.py. Standard library only.

    python how_sure.py ads.csv --target-cost 30
    python how_sure.py --target-cost 30 --spend 75 --results 0

For each ad it prints
    - the results that spend should bring if the ad truly ran at the target cost
    - the chance of a count at least this far from that by luck alone
    - the range the true cost per result plausibly sits in (8 times out of 10)

It treats results as rare and separate events, which is the Poisson model. Real results come in
clumps, so the true doubt is a little larger than shown. Late sales make every ad look worse at first.
"""
import argparse
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from read_creative_test import load  # noqa: E402


def at_most(k, mean):
    """Chance of k or fewer results when the average is mean."""
    if k < 0:
        return 0.0
    return min(1.0, sum(math.exp(-mean + i * math.log(mean) - math.lgamma(i + 1)) for i in range(int(k) + 1)))


def solve(test, low, high):
    for _ in range(80):
        mid = (low + high) / 2
        if test(mid):
            low = mid
        else:
            high = mid
    return (low + high) / 2


def main():
    p = argparse.ArgumentParser(description="How much of a creative test could be luck.")
    p.add_argument("file", nargs="?")
    p.add_argument("--target-cost", type=float, required=True)
    p.add_argument("--spend", type=float)
    p.add_argument("--results", type=int)
    a = p.parse_args()
    if a.target_cost <= 0:
        p.error("--target-cost must be above 0")
    if a.file:
        ads = [(x["ad"], x["spend"], int(round(x["results"]))) for x in load(a.file)[0]]
    elif a.spend and a.results is not None:
        ads = [("This ad", a.spend, a.results)]
    else:
        p.error("give a file, or --spend and --results")

    print("| Ad | Spend | Results | Expected at target | Chance by luck if truly at target | Plausible cost per result | Reading |")
    print("|---|---|---|---|---|---|---|")
    for name, spend, k in sorted(ads, key=lambda x: -x[1]):
        if spend <= 0:
            continue
        mean = spend / a.target_cost
        fewer = k < mean
        chance = at_most(k, mean) if fewer else 1 - at_most(k - 1, mean)
        top = k + 10 * math.sqrt(k + 1) + 10
        most = solve(lambda m: at_most(k, m) > 0.10, 1e-9, top)
        least = solve(lambda m: 1 - at_most(k - 1, m) < 0.10, 1e-9, top) if k else 0.0
        span = f"{spend / most:,.2f} to {spend / least:,.2f}" if k else f"{spend / most:,.2f} or more"
        if chance <= 0.10:
            read = "Worse than target, luck is unlikely" if fewer else "Better than target, luck is unlikely"
        elif chance <= 0.25:
            read = "Leans worse" if fewer else "Leans better"
        else:
            read = "Cannot tell from target yet"
        print(f"| {name} | {spend:,.2f} | {k} | {mean:.1f} | {chance:.0%} | {span} | {read} |")
    n = len(ads)
    if n > 1:
        print(f"\nWith {n} ads that all truly ran at target, the chance that at least one would look this good "
              f"(10% or less) by luck is up to {1 - 0.9 ** n:.0%}.")
        print("So let a winner prove itself in the main campaign before the budget follows it.")


if __name__ == "__main__":
    main()
