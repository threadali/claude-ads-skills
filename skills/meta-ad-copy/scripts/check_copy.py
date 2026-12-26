"""Check Meta ad copy for length, risky wording, unproven numbers and versions that are too alike.

Standard library only. Reads the file as data and prints Markdown.

    python check_copy.py copy.csv --facts facts.txt

The copy file has the columns Label, Part and Text, one row per piece. Part is one of
    Primary text, Headline, Description
Name each label Angle_Concept_v1, so the angle can be read from its first part.
The facts file is plain text with what the business has confirmed, one fact per line.

    --hook      characters that show before the cut (default 125, a working guide)
    --headline  characters that read at a glance (default 40, a working guide)

It points at words. It cannot tell whether a line breaks a rule, is true or is dull. Read each one it marks.
"""
import argparse
import csv
import itertools
import re
import sys

PERSONAL = [
    (r"\b(are|do|have|is) (you|your)\b[^.?!]*\?", "asks the reader about themselves"),
    (r"\b(your|you have|you suffer|you struggle)\b[^.?!]*\b(debt|credit score|weight|pain|aching|anxiety|depression|insomnia|"
     r"diabetes|acne|wrinkles|menopause|divorce|disability|religion|age|illness|condition)\b", "ties a private matter to the reader"),
    (r"\b(aching|struggling|suffering|overweight|broke|lonely|in debt|can't sleep)\b[^.?!]*\?", "asks about a private matter"),
    (r"\b(other|fellow) (women|men|christians|muslims|seniors|singles|diabetics)\b", "tells the reader what group they are in"),
]
CLAIMS = r"\b(guarantee[ds]?|cure[sd]?|proven|clinically|best|number one|#1|cheapest|risk free|miracle|instantly|permanent(ly)?|100%)"
URGENT = r"\b(last chance|hurry|only \d+ left|ends (today|tonight|soon)|act now|before it's gone|selling out)\b"
COMMON = set("the a an and or of to in for is it on at with your you we our that this from by be are as not no".split())


def words(text):
    return {w for w in re.findall(r"[a-z']+", text.lower()) if w not in COMMON and len(w) > 2}


def main():
    p = argparse.ArgumentParser(description="Check Meta ad copy.")
    p.add_argument("file")
    p.add_argument("--facts")
    p.add_argument("--hook", type=int, default=125)
    p.add_argument("--headline", type=int, default=40)
    a = p.parse_args()

    with open(a.file, encoding="utf-8-sig", newline="") as handle:
        raw = list(csv.DictReader(handle))
    for at, r in enumerate(raw, 2):
        if None in r:
            sys.exit(f"Row {at} has too many columns. Put double quotes around text that holds a comma.")
    rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items()} for r in raw]
    rows = [r for r in rows if r.get("text")]
    if not rows or not all(k in rows[0] for k in ("label", "part", "text")):
        sys.exit("The file needs the columns Label, Part and Text.")
    known = set()
    if a.facts:
        with open(a.facts, encoding="utf-8-sig") as handle:
            known = set(re.findall(r"\d+(?:[.,]\d+)*", handle.read()))

    found = []
    print("| Label | Part | Characters | First sentence | Text |\n|---|---|---|---|---|")
    for r in rows:
        text, part = r["text"], r["part"].lower()
        place = f"{r['label']}, {r['part'].lower()}"
        first = re.match(r'.+?[.!?]["\u201d\']?(?=\s|$)', text)
        first = len(first.group(0)) if first else len(text)
        print(f"| {r['label']} | {r['part']} | {len(text)} | {first} | {text} |")
        if part.startswith("primary") and first > a.hook:
            found.append(("Length", f"{place}. The first sentence is {first} characters and is cut off at about {a.hook}"))
        if part.startswith("headline") and len(text) > a.headline:
            found.append(("Length", f"{place}. {len(text)} characters, over the guide of {a.headline}"))
        for pattern, why in PERSONAL:
            m = re.search(pattern, text, re.I)
            if m:
                found.append(("Personal", f"{place}. '{m.group(0)}' {why}"))
                break
        for m in re.finditer(CLAIMS, text, re.I):
            found.append(("Claim", f"{place}. '{m.group(0)}' needs proof"))
        for m in re.finditer(URGENT, text, re.I):
            found.append(("Urgency", f"{place}. '{m.group(0)}' must be true on the day it shows"))
        if a.facts:
            for n in re.findall(r"\d+(?:[.,]\d+)*", text):
                if n not in known:
                    found.append(("Fact", f"{place}. {n} is not in the facts file"))
        caps = [w for w in re.findall(r"\b[A-Z]{4,}\b", text)]
        if caps:
            found.append(("Style", f"{place}. Capitals for emphasis ({', '.join(caps)})"))
        if text.count("!") > 1:
            found.append(("Style", f"{place}. {text.count('!')} exclamation marks"))

    versions = {}
    for r in rows:
        if r["part"].lower().startswith("primary"):
            versions.setdefault(r["label"], set()).update(words(r["text"]))
    for (n1, w1), (n2, w2) in itertools.combinations(versions.items(), 2):
        share = len(w1 & w2) / max(1, min(len(w1), len(w2)))
        if share >= 0.5:
            found.append(("Alike", f"{n1} and {n2} share {share:.0%} of their words. Read whether they are one idea"))
    angles = {r["label"].split("_")[0] for r in rows}
    print(f"\n{len(versions)} version(s) in {len(angles)} angle(s), which are {', '.join(sorted(angles))}.")
    if not a.facts:
        print("No facts file was given, so numbers were not checked.")
    if not found:
        print("\nNothing marked. Read every line once more against the rules, since this only looks for known words.")
        return 0
    print(f"\n{len(found)} thing(s) to read\n")
    for kind, text in found:
        print(f"- **{kind}.** {text}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
