"""Two sums for the money gate, the verdict from the 20 marks and the return on the last budget increase.

Standard library only. Changes nothing in any ad account.

    python money_gate.py verdict marks.csv
    python money_gate.py increase --before 3000 40 --after 4200 48 --limit 120

marks.csv needs the columns Check and Mark. Marks are Pass, Part, Fail, Not checked, Does not apply.
increase takes spend and sales for two periods of the same length, sales from the business's own records.
"""
import argparse
import csv
import math
import sys

CRITICAL = ("T1", "T2", "T3", "P1", "M1")
MONEY = ("P2", "P3")
CHECKS = [f"{area}{n}" for area, last in (("T", 4), ("P", 4), ("R", 4), ("M", 4), ("C", 4)) for n in range(1, last + 1)]
MARKS = {"pass": "Pass", "part": "Part", "fail": "Fail", "not checked": "Not checked", "does not apply": "Does not apply"}


def read_marks(path):
    with open(path, encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        names = {(name or "").strip().lower(): name for name in reader.fieldnames or []}
        if "check" not in names or "mark" not in names:
            sys.exit("The file needs the columns Check and Mark.")
        marks = {}
        for row in reader:
            check = (row[names["check"]] or "").strip().upper()
            mark = MARKS.get((row[names["mark"]] or "").strip().lower())
            if not check:
                continue
            if check not in CHECKS:
                sys.exit(f"Unknown check {check}.")
            if mark is None:
                sys.exit(f"{check}: the mark must be one of {', '.join(MARKS.values())}.")
            marks[check] = mark
    return marks


def verdict(path):
    given = read_marks(path)
    marks = {check: given.get(check, "Not checked") for check in CHECKS}
    absent = [check for check in CHECKS if check not in given]
    stop = [c for c in CRITICAL if marks[c] == "Fail"]
    unknown = [c for c in CRITICAL + MONEY if marks[c] == "Not checked"]
    half = [c for c in CRITICAL if marks[c] == "Part"]
    money = [c for c in MONEY if marks[c] in ("Fail", "Part")]
    others = [c for c in CHECKS if c not in CRITICAL + MONEY and marks[c] in ("Fail", "Part")]
    if stop:
        name, why = "Stop new spend", f"critical check failed: {', '.join(stop)}"
    elif unknown:
        name, why = "Not decided", f"no evidence yet for {', '.join(unknown)}"
    elif half or money or len(others) >= 3:
        parts = []
        if half:
            parts.append(f"critical check only partly holds: {', '.join(half)}")
        if money:
            parts.append(f"profit check not passed: {', '.join(money)}")
        if len(others) >= 3:
            parts.append(f"{len(others)} other checks fail or partly hold")
        name, why = "Fix first", "; ".join(parts)
    else:
        name, why = "Scale", "critical and profit checks pass and fewer than three others fail or partly hold"
    print("## Money gate\n")
    print("| Mark | Checks |\n|---|---|")
    for mark in MARKS.values():
        print(f"| {mark} | {', '.join(c for c in CHECKS if marks[c] == mark) or 'none'} |")
    apply = [c for c in CHECKS if marks[c] != "Does not apply"]
    seen = [c for c in apply if marks[c] != "Not checked"]
    print(f"\nChecks with evidence, {len(seen)} of {len(apply)}.")
    print(f"\nVerdict: {name} ({why}).")
    if absent:
        print(f"\nNot in the file and counted as Not checked: {', '.join(absent)}.")
    if name != "Scale" and others:
        print(f"\nAlso to fix: {', '.join(others)}.")


def increase(before, after, limit):
    (spend0, sales0), (spend1, sales1) = before, after
    if spend1 <= spend0:
        sys.exit("The second period must have the higher spend.")
    more_spend, more_sales = spend1 - spend0, sales1 - sales0
    noise = math.sqrt(max(sales0 + sales1, 1))
    rows = [
        ("Average cost per sale before", f"{spend0 / sales0:,.2f}" if sales0 else "no sales"),
        ("Average cost per sale after", f"{spend1 / sales1:,.2f}" if sales1 else "no sales"),
        ("Extra spend", f"{more_spend:,.2f}"),
        ("Extra sales", f"{more_sales:,.0f}"),
        ("Cost of each extra sale", f"{more_spend / more_sales:,.2f}" if more_sales > 0 else "no extra sales"),
        ("Break even cost per sale", f"{limit:,.2f}"),
        ("Swing that chance alone often makes", f"about {noise:,.0f} sales either way"),
    ]
    print("## Return on the last increase\n")
    print("| Measure | Value |\n|---|---|")
    for row in rows:
        print(f"| {row[0]} | {row[1]} |")
    low, high = more_sales - 2 * noise, more_sales + 2 * noise
    needed = more_spend / limit
    print(f"\nThe extra spend needed {needed:,.1f} extra sales to pay for itself.")
    if low >= needed:
        print("Reads as Pass. Even the low end of the range covers it.")
    elif high < needed:
        print("Reads as Fail. Even the high end of the range does not cover it.")
    else:
        lean = "covers" if more_sales >= needed else "does not cover"
        print(f"Too close to call. The middle figure {lean} it, and chance could turn that round. "
              "Mark P3 as Part, hold the budget and add more weeks.")
    print("Season, prices and other channels can also move sales. Compare with what they did in the same weeks.")


def main():
    parser = argparse.ArgumentParser(description="Sums for the money gate.")
    commands = parser.add_subparsers(dest="command", required=True)
    one = commands.add_parser("verdict", help="verdict from the 20 marks")
    one.add_argument("marks")
    two = commands.add_parser("increase", help="return on the last budget increase")
    two.add_argument("--before", nargs=2, type=float, required=True, metavar=("SPEND", "SALES"))
    two.add_argument("--after", nargs=2, type=float, required=True, metavar=("SPEND", "SALES"))
    two.add_argument("--limit", type=float, required=True, help="break even cost per sale")
    args = parser.parse_args()
    if args.command == "verdict":
        verdict(args.marks)
    else:
        if args.limit <= 0:
            parser.error("--limit must be above zero")
        increase(args.before, args.after, args.limit)


if __name__ == "__main__":
    main()
