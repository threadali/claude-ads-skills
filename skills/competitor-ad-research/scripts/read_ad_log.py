"""Turn a log of ads seen in the public ad libraries into fact tables.

Standard library only. Reads one CSV file, prints Markdown and changes nothing.

    python read_ad_log.py ads.csv
    python read_ad_log.py ads.csv --long 60

One row per ad seen. Needed columns are Competitor, Library, Country, Checked, Started, Concept,
Format, Angle and Evidence. Offer, Hook, Page and Person are used when present. Dates are
written 2026-12-02. Rows with the same Concept are versions of one idea and are counted once
in the angle table. The script counts what was logged. It says nothing on spend or results.
"""
import argparse
import csv
import sys
from collections import Counter, defaultdict
from datetime import date

ANGLES = ["problem", "result", "proof", "comparison", "objection", "demonstration", "story", "offer"]
NEEDED = ["Competitor", "Library", "Country", "Checked", "Started", "Concept", "Format", "Angle", "Evidence"]


def day(text):
    try:
        return date.fromisoformat(text)
    except ValueError:
        return None


def counts(values):
    return ", ".join(f"{n} {v}" for v, n in Counter(v for v in values if v).most_common()) or "none logged"


def main():
    parser = argparse.ArgumentParser(description="Fact tables from a log of competitor ads.")
    parser.add_argument("log")
    parser.add_argument("--long", type=int, default=60, help="days after which an ad is listed as long running")
    args = parser.parse_args()
    with open(args.log, encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        reader.fieldnames = [n.strip() for n in reader.fieldnames or []]
        missing = [n for n in NEEDED if n not in reader.fieldnames]
        if missing:
            sys.exit("The log has no column called " + ", ".join(missing))
        rows = [{k: (v or "").strip().replace("|", "/") for k, v in r.items() if isinstance(k, str) and not isinstance(v, list)} for r in reader]
    rows = [r for r in rows if r["Competitor"]]
    if not rows:
        sys.exit("The log has no rows.")

    faults, by_rival = [], defaultdict(list)
    for number, row in enumerate(rows, 2):
        where = f"row {number}, {row['Competitor']}"
        checked, started = day(row["Checked"]), day(row["Started"])
        row["days"] = (checked - started).days if checked and started else None
        row["Angle"] = row["Angle"].lower()
        if not checked:
            faults.append(f"{where} has no usable date of the check")
        if row["Started"] and not started:
            faults.append(f"{where} has a start date that is not written 2026-12-02")
        if row["days"] is not None and row["days"] < 0:
            faults.append(f"{where} starts after the day it was checked")
            row["days"] = None
        if not row["Evidence"]:
            faults.append(f"{where} has no screenshot or link, so leave it out of the report")
        if not row["Concept"]:
            faults.append(f"{where} has no concept name, so it is counted as an idea of its own")
        if row["Angle"] not in ANGLES:
            faults.append(f"{where} has the angle '{row['Angle'] or 'empty'}', which is not on the list")
        by_rival[row["Competitor"]].append(row)

    print("## Facts by competitor\n")
    print("| Competitor | Checked | Ads logged | Ideas | Formats | Started longest ago | Pages | Offers |")
    print("|---|---|---|---|---|---|---|---|")
    ideas = {}
    for rival, ads in by_rival.items():
        seen = {}
        for i, ad in enumerate(ads):
            seen.setdefault(ad["Concept"].lower() or f"row {i}", ad)
        ideas[rival] = seen
        dated = [a for a in ads if a["days"] is not None]
        oldest = max(dated, key=lambda a: a["days"]) if dated else None
        first = f"{oldest['Concept'] or 'no name'}, {oldest['days']} days" if oldest else "not shown"
        checks = ", ".join(sorted({f"{a['Checked']} {a['Country']} {a['Library']}" for a in ads}))
        offers = "; ".join(sorted({a.get("Offer", "") for a in ads} - {""})) or "none logged"
        print(f"| {rival} | {checks} | {len(ads)} | {len(seen)} | {counts(a['Format'] for a in ads)} | {first} | "
              f"{len({a.get('Page', '') for a in ads} - {''})} | {offers} |")

    print("\n## Angles, counted by idea\n")
    print("| Angle | " + " | ".join(by_rival) + " | Used by |")
    print("|---|" + "---|" * (len(by_rival) + 1))
    for angle in ANGLES:
        row = [sum(1 for a in ideas[r].values() if a["Angle"] == angle) for r in by_rival]
        used = sum(1 for n in row if n)
        label = "nobody" if not used else "everyone" if used == len(row) else f"{used} of {len(row)}"
        print(f"| {angle} | " + " | ".join(map(str, row)) + f" | {label} |")

    print(f"\n## Ideas running {args.long} days or more\n")
    long_run = []
    for rival, ads in by_rival.items():
        versions = defaultdict(list)
        for ad in ads:
            versions[ad["Concept"].lower() or ad["Evidence"]].append(ad)
        for same in versions.values():
            dated = [a for a in same if a["days"] is not None]
            oldest = max(dated, key=lambda a: a["days"]) if dated else None
            if oldest and oldest["days"] >= args.long:
                long_run.append((oldest["days"], rival, len(same), oldest))
    if long_run:
        print("| Competitor | Idea | Days | Versions logged | Angle | Opening line |")
        print("|---|---|---|---|---|---|")
        for days, rival, versions, ad in sorted(long_run, key=lambda i: -i[0]):
            print(f"| {rival} | {ad['Concept'] or 'no name'} | {days} | {versions} | {ad['Angle']} | {ad.get('Hook', '') or 'not logged'} |")
    else:
        print("None in the log.")

    if len({r["Country"] for r in rows}) > 1:
        faults.append("the log mixes countries, so compare competitors one country at a time")
    if len({r["Library"] for r in rows}) > 1:
        faults.append("the log mixes libraries, which count and show ads in different ways")
    print(f"\n## {len(faults)} thing(s) to settle in the log\n")
    print("\n".join(f"- {f}" for f in faults) or "None.")
    print("\nThese are counts of what was logged on the day. Spend, reach and results are not in them.")


if __name__ == "__main__":
    main()
