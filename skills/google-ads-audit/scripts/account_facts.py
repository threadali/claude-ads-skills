"""Count the facts a Google Ads audit rests on, from up to three exports.

Standard library only. Reads files as data, prints Markdown and changes nothing.

    python account_facts.py --campaigns campaigns.csv --target-cpa 50
    python account_facts.py --campaigns c.csv --keywords k.csv --conversions a.csv --target-cpa 50

Title rows above the header and total rows below it are skipped.
Every line printed is something to open and read. None of it is a verdict.
"""
import argparse
import collections
import csv
import re
import sys

CAMPAIGN = {
    "name": ("campaign", "campaign name"),
    "cost": ("cost", "spend", "amount spent"),
    "conv": ("conversions", "conv."),
    "lost_budget": ("search lost is (budget)", "search lost impression share (budget)", "lost is (budget)"),
    "lost_rank": ("search lost is (rank)", "search lost impression share (rank)", "lost is (rank)"),
}
KEYWORD = {
    "name": ("keyword", "search keyword"),
    "match": ("match type", "search keyword match type"),
    "campaign": ("campaign", "campaign name"),
    "group": ("ad group", "ad group name"),
    "status": ("keyword status", "status", "search keyword status"),
    "cost": ("cost", "spend"),
    "conv": ("conversions", "conv."),
    "clicks": ("clicks",),
}
ACTION = {
    "name": ("conversion action", "conversion name", "name"),
    "source": ("conversion source", "source"),
    "category": ("goal", "category", "conversion category", "conversion action category"),
    "role": ("action optimization", "action optimisation", "optimization", "primary/secondary"),
    "count": ("count", "counting"),
    "conv": ("conversions", "conv.", "all conv."),
}
SOFT = re.compile(r"page.?view|scroll|click|engage|time on|session|visit|view content|directions", re.I)
SALE = re.compile(r"purchase|sale|order|transaction", re.I)
LEAD = re.compile(r"lead|form|contact|call|book|quote|appointment|sign.?up|demo", re.I)


def number(cell):
    """Read 1,234.50 and 1.234,50 and $12 and 22% and '< 10%'. Blank or dashes give 0."""
    text = re.sub(r"[^0-9.,\-]", "", cell or "")
    if re.search(r",\d{1,2}$", text):
        text = text.replace(".", "").replace(",", ".")
    try:
        return float(text.replace(",", ""))
    except ValueError:
        return 0.0


def encoding_of(path):
    with open(path, "rb") as handle:
        return "utf-16" if handle.read(2) in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"


def load(path, columns, needed):
    with open(path, encoding=encoding_of(path), newline="") as handle:
        text = handle.read()
    delimiter = "\t" if text[:4096].count("\t") > text[:4096].count(",") else ","
    rows = list(csv.reader(text.splitlines(), delimiter=delimiter))
    index = {}
    for at, row in enumerate(rows):
        header = [cell.strip().lower() for cell in row]
        index = {key: header.index(name) for key, names in columns.items()
                 for name in reversed(names) if name in header}
        if all(key in index for key in needed):
            break
    else:
        sys.exit(f"{path}: no header row with these columns: {', '.join(columns[k][0] for k in needed)}")
    out = []
    for row in rows[at + 1:]:
        if len(row) <= max(index[k] for k in needed):
            continue
        name = row[index["name"]].strip()
        if not name or name == "--" or any(cell.strip().lower().startswith("total") for cell in row[:2]):
            continue
        out.append({key: (row[i].strip() if i < len(row) else "") for key, i in index.items()})
    return out


def table(headers, rows):
    print("| " + " | ".join(headers) + " |")
    print("|" + "---|" * len(headers))
    for row in rows:
        print("| " + " | ".join(str(cell).replace("|", "/") for cell in row) + " |")


def money(x):
    return f"{x:,.2f}"


def campaigns(path, target):
    totals = {}
    segmented = False
    for r in load(path, CAMPAIGN, ("name", "cost", "conv")):
        segmented = segmented or r["name"] in totals
        t = totals.setdefault(r["name"], {"cost": 0.0, "conv": 0.0,
                                          "lb": r.get("lost_budget", ""), "lr": r.get("lost_rank", "")})
        t["cost"] += number(r["cost"])
        t["conv"] += number(r["conv"])
    spend = sum(t["cost"] for t in totals.values())
    conv = sum(t["conv"] for t in totals.values())
    if not spend:
        sys.exit(f"{path}: no spend in this file")
    print("\n## Campaigns\n")
    print(f"Spend {money(spend)}, conversions {conv:,.1f}, cost per conversion {money(spend / conv) if conv else 'none'}.\n")
    rows, capped, over = [], [], []
    for name, t in sorted(totals.items(), key=lambda kv: -kv[1]["cost"]):
        cpa = t["cost"] / t["conv"] if t["conv"] else None
        note = ""
        if target:
            if cpa is None and t["cost"] >= target:
                note = "over the target cost with no conversion"
                over.append(name)
            elif cpa is not None and cpa > target:
                note = "over target"
                over.append(name)
            elif cpa is not None and not t["lb"].startswith("<") and number(t["lb"]) >= 10 and not segmented:
                note = "under target and held back by budget"
                capped.append(name)
        lost = ("read per segment",) * 2 if segmented else (t["lb"] or "not in file", t["lr"] or "not in file")
        rows.append((name, money(t["cost"]), f"{100 * t['cost'] / spend:.0f}%", f"{t['conv']:.1f}",
                     money(cpa) if cpa else "none", *lost, note))
    table(["Campaign", "Cost", "Share of spend", "Conversions", "Cost per conversion",
           "Lost to budget", "Lost to rank", "Look at"], rows)
    if not target:
        print("\nNo --target-cpa given, so no campaign is marked over or under.")
    elif capped and over:
        print(f"\nCheck 4.3. Under target and capped: {', '.join(capped)}. Over target: {', '.join(over)}. "
              "Leave brand out of this comparison.")
    few = [name for name, t in totals.items() if t["conv"] < 30]
    if few:
        print(f"\nCheck 4.1. Under 30 conversions in this file: {', '.join(few)}. "
              "Compare with the bid strategy and the length of the window.")


