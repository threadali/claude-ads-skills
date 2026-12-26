"""Set ad spend beside what became of the leads, campaign by campaign.

Standard library only. Reads two CSV files, prints Markdown and changes nothing.

    python lead_quality.py spend.csv leads.csv --target-cost 201.60 --lead-to-customer 0.04

spend.csv  Campaign, Spend                     one row per campaign, same dates as the leads
leads.csv  Campaign, Created, Reached, Qualified, Won
           Reached, Qualified and Won hold yes, no or nothing. Nothing means not known yet.
           Leave names, emails and phone numbers out of the file. They are not needed.

Cost per qualified lead is shown as a range while leads are still undecided. The low end is what it
would be if every undecided lead turned out qualified, the high end if none did.
"""
import argparse
import csv
import sys
from collections import defaultdict


def load(path, needed):
    with open(path, encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        reader.fieldnames = [n.strip() for n in reader.fieldnames or []]
        missing = [n for n in needed if n not in reader.fieldnames]
        if missing:
            sys.exit(f"{path} has no column called {', '.join(missing)}")
        return [{n: (r[n] or "").strip() for n in needed} for r in reader if (r["Campaign"] or "").strip()]


def mark(value, where):
    value = value.lower()
    if value not in ("yes", "no", ""):
        sys.exit(f"{where} holds '{value}'. Use yes, no or nothing.")
    return value


def money(spend, count):
    return f"{spend / count:,.2f}" if count else "none yet"


def main():
    parser = argparse.ArgumentParser(description="Cost per lead, per qualified lead and per deal.")
    parser.add_argument("spend")
    parser.add_argument("leads")
    parser.add_argument("--target-cost", type=float, help="most the business will pay for a lead")
    parser.add_argument("--lead-to-customer", type=float, help="share of leads that become customers, such as 0.04")
    args = parser.parse_args()

    spend = defaultdict(float)
    for row in load(args.spend, ["Campaign", "Spend"]):
        try:
            spend[row["Campaign"]] += float(row["Spend"].replace(",", ""))
        except ValueError:
            sys.exit(f"The spend of {row['Campaign']} is not a number.")
    leads = defaultdict(list)
    for number, row in enumerate(load(args.leads, ["Campaign", "Created", "Reached", "Qualified", "Won"]), 2):
        for name in ("Reached", "Qualified", "Won"):
            row[name] = mark(row[name], f"Row {number}, column {name}")
        leads[row["Campaign"]].append(row)

    print("| Campaign | Spend | Leads | Cost per lead | Not reached | Qualified | Undecided | Cost per qualified lead | Won | Cost per customer |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    notes = []
    for name in sorted(set(spend) | set(leads)):
        rows, cost = leads.get(name, []), spend.get(name, 0.0)
        good = sum(r["Qualified"] == "yes" for r in rows)
        open_ = sum(r["Qualified"] == "" for r in rows)
        won = sum(r["Won"] == "yes" for r in rows)
        silent = sum(r["Reached"] != "yes" for r in rows)
        if open_:
            shown = f"{money(cost, good + open_)} to {money(cost, good)}"
        else:
            shown = money(cost, good)
        print(f"| {name} | {cost:,.2f} | {len(rows)} | {money(cost, len(rows))} | {silent} | {good} | {open_} | {shown} | {won} | {money(cost, won)} |")
        if name not in spend:
            notes.append(f"{name} has leads and no spend. Check that the names match in both files")
        elif not rows:
            notes.append(f"{name} has spend and no leads. Check the names, then the lead hand over")
        if args.target_cost and rows and cost / len(rows) > args.target_cost:
            notes.append(f"{name} pays {cost / len(rows):,.2f} a lead, over the limit of {args.target_cost:,.2f}")
        if rows and silent > len(rows) / 3:
            notes.append(f"{name} has {silent} of {len(rows)} leads nobody reached, so its quality is not known yet")
        if rows and open_ > len(rows) / 3:
            notes.append(f"{name} has {open_} of {len(rows)} leads undecided, so read the range and make no call")
    total = sum(len(r) for r in leads.values())
    if args.lead_to_customer:
        won = sum(r["Won"] == "yes" for rows in leads.values() for r in rows)
        notes.append(f"{total} leads at {args.lead_to_customer:.0%} would give about {total * args.lead_to_customer:.1f} customers in the end. {won} are won so far")
    print("\n**To read with the table**\n")
    print("\n".join(f"- {n}" for n in notes) or "- Nothing stands out.")


if __name__ == "__main__":
    main()
