"""Check a keyword list before anyone uploads it. Standard library only.

    python check_keywords.py keywords.csv --negatives negatives.csv
    python check_keywords.py keywords.csv --budget 3000 --rate 2.5 --target-cpa 126.90

The list is a CSV with one row per keyword and these columns.
    Theme, Keyword, Tier, Match type, Landing page, Source
Volume and Click cost are optional. Leave them empty when no tool or account gave them.
The negatives file has Negative and Match type (broad, phrase or exact).

    --budget      monthly budget
    --rate        percent of clicks that convert, from the account or an assumption you name
    --target-cpa  what one conversion may cost

It compares words. It cannot tell what a search means or whether a page fits. It changes nothing.
"""
import argparse
import csv
import re
import sys
from collections import OrderedDict

NEEDED = ("theme", "keyword", "tier", "match type", "landing page", "source")
TOOLS = re.compile(r"planner|tool|semrush|ahrefs|microsoft|bing|google ads|export|trends|console", re.I)
GUIDE_WORDS = ("how to", "what is", "why ", "benefits", "ideas", "examples", "guide", "template", "diy")


def rows_of(path, needed):
    with open(path, encoding="utf-8-sig", newline="") as handle:
        rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k and not isinstance(v, list)}
                for r in csv.DictReader(handle)]
    if not rows:
        sys.exit(f"{path} has no rows.")
    missing = [c for c in needed if c not in rows[0]]
    if missing:
        sys.exit(f"{path} is missing the column(s) " + ", ".join(missing))
    return rows


def number(text):
    text = re.sub(r"[^\d.]", "", text or "")
    try:
        return float(text)
    except ValueError:
        return None


def words(text):
    return re.sub(r"[^\w\s]", " ", text.lower()).split()


def meaning(text):
    """Same words in any order, a plural s ignored."""
    return tuple(sorted(w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w for w in words(text)))


def blocked(negative, kind, keyword):
    neg, key = words(negative), words(keyword)
    if kind.startswith("exact"):
        return neg == key
    if kind.startswith("phrase"):
        return f" {' '.join(neg)} " in f" {' '.join(key)} "
    return set(neg) <= set(key)


def main():
    parser = argparse.ArgumentParser(description="Check a keyword list before anyone uploads it.")
    parser.add_argument("file")
    parser.add_argument("--negatives")
    parser.add_argument("--budget", type=float)
    parser.add_argument("--rate", type=float, help="percent of clicks that convert")
    parser.add_argument("--target-cpa", type=float)
    args = parser.parse_args()

    rows = [r for r in rows_of(args.file, NEEDED) if r["keyword"]]
    faults, notes, themes = [], [], OrderedDict()
    seen = {}
    for r in rows:
        key, match = r["keyword"], r["match type"].lower()
        paid = match not in ("", "none", "seo", "left to seo")
        themes.setdefault(r["theme"] or "No theme", []).append(r)
        if r["tier"] not in ("1", "2", "3", "4"):
            faults.append(f"'{key}' has no tier from 1 to 4")
        if not r["source"]:
            faults.append(f"'{key}' has no source")
        if r.get("volume") and not TOOLS.search(r["source"]):
            faults.append(f"'{key}' has a volume of {r['volume']} and its source names no tool or export")
        if not paid:
            continue
        if not r["landing page"]:
            faults.append(f"'{key}' is to be bought and has no landing page")
        if r["tier"] == "4":
            faults.append(f"'{key}' is a learning search and has a match type")
        if len(words(key)) == 1 and "exact" not in match:
            faults.append(f"'{key}' is one word in {match}, which will reach almost anything")
        elif "broad" in match:
            notes.append(f"'{key}' is broad. It needs conversion bidding, real conversions, negatives and a weekly reader")
        if any(g in f"{key.lower()} " for g in GUIDE_WORDS) and r["tier"] in ("1", "2"):
            notes.append(f"'{key}' reads like a learning search and sits in tier {r['tier']}")
        same = meaning(key)
        if same in seen and key.lower() == seen[same][0].lower() and r["theme"] == seen[same][1] and match != seen[same][2]:
            pass  # one keyword listed once for each match type
        elif same in seen:
            faults.append(f"'{key}' ({r['theme']}) has the same words as '{seen[same][0]}' ({seen[same][1]})")
        else:
            seen[same] = (key, r["theme"], match)

    if args.negatives:
        for n in rows_of(args.negatives, ("negative", "match type")):
            kind = n["match type"].lower()
            if not n["negative"]:
                continue
            if not kind.startswith(("broad", "phrase", "exact")):
                faults.append(f"the negative '{n['negative']}' has no match type")
                continue
            for r in rows:
                if r["match type"].lower() not in ("", "none", "seo", "left to seo") and blocked(n["negative"], kind, r["keyword"]):
                    faults.append(f"the negative '{n['negative']}' ({kind}) blocks your own keyword '{r['keyword']}'")

    print("## Themes\n")
    print("| Theme | Keywords | Tiers | Landing page | Click cost |")
    print("|---|---|---|---|---|")
    costs = {}
    for name, group in themes.items():
        pages = list(OrderedDict.fromkeys(r["landing page"] for r in group if r["landing page"]))
        found = [c for c in (number(r.get("click cost")) for r in group) if c]
        costs[name] = sum(found) / len(found) if found else None
        if len(pages) > 1:
            faults.append(f"the theme {name} points at {len(pages)} pages. Split it or choose one")
        if len(group) > 15:
            notes.append(f"the theme {name} has {len(group)} keywords. Check that one ad answers them all")
        cost = f"{costs[name]:,.2f}" if costs[name] else "not checked"
        print(f"| {name} | {len(group)} | {', '.join(sorted({r['tier'] or 'none' for r in group}))} | {', '.join(pages) or 'none'} | {cost} |")

    if args.budget or args.rate:
        print("\n## What the money can buy\n")
        print("| Theme | Clicks the whole budget buys | Conversions at that rate | Cost per conversion |")
        print("|---|---|---|---|")
        for name, cost in costs.items():
            if not cost or not args.budget or not args.rate:
                continue
            clicks = args.budget / cost
            per = cost / (args.rate / 100)
            over = ", over the target" if args.target_cpa and per > args.target_cpa else ""
            print(f"| {name} | {clicks:,.0f} | {clicks * args.rate / 100:,.1f} | {per:,.2f}{over} |")
        print("\nEach row spends the whole budget on that theme alone, so the rows are never added together.")
        print("One rate is used for every theme. Lower tiers usually convert at a lower one.")

    print(f"\n## {len(faults)} thing(s) to fix\n")
    for line in faults or ["none"]:
        print(f"- {line}")
    if notes:
        print("\n## To decide by reading\n")
        for line in notes:
            print(f"- {line}")


if __name__ == "__main__":
    main()
