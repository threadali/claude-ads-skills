"""Read a tracking sheet and list what is wrong or unproven before anyone calls the job done.

Standard library only. Reads the file as data, prints Markdown and changes nothing.

    python check_plan.py tracking-sheet.csv

Columns: Conversion, Platform, Trigger, Sent from, Role, Count, Value, Currency, ID, Tested, Evidence
  Sent from  browser, server, both or import
  Role       primary or secondary
  ID         what stops a double count, such as order number or event ID
  Tested     a date like 2026-12-02, or empty
  Evidence   seen in a test, seen in the account, reported or empty

Exit code 0 means no fault was found in the sheet. It cannot see the site or the account.
"""
import argparse
import collections
import csv
import datetime
import re
import sys

COLUMNS = ("conversion", "platform", "trigger", "sent from", "role", "count", "value", "currency", "id", "tested", "evidence")
WEAK = re.compile(r"\b(click|clicks|clicked|tap|taps|page ?view|form view|scroll|hover|opens?)\b", re.I)
SALE = re.compile(r"purchase|order|sale\b", re.I)
LEAD = re.compile(r"lead|form|call|book|quote|demo|sign.?up", re.I)


def main():
    parser = argparse.ArgumentParser(description="Check a conversion tracking sheet.")
    parser.add_argument("sheet")
    args = parser.parse_args()
    with open(args.sheet, encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        reader.fieldnames = [(name or "").strip().lower() for name in reader.fieldnames or []]
        absent = [c for c in COLUMNS if c not in reader.fieldnames]
        if absent:
            sys.exit(f"Missing columns: {', '.join(absent)}")
        rows = [{c: (row.get(c) or "").strip() for c in COLUMNS} for row in reader]
    rows = [row for row in rows if row["conversion"]]
    if not rows:
        sys.exit("The sheet has no rows.")

    faults, unproven = [], []
    primary = collections.defaultdict(list)
    for n, row in enumerate(rows, 2):  # line numbers as a spreadsheet shows them
        name = f"line {n}, {row['conversion']} on {row['platform']}"
        role, source = row["role"].lower(), row["sent from"].lower()
        is_sale = bool(SALE.search(row["conversion"]))
        if role not in ("primary", "secondary"):
            faults.append((name, "Role is not primary or secondary"))
        if role == "primary":
            primary[(row["platform"].lower(), row["conversion"].lower())].append(n)
            if WEAK.search(row["trigger"]):
                faults.append((name, f"Primary, and the trigger reads like a click or a view: {row['trigger']}"))
            if not row["trigger"]:
                faults.append((name, "No trigger written down"))
        if source not in ("browser", "server", "both", "import"):
            faults.append((name, "Sent from is not browser, server, both or import"))
        if source == "both" and not row["id"]:
            faults.append((name, "Sent from browser and server with no shared ID, so it can count twice"))
        if is_sale and role == "primary":
            for column in ("value", "currency", "id"):
                if not row[column] and not (column == "id" and source == "both"):  # named above already
                    faults.append((name, f"A sale with no {column}"))
            if row["count"].lower().startswith("one"):
                faults.append((name, "A sale that counts one"))
        elif role == "primary" and LEAD.search(row["conversion"]) and row["count"].lower().startswith("every"):
            faults.append((name, "A lead that counts every"))
        try:
            tested = bool(datetime.date.fromisoformat(row["tested"]))
        except ValueError:
            tested = False
            if row["tested"]:
                faults.append((name, f"Tested must be a date like 2026-12-02, found {row['tested']}"))
        if not tested or not row["evidence"].lower().startswith("seen in a test"):
            unproven.append((name, row["role"] or "no role", row["evidence"] or "nothing written"))
    for (platform, conversion), lines in primary.items():
        if len(lines) > 1:
            faults.append((f"lines {', '.join(map(str, lines))}, {conversion} on {platform}",
                           f"{len(lines)} primary rows for one outcome on one platform"))

    print(f"## Tracking sheet, {len(rows)} rows\n")
    print("### Faults\n")
    if faults:
        print("| Where | Fault |\n|---|---|")
        for where, what in faults:
            print(f"| {where} | {what} |")
    else:
        print("None in the sheet.")
    print("\n### Not proven by a test\n")
    if unproven:
        print("| Where | Role | Evidence |\n|---|---|---|")
        for row in unproven:
            print(f"| {' | '.join(row)} |")
    else:
        print("None. Every row was seen in a test.")
    ready = not faults and not any(role.lower() == "primary" for _, role, _ in unproven)
    print(f"\n{'Ready. Every primary row was seen in a test.' if ready else 'Not ready. A primary row has a fault or no test behind it.'}")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
