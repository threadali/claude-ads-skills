"""Work out the tables of a monthly ads report, so no figure in it is typed by hand.

Standard library only. Reads the file as data and prints Markdown.
It changes nothing in any ad account.

    python report_sums.py months.csv --target-cpa 126.90 --target-roas 3.70

One row for each period and source, with the columns period, source, spend, conversions, value
and setting (how that source counts). The business's own count uses a source called Own records.
The last period in the file is the month being reported. The one before it is the comparison.
Leave a cell empty when a figure is missing. It is printed as missing and never as zero.
"""
import argparse
import csv
import math
import re
import sys

OWN = ("own records", "own", "store", "crm")


def number(cell):
    cleaned = re.sub(r"[^0-9.\-]", "", cell or "")
    try:
        return float(cleaned)
    except ValueError:
        return None


def ratio(top, bottom):
    return top / bottom if top is not None and bottom else None


def show(value, whole=False):
    if value is None:
        return "missing"
    return f"{value:,.0f}" if whole and value == int(value) else f"{value:,.2f}"


def change(now, before):
    if now is None or not before:
        return "none"
    text = f"{(now - before) / before:+.0%}"
    return "0%" if text in ("+0%", "-0%") else text


def load(path):
    with open(path, encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        names = {(n or "").strip().lower() for n in reader.fieldnames or []}
        missing = {"period", "source", "spend", "conversions"} - names
        if missing:
            sys.exit("Missing column(s) " + ", ".join(sorted(missing)))
        rows = []
        for raw in reader:
            row = {(k or "").strip().lower(): (v or "").strip() for k, v in raw.items() if not isinstance(v, list)}
            if row.get("period"):
                rows.append(row)
    return rows


def main():
    parser = argparse.ArgumentParser(description="Work out the tables of a monthly ads report.")
    parser.add_argument("file")
    parser.add_argument("--target-cpa", type=float)
    parser.add_argument("--target-roas", type=float)
    args = parser.parse_args()

    periods = {}
    for row in load(args.file):
        source = "Own records" if row["source"].lower() in OWN else row["source"]
        month = periods.setdefault(row["period"], {})
        if source in month:
            sys.exit(f"{source} appears twice in {row['period']}. Keep one row for each source.")
        month[source] = {
            "spend": number(row["spend"]), "conv": number(row["conversions"]),
            "value": number(row.get("value")), "setting": row.get("setting") or "not stated",
        }
    if not periods:
        sys.exit("No rows found.")
    names = list(periods)
    now_name, before_name = names[-1], names[-2] if len(names) > 1 else None
    now, before = periods[now_name], periods.get(before_name, {})
    own, own_before = now.get("Own records"), before.get("Own records", {})
    notes = []

    print(f"## {now_name}" + (f" against {before_name}" if before_name else "") + "\n")
    if own:
        target_cpa = f"{args.target_cpa:,.2f} or less" if args.target_cpa else ""
        target_roas = f"{args.target_roas:,.2f} or more" if args.target_roas else ""
        lines = [
            ("Ad spend", own["spend"], own_before.get("spend"), "", False),
            ("Conversions", own["conv"], own_before.get("conv"), "", True),
            ("Value", own["value"], own_before.get("value"), "", False),
            ("Cost per conversion", ratio(own["spend"], own["conv"]),
             ratio(own_before.get("spend"), own_before.get("conv")), target_cpa, False),
            ("Return on ad spend", ratio(own["value"], own["spend"]),
             ratio(own_before.get("value"), own_before.get("spend")), target_roas, False),
        ]
        print("| From the business's own records | This period | Period before | Change | Target |")
        print("|---|---|---|---|---|")
        for label, value, past, target, whole in lines:
            print(f"| {label} | {show(value, whole)} | {show(past, whole)} | {change(value, past)} | {target} |")
        cpa = lines[3][1]
        if args.target_cpa and cpa is not None:
            gap = (cpa - args.target_cpa) / args.target_cpa
            notes.append(f"Cost per conversion is {abs(gap):.0%} {'over' if gap > 0 else 'under'} the target.")
        roas = lines[4][1]
        if args.target_roas and roas is not None:
            notes.append(f"Return is {'below' if roas < args.target_roas else 'at or above'} the target.")
        if own["conv"] is not None and own_before.get("conv") is not None:
            diff = own["conv"] - own_before["conv"]
            wobble = 2 * math.sqrt(own["conv"] + own_before["conv"])
            if abs(diff) <= wobble:
                notes.append(f"Conversions moved by {diff:+,.0f}. With counts this size a move of up to about "
                             f"{wobble:,.0f} can be chance alone, so do not present it as proof that a change worked.")
            else:
                notes.append(f"Conversions moved by {diff:+,.0f}, more than the {wobble:,.0f} or so that chance alone explains.")
    else:
        notes.append("No Own records row for this period. The headline has to be marked as platform reported.")

    platforms = {k: v for k, v in now.items() if k != "Own records"}
    if platforms:
        print("\n| Platform | Spend | Conversions it reports | Cost per conversion | Before | How it counts |")
        print("|---|---|---|---|---|---|")
        for name, row in platforms.items():
            past = before.get(name, {})
            print(f"| {name} | {show(row['spend'])} | {show(row['conv'], True)} | {show(ratio(row['spend'], row['conv']))} "
                  f"| {show(ratio(past.get('spend'), past.get('conv')))} | {row['setting']} |")
            if past and past["setting"] != row["setting"]:
                notes.append(f"{name} counted in another way in {before_name}. Its two periods cannot be compared.")
            if row["setting"] == "not stated":
                notes.append(f"{name} has no counting method. Add its attribution setting.")
        spends = [r["spend"] for r in platforms.values()]
        if own and own["spend"] is not None and None not in spends and abs(sum(spends) - own["spend"]) > 0.01 * max(own["spend"], 1):
            notes.append(f"Platform spend adds up to {sum(spends):,.2f} and the headline spend is {own['spend']:,.2f}. Explain the gap.")
        claims = [r["conv"] for r in platforms.values()]
        if own and own["conv"] is not None and None not in claims:
            notes.append(f"The platforms claim {sum(claims):,.0f} between them and the business recorded {own['conv']:,.0f}. "
                         "Never use the first figure as a total.")

    print("\n**Notes for the writer**\n")
    for note in notes:
        print(f"- {note}")


if __name__ == "__main__":
    main()
