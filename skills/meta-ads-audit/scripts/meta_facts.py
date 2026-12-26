"""Count the facts a Meta Ads audit rests on, from weekly Ads Manager exports.

Standard library only. Reads files as data, prints Markdown and changes nothing.

    python meta_facts.py --ads ads-by-week.csv
    python meta_facts.py --ads ads-by-week.csv --weeks account-by-week.csv --min-spend 60

--ads    the Ads level broken down by week, one row per ad per week
--weeks  the account or one campaign broken down by week, one row per week, with reach

Reach is never added up across ads, ad sets or weeks, because the same people are in each.
Every line printed is something to open and look at. None of it is a verdict.
"""
import argparse
import collections
import csv
import re
import sys

COLUMNS = {
    "week": ("reporting starts", "week", "date"),
    "ad": ("ad name", "ad"),
    "adset": ("ad set name", "ad set"),
    "spend": ("amount spent", "spend", "cost"),
    "impr": ("impressions",),
    "reach": ("reach",),
    "clicks": ("link clicks",),
    "results": ("results", "purchases", "leads"),
}
LEARNING_GUIDE = 50
MIN_RESULTS = 5


def number(cell):
    text = re.sub(r"[^0-9.,\-]", "", cell or "")
    if re.search(r",\d{1,2}$", text):
        text = text.replace(".", "").replace(",", ".")
    try:
        return float(text.replace(",", ""))
    except ValueError:
        return 0.0


def load(path, needed):
    with open(path, "rb") as handle:
        encoding = "utf-16" if handle.read(2) in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"
    with open(path, encoding=encoding, newline="") as handle:
        text = handle.read()
    delimiter = "\t" if text[:4096].count("\t") > text[:4096].count(",") else ","
    rows = list(csv.reader(text.splitlines(), delimiter=delimiter))
    index = {}
    for at, row in enumerate(rows):
        # Meta adds the currency to the name, as in "Amount spent (GBP)"
        header = [re.sub(r"\s*\([^)]*\)$", "", cell.strip().lower()) for cell in row]
        index = {key: header.index(name) for key, names in COLUMNS.items()
                 for name in reversed(names) if name in header}
        if all(key in index for key in needed):
            break
    else:
        sys.exit(f"{path}: no header row with these columns: {', '.join(COLUMNS[k][0] for k in needed)}")
    out = []
    for row in rows[at + 1:]:
        if len(row) <= max(index[k] for k in needed) or not row[index["week"]].strip():
            continue  # the total row has no week
        if "ad" in needed and not row[index["ad"]].strip():
            continue
        item = {}
        for key, i in index.items():
            cell = row[i].strip() if i < len(row) else ""
            item[key] = cell if key in ("week", "ad", "adset") else number(cell)
        out.append(item)
    if not out:
        sys.exit(f"{path}: a header and no weekly rows. Break the report down by week and export again.")
    return out


def table(headers, rows):
    print("| " + " | ".join(headers) + " |")
    print("|" + "---|" * len(headers))
    for row in rows:
        print("| " + " | ".join(str(cell).replace("|", "/") for cell in row) + " |")


def per(a, b):
    return a / b if b else None


def show(x, kind="money"):
    if x is None:
        return "none"
    return f"{x:.2f}%" if kind == "pct" else f"{x:,.2f}"


def change(now, then):
    return f"{100 * (now - then) / then:+.0f}%" if now is not None and then else "not known"


def ad_sets(rows, weeks):
    sums = collections.defaultdict(lambda: [0.0, 0.0, set()])
    for r in rows:
        s = sums[r["adset"]]
        s[0] += r["spend"]
        s[1] += r["results"]
        s[2].add(r["week"])
    print("\n## Ad sets against the learning guide (check 2.3)\n")
    out = []
    for name, (spend, results, seen) in sorted(sums.items(), key=lambda kv: -kv[1][0]):
        a_week = results / len(seen)
        cost = per(spend, results)
        out.append((name, len(seen), show(spend / len(seen)), f"{a_week:.1f}", show(cost),
                    show(cost * LEARNING_GUIDE) if cost else "not known"))
    table(["Ad set", "Weeks with spend", "Spend a week", "Results a week", "Cost per result",
           f"Weekly budget for {LEARNING_GUIDE} results"], out)
    total = sum(s[1] for s in sums.values()) / len(weeks)
    print(f"\nAll {len(sums)} ad sets together bring {total:.1f} results a week. "
          f"Meta's published guide is about {LEARNING_GUIDE} a week for each ad set.")


def spread(rows):
    by_ad = collections.Counter()
    for r in rows:
        by_ad[r["ad"]] += r["spend"]
    total = sum(by_ad.values())
    print("\n## Where the spend rests (check 4.3)\n")
    table(["Ad", "Spend", "Share"], [(a, show(s), f"{100 * s / total:.0f}%") for a, s in by_ad.most_common(10)])


