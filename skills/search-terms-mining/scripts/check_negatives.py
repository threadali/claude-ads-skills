"""Try a list of proposed negative keywords on a search terms export before anyone adds them.

Standard library only. Reads files as data, prints Markdown and changes nothing.

    python check_negatives.py export.csv negatives.csv

negatives.csv needs the columns Negative and Match type (broad, phrase or exact).
A line can also be written with the usual marks, "used desk" for phrase and [used desk] for exact.

How a negative is applied here
  broad   every word is in the search, in any order
  phrase  the words are in the search, side by side and in that order
  exact   the search is those words and nothing else
Plurals and similar words are not covered, so near misses are listed apart.
Google also blocks misspellings of a negative. This check does not, so it may show a few too many.
The whole export is tested. For a campaign level negative, export that campaign only.
"""
import argparse
import csv
import sys

from mine_search_terms import encoding_of, load, money, table


def read_negatives(path):
    with open(path, encoding=encoding_of(path), newline="") as handle:
        rows = list(csv.reader(handle))
    if not rows:
        sys.exit("The negatives file is empty.")
    header = [cell.strip().lower() for cell in rows[0]]
    names = ("negative", "negative keyword", "keyword")
    at = next((header.index(n) for n in names if n in header), None)
    if at is None:
        sys.exit("No 'Negative' column found. The first row must hold the column names.")
    match_at = header.index("match type") if "match type" in header else None
    out = []
    for row in rows[1:]:
        text = row[at].strip().lower() if len(row) > at else ""
        if not text:
            continue
        match = row[match_at].strip().lower() if match_at is not None and len(row) > match_at else ""
        if text.startswith("[") and text.endswith("]"):
            match = "exact"
        elif text.startswith('"') and text.endswith('"'):
            match = "phrase"
        kind = next((k for k in ("broad", "phrase", "exact") if match.startswith(k)), None)
        if kind is None:
            sys.exit(f"No match type for the negative '{text}'. Write broad, phrase or exact.")
        out.append((" ".join(text.strip('[]"').split()), kind))
    return out


def blocks(negative, kind, term):
    if kind == "exact":
        return negative == term
    if kind == "phrase":
        return f" {negative} " in f" {term} "
    return set(negative.split()) <= set(term.split())


def stem(word):
    """Only enough to catch plurals such as desk and desks."""
    return word[:-1] if len(word) > 3 and word.endswith("s") else word


def main():
    parser = argparse.ArgumentParser(description="Test proposed negatives against a search terms export.")
    parser.add_argument("export", help="search terms report as CSV")
    parser.add_argument("negatives", help="CSV with Negative and Match type")
    parser.add_argument("--top", type=int, default=5, help="search terms named per negative")
    args = parser.parse_args()
    terms = load(args.export)
    negatives = read_negatives(args.negatives)

    rows, buyers, near, blocked = [], [], [], {}
    for text, kind in negatives:
        hit = [t for t in terms if blocks(text, kind, " ".join(t["term"].split()))]
        for t in hit:
            blocked[id(t)] = t
        conv = sum(t["conv"] for t in hit)
        verdict = "blocks buyers, narrow it or drop it" if conv else "clear in this file" if hit else "blocks nothing here"
        rows.append((text, kind, len(hit), money(sum(t["cost"] for t in hit)), f"{conv:.1f}", verdict))
        for t in sorted(hit, key=lambda t: -t["conv"])[:args.top]:
            if t["conv"]:
                buyers.append((text, kind, t["term"], f"{t['conv']:.1f}", money(t["cost"])))
        if kind != "exact":
            want = {stem(w) for w in text.split()}
            hit_ids = {id(t) for t in hit}
            for t in terms:
                if id(t) not in hit_ids and want <= {stem(w) for w in t["term"].split()}:
                    near.append((text, kind, t["term"], money(t["cost"]), f"{t['conv']:.1f}"))

    print("## Proposed negatives against the export\n")
    table_rows = table(["Negative", "Match type", "Search terms blocked", "Cost blocked", "Conversions blocked", "Result"], rows)
    print(table_rows)
    cost = sum(t["cost"] for t in blocked.values())
    conv = sum(t["conv"] for t in blocked.values())
    total = sum(t["cost"] for t in terms)
    share = f" ({100 * cost / total:.0f}% of the cost in the file)" if total else ""
    print(f"\nTogether, with each search term counted once, the list blocks {len(blocked)} search terms, "
          f"{money(cost)} of cost{share} and {conv:.1f} conversions.")

    print("\n## Converting searches that would be blocked\n")
    print(table(["Negative", "Match type", "Search term", "Conversions", "Cost"], buyers) if buyers else "None.")

    print("\n## Near misses the negative does not cover\n")
    if near:
        print(table(["Negative", "Match type", "Search term still allowed", "Cost", "Conversions"], near[:20]))
        print("\nA plural or another word order. Add its own line only when it is unwanted too.")
    else:
        print("None.")
    print("\nThe file only shows searches from its own dates and campaigns. A search that was already blocked is not in it.")


if __name__ == "__main__":
    main()
