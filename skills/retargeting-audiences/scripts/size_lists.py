"""Work out what each retargeting list can sensibly spend. Standard library only.

    python size_lists.py lists.csv --planned 1000
    python size_lists.py lists.csv --planned 1000 --floor 100 --target-cpa 126.90

One row per list with the columns List, People, Impressions per week and Cost per thousand.
Window days and Sales a week are optional. People means those the platform says it can reach now.

    --planned     what was going to be spent on retargeting each week
    --floor       the smallest list the platform will serve (read it on the platform's help page)
    --target-cpa  the most one sale may cost

It prints Markdown and changes nothing. It does not know how far the lists overlap.
"""
import argparse
import csv
import re
import sys

NEEDED = ("list", "people", "impressions per week", "cost per thousand")


def number(text):
    text = re.sub(r"[^\d.]", "", text or "")
    try:
        return float(text)
    except ValueError:
        return None


def main():
    parser = argparse.ArgumentParser(description="Work out what each retargeting list can sensibly spend.")
    parser.add_argument("file")
    parser.add_argument("--planned", type=float)
    parser.add_argument("--floor", type=float)
    parser.add_argument("--target-cpa", type=float)
    args = parser.parse_args()
    with open(args.file, encoding="utf-8-sig", newline="") as handle:
        rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k and not isinstance(v, list)}
                for r in csv.DictReader(handle)]
    missing = [c for c in NEEDED if not rows or c not in rows[0]]
    if missing:
        sys.exit("Missing column(s) " + ", ".join(missing))

    print("| List | People | Seen per person in a week | Weekly budget | Seen in the whole window | Reading |")
    print("|---|---|---|---|---|---|")
    total, notes = 0.0, []
    for r in rows:
        people, seen, cpm = (number(r[c]) for c in NEEDED[1:])
        if not people or not seen or not cpm:
            print(f"| {r['list']} | {r['people'] or 'not checked'} | | | | A figure is missing, so no budget |")
            continue
        budget = people * seen * cpm / 1000
        window = number(r.get("window days"))
        whole = f"{seen * window / 7:,.0f}" if window else "no window"
        reading = "Can carry its own budget"
        if args.floor and people < args.floor:
            reading, shown = "Under the floor. Merge it into a wider list", "0.00"
        else:
            total += budget
            shown = f"{budget:,.2f}"
        print(f"| {r['list']} | {people:,.0f} | {seen:g} | {shown} | {whole} | {reading} |")
        sales = number(r.get("sales a week"))
        if sales is not None and args.target_cpa and shown != "0.00":
            if sales:
                notes.append(f"{r['list']} would cost {budget / sales:,.2f} per sale if the platform's {sales:g} sales a week were all "
                             f"caused by ads, against {args.target_cpa:,.2f}. Many of them would have come anyway.")
            else:
                notes.append(f"{r['list']} has no sales yet.")
    print(f"\nThe lists can use about {total:,.2f} a week, or {total * 30.4 / 7:,.2f} a month.")
    if args.planned:
        gap = args.planned - total
        if gap > 0:
            print(f"The plan was {args.planned:,.2f} a week, which is {gap:,.2f} more than they can use at this frequency.")
            if total:
                print(f"Spending it all would show each person the ads about {args.planned / total:.1f} times as often.")
        else:
            print(f"The plan of {args.planned:,.2f} a week fits.")
    for note in notes:
        print(f"- {note}")
    print("\nSomeone in two lists is counted twice unless the narrower list is excluded from the wider one.")


if __name__ == "__main__":
    main()