def fatigue(rows, weeks, min_spend):
    print("\n## Each ad against its own best week (check 4.4)\n")
    by_ad = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.Counter()))
    for r in rows:
        for key in ("spend", "impr", "clicks", "results"):
            by_ad[(r["adset"], r["ad"])][r["week"]][key] += r[key]
    out, thin = [], []
    for (adset, ad), seen in by_ad.items():
        fair = [w for w in sorted(seen) if seen[w]["spend"] >= min_spend and seen[w]["impr"]]
        if len(fair) < 3 or fair[-1] != weeks[-1]:
            thin.append(ad)
            continue
        rate = {w: 100 * seen[w]["clicks"] / seen[w]["impr"] for w in fair}
        # under MIN_RESULTS a cost per result is mostly chance, so it is shown as not judged
        cost = {w: per(seen[w]["spend"], seen[w]["results"]) if seen[w]["results"] >= MIN_RESULTS else None for w in fair}
        now = fair[-1]
        best_rate = max(rate[w] for w in fair[:-1])
        costs = [cost[w] for w in fair[:-1] if cost[w] is not None]
        best_cost = min(costs) if costs else None
        dropped = rate[now] <= 0.75 * best_rate
        judged = best_cost is not None and cost[now] is not None
        dearer = judged and cost[now] >= 1.25 * best_cost
        note = ("click rate and cost both worse" if dropped and dearer else
                "click rate down, cost holding" if dropped and judged else
                "click rate down, too few results to read the cost" if dropped else
                "cost up, click rate holding, so look after the click" if dearer else
                "holding" if judged else "click rate holding, too few results to read the cost")
        out.append((ad, adset, show(best_rate, "pct"), show(rate[now], "pct"), change(rate[now], best_rate),
                    show(best_cost) if best_cost else "not judged", show(cost[now]) if cost[now] else "not judged", note))
    if out:
        table(["Ad", "Ad set", "Best click rate", "Latest", "Change", "Best cost per result", "Latest", "Reads as"], out)
        print("\nA best week is always flattering, so a gap under about a quarter is left as holding. "
              f"A week with under {MIN_RESULTS} results is left out of the cost columns, because it swings by chance.")
    if thin:
        print(f"\nToo little to judge (under three weeks at {show(min_spend)} or not live in the last week): "
              f"{', '.join(sorted(set(thin)))}.")


def reach(path):
    rows = sorted(load(path, ("week", "spend", "impr", "reach")), key=lambda r: r["week"])
    if len({r["week"] for r in rows}) != len(rows):
        sys.exit(f"{path}: more than one row per week. Export the account or one campaign, because reach cannot be added up.")
    print("\n## Reach against spend (checks 5.2 and 5.3)\n")
    table(["Week", "Spend", "Cost per 1,000 impressions", "Reach", "Frequency", "Cost per 1,000 people reached"],
          [(r["week"], show(r["spend"]), show(per(1000 * r["spend"], r["impr"])), f"{r['reach']:,.0f}",
            show(per(r["impr"], r["reach"])), show(per(1000 * r["spend"], r["reach"]))) for r in rows])
    first, last = rows[0], rows[-1]
    print(f"\nFirst week to last, spend {change(last['spend'], first['spend'])} and reach {change(last['reach'], first['reach'])}. "
          "Saturation is spend holding or rising while reach falls. A sale season can look the same, so check the dates.")


def main():
    parser = argparse.ArgumentParser(description="Facts for a Meta Ads audit from weekly exports.")
    parser.add_argument("--ads", help="ads level export broken down by week")
    parser.add_argument("--weeks", help="account or campaign export broken down by week, with reach")
    parser.add_argument("--min-spend", type=float, default=50, help="spend a week needs before an ad is compared")
    args = parser.parse_args()
    if not (args.ads or args.weeks):
        parser.error("give --ads, --weeks or both")
    print("# Meta Ads account facts")
    if args.ads:
        rows = load(args.ads, ("week", "ad", "adset", "spend", "impr", "clicks", "results"))
        weeks = sorted({r["week"] for r in rows})
        print(f"\n{len(weeks)} weeks, {weeks[0]} to {weeks[-1]}. Leave out a last week that is not finished.")
        ad_sets(rows, weeks)
        spread(rows)
        fatigue(rows, weeks, args.min_spend)
    else:
        print("\nSkipped ads: no export supplied. Mark checks 2.3, 4.3 and 4.4 Not checked.")
    if args.weeks:
        reach(args.weeks)
    else:
        print("\nSkipped reach: no --weeks export supplied. Mark checks 5.2 and 5.3 Not checked.")


if __name__ == "__main__":
    main()