def keywords(path, target, top):
    rows = load(path, KEYWORD, ("name", "campaign", "group", "cost"))
    live = [r for r in rows if not re.search(r"paused|removed", r.get("status", ""), re.I)]
    print("\n## Keywords\n")
    print(f"{len(rows):,} keywords read, {len(live):,} not marked paused or removed.\n")
    places = collections.defaultdict(list)
    for r in live:
        text = re.sub(r'[\[\]"+]', "", r["name"]).lower()
        places[(" ".join(text.split()), r.get("match", "").lower())].append(r)
    doubles = [(k, v) for k, v in places.items() if len({(r["campaign"], r["group"]) for r in v}) > 1]
    doubles.sort(key=lambda kv: -sum(number(r["cost"]) for r in kv[1]))
    print("### The same keyword and match type in more than one place (check 2.4)\n")
    if doubles:
        table(["Keyword", "Match type", "Where", "Cost together"],
              [(k[0], k[1] or "not in file", "; ".join(f"{r['campaign']} > {r['group']}" for r in v),
                money(sum(number(r["cost"]) for r in v))) for k, v in doubles[:top]])
        print("\nNot a fault when the campaigns reach different places or languages.")
    else:
        print("None.")
    print("\n### Keywords over the cost floor with no conversion (check 3.6)\n")
    if not target or not rows or "conv" not in rows[0]:
        print("Skipped. This needs --target-cpa and a conversions column.")
        return
    idle = sorted((r for r in live if number(r["conv"]) == 0 and number(r["cost"]) >= target),
                  key=lambda r: -number(r["cost"]))
    if idle:
        table(["Keyword", "Match type", "Campaign", "Ad group", "Clicks", "Cost"],
              [(r["name"], r.get("match", ""), r["campaign"], r["group"], r.get("clicks", "") or "not in file",
                money(number(r["cost"]))) for r in idle[:top]])
        print("\nRead the search terms, then the page, then the bid before calling any of these waste.")
    else:
        print("None.")


def conversions(path):
    rows = load(path, ACTION, ("name", "role"))
    primary = [r for r in rows if r["role"].lower().startswith("primary")]
    print("\n## Conversion actions\n")
    print(f"{len(rows)} actions, {len(primary)} primary.\n")
    notes = []
    kinds = collections.defaultdict(list)
    for r in primary:
        label = f"{r['name']} {r.get('category', '')}"
        kind = "sale" if SALE.search(label) else "lead" if LEAD.search(label) else r.get("category", "") or "other"
        kinds[kind].append(r)
        count = r.get("count", "").lower()
        if SOFT.search(label) and kind != "sale":
            notes.append(("1.1", r["name"], "Primary, and the name reads like a helper step"))
        if kind == "lead" and count.startswith("every"):
            notes.append(("1.4", r["name"], "Looks like a lead and counts every"))
        if kind == "sale" and count.startswith("one"):
            notes.append(("1.4", r["name"], "Looks like a sale and counts one"))
        if "conv" in r and number(r["conv"]) == 0:
            notes.append(("1.10", r["name"], "Primary with no conversion in this file"))
    for kind, group in kinds.items():
        if len(group) > 1:
            listed = "; ".join(f"{r['name']} ({r.get('source', '') or 'source not in file'})" for r in group)
            notes.append(("1.3", listed, f"{len(group)} primary actions of the kind {kind}. "
                                         "Test whether one event reaches both"))
    if not primary:
        notes.append(("1.1", "whole account", "No primary action, so bidding has nothing to aim at"))
    if notes:
        table(["Check", "Action", "Look at"], sorted(notes, key=lambda n: int(n[0].split(".")[1])))
    else:
        print("Nothing stands out in the settings. Still compare the count with the business's own records.")


def main():
    parser = argparse.ArgumentParser(description="Facts for a Google Ads audit from CSV exports.")
    parser.add_argument("--campaigns")
    parser.add_argument("--keywords")
    parser.add_argument("--conversions")
    parser.add_argument("--target-cpa", type=float, help="most you can pay for one conversion")
    parser.add_argument("--top", type=int, default=20, help="rows per keyword table")
    args = parser.parse_args()
    if not (args.campaigns or args.keywords or args.conversions):
        parser.error("give at least one of --campaigns, --keywords, --conversions")
    print("# Google Ads account facts")
    if args.conversions:
        conversions(args.conversions)
    if args.campaigns:
        campaigns(args.campaigns, args.target_cpa)
    if args.keywords:
        keywords(args.keywords, args.target_cpa, args.top)
    for name in ("conversions", "campaigns", "keywords"):
        if not getattr(args, name):
            print(f"\nSkipped {name}: no export supplied. Mark its checks Not checked.")


if __name__ == "__main__":
    main()
