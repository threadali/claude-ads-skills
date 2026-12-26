"""Put platform conversions beside the business's own records, day by day, and find when the gap moved.

Standard library only. Reads files as data, prints Markdown and changes nothing.

    python reconcile.py daily.csv --records Orders
    python reconcile.py daily.csv --records Orders --ids platform-order-ids.csv

daily.csv  one row per day with Date (2026-11-09), one column per platform and one column
           for the business's own orders or leads. An empty cell means not known and is skipped.
--ids      a list with one order or lead ID per recorded conversion, to find IDs counted twice

Platforms are never added together. Each one is compared with the records on its own.
"""
import argparse
import collections
import csv
import datetime
import sys


def read(path):
    with open(path, "rb") as handle:
        encoding = "utf-16" if handle.read(2) in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"
    with open(path, encoding=encoding, newline="") as handle:
        rows = [row for row in csv.reader(handle) if any(cell.strip() for cell in row)]
    if len(rows) < 2:
        sys.exit(f"{path}: nothing under the header")
    return [cell.strip() for cell in rows[0]], rows[1:]


def number(cell):
    cell = cell.strip().replace(",", "")
    return float(cell) if cell else None


def table(headers, rows):
    print("| " + " | ".join(headers) + " |")
    print("|" + "---|" * len(headers))
    for row in rows:
        print("| " + " | ".join(str(cell) for cell in row) + " |")


def ratio(days, name, records):
    pairs = [(d[name], d[records]) for d in days if d[name] is not None and d[records] is not None]
    base = sum(r for _, r in pairs)
    return sum(p for p, _ in pairs) / base if base else None


def pct(x):
    return "no records" if x is None else f"{100 * x:.0f}%"


def biggest_step(days, name, records, side):
    """The date where the share before and after differ the most, with at least `side` days each way."""
    best = None
    for i in range(side, len(days) - side + 1):
        before, after = ratio(days[:i], name, records), ratio(days[i:], name, records)
        if before is None or after is None:
            continue
        if best is None or abs(after - before) > abs(best[2] - best[1]):
            best = (days[i]["date"], before, after)
    return best


def main():
    parser = argparse.ArgumentParser(description="Compare platform conversions with the business's own records.")
    parser.add_argument("daily")
    parser.add_argument("--records", required=True, help="name of the column with the business's own count")
    parser.add_argument("--ids", help="CSV whose first column is the order or lead ID of each recorded conversion")
    parser.add_argument("--side", type=int, default=7, help="days needed on each side of a change")
    args = parser.parse_args()

    header, rows = read(args.daily)
    lower = [h.lower() for h in header]
    if "date" not in lower or args.records.lower() not in lower:
        sys.exit(f"Need a Date column and a {args.records} column. Found: {', '.join(header)}")
    date_at, records = lower.index("date"), header[lower.index(args.records.lower())]
    platforms = [h for i, h in enumerate(header) if i != date_at and h != records]
    if not platforms:
        sys.exit("No platform column to compare with the records.")
    days = []
    for row in rows:
        try:
            date = datetime.date.fromisoformat(row[date_at].strip())
        except (ValueError, IndexError):
            continue  # a total row or a note
        cells = dict(zip(header, row))
        try:
            days.append({"date": date, **{h: number(cells.get(h, "")) for h in platforms + [records]}})
        except ValueError:
            sys.exit(f"{date}: a cell is not a number")
    if not days:
        sys.exit("No row starts with a date written like 2026-11-09.")
    days.sort(key=lambda d: d["date"])

    print("# Platforms beside the records\n")
    print(f"{days[0]['date']} to {days[-1]['date']}, {len(days)} days. Records are the column {records}.\n")
    out = []
    for name in platforms:
        known = [d for d in days if d[name] is not None and d[records] is not None]
        above = [d for d in known if d[name] > d[records]]
        silent = [d for d in known if d[name] == 0 and d[records] > 0]
        out.append((name, f"{sum(d[name] for d in known):,.0f}", f"{sum(d[records] for d in known):,.0f}",
                    pct(ratio(days, name, records)), len(above), len(silent)))
    table(["Platform", "It reports", "Records", "Share of records", "Days above the records", "Days at zero"], out)
    print("\nOne platform above 100% of records from every source is not possible without a fault or a different definition. "
          "Single days can go above, because platforms credit the day of the click.")

    print("\n## Week by week, share of records\n")
    weeks = collections.OrderedDict()
    for d in days:
        weeks.setdefault(d["date"] - datetime.timedelta(days=d["date"].weekday()), []).append(d)
    table(["Week from", "Days", "Records"] + platforms,
          [(monday, len(part), f"{sum(d[records] or 0 for d in part):,.0f}", *[pct(ratio(part, p, records)) for p in platforms])
           for monday, part in weeks.items()])

    print("\n## Largest change in the share\n")
    if len(days) < 2 * args.side:
        print(f"Skipped. This needs at least {2 * args.side} days.")
    else:
        found = []
        for name in platforms:
            step = biggest_step(days, name, records, args.side)
            if step:
                big = step[1] and abs(step[2] - step[1]) / step[1] >= 0.25
                found.append((name, step[0], pct(step[1]), pct(step[2]),
                              "ask what changed on or near this date" if big else "small, reads as normal movement"))
        table(["Platform", "From", "Share before", "Share after", "Reads as"], found)
        print("\nA date is a lead and not a cause. Low daily counts can move a share by chance.")

    if args.ids:
        _, id_rows = read(args.ids)
        counts = collections.Counter(row[0].strip() for row in id_rows if row[0].strip())
        twice = {k: n for k, n in counts.items() if n > 1}
        extra = sum(n - 1 for n in twice.values())
        print("\n## IDs recorded more than once\n")
        print(f"{sum(counts.values()):,} conversions, {len(counts):,} different IDs, {extra:,} extra.")
        if twice:
            print()
            table(["ID", "Times"], sorted(twice.items(), key=lambda kv: -kv[1])[:15])
    else:
        print("\nSkipped IDs: no --ids file supplied. A double count cannot be proven from this file.")


if __name__ == "__main__":
    main()
