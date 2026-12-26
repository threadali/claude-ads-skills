"""Time a short video ad script before anyone films it. Standard library only.

    python check_script.py script.csv --length 20 --product "desk"

One row per shot, with these columns.
    Start, End, Seen, Said, On screen

Start and End are seconds. Leave Said or On screen empty when there is none.

    --length   planned length in seconds
    --product  a word that must be seen, said or on screen early
    --speech   comfortable speaking pace in words a second (default 2.5, a working rule)
    --reading  comfortable reading pace for on screen text in words a second (default 3, a working rule)
    --shot     longest shot in seconds before it is marked (default 5, a working rule)

It times words and shots. It cannot tell whether the idea is any good.
"""
import argparse
import csv
import re
import sys


def count(text):
    return len(re.findall(r"[\w'%-]+", text))


def main():
    p = argparse.ArgumentParser(description="Time a short video ad script.")
    p.add_argument("file")
    p.add_argument("--length", type=float)
    p.add_argument("--product", action="append", default=[])
    p.add_argument("--speech", type=float, default=2.5)
    p.add_argument("--reading", type=float, default=3.0)
    p.add_argument("--shot", type=float, default=5.0)
    a = p.parse_args()

    shots = []
    with open(a.file, encoding="utf-8-sig", newline="") as handle:
        for at, raw in enumerate(csv.DictReader(handle), 2):
            if None in raw:
                sys.exit(f"Row {at} has too many columns. Put double quotes around text that holds a comma.")
            r = {(k or "").strip().lower(): (v or "").strip() for k, v in raw.items()}
            try:
                shots.append((float(r["start"]), float(r["end"]), r.get("seen", ""), r.get("said", ""), r.get("on screen", "")))
            except (KeyError, ValueError):
                sys.exit(f"Row {at} needs a number for Start and End.")
    if not shots:
        sys.exit("The file has no shots.")

    problems, looks = [], []
    print("| Seconds | Words said | Room for | Words on screen | Room for | Result |\n|---|---|---|---|---|---|")
    clock = 0.0
    first_product = None
    for start, end, seen, said, screen in shots:
        span = end - start
        name = f"{start:g} to {end:g}"
        if span <= 0:
            sys.exit(f"The shot at {start:g} ends before it starts.")
        if start != clock:
            problems.append(f"{name}. The shot before it ends at {clock:g}, so there is a gap or an overlap")
        clock = end
        ws, wr = count(said), count(screen)
        marks = []
        if ws > span * a.speech:
            marks.append("too many words to say")
            problems.append(f"{name}. {ws} words to say and room for {span * a.speech:.0f}. Cut {ws - int(span * a.speech)} or lengthen the shot")
        if wr > span * a.reading:
            marks.append("too much to read")
            problems.append(f"{name}. {wr} words on screen and time to read {span * a.reading:.0f}")
        if ws and wr and said.lower().strip(' ."') != screen.lower().strip(' ."') and ws + wr > span * a.reading * 1.3:
            looks.append(f"{name}. Different words are said and shown at once. Few people take in both")
        if span > a.shot:
            looks.append(f"{name}. One shot for {span:g} seconds. Fine for a demonstration, long for anything else")
        if not seen:
            problems.append(f"{name}. Nothing is planned to be seen")
        text = f"{seen} {said} {screen}".lower()
        if first_product is None and any(w.lower() in text for w in a.product):
            first_product = start
        print(f"| {name} | {ws} | {span * a.speech:.0f} | {wr} | {span * a.reading:.0f} | {', '.join(marks) or 'fits'} |")

    start, end, _, said, screen = shots[0]
    if start == 0 and not said and not screen:
        looks.append("The opening has no words at all. The picture has to do the whole job")
    if end > 3:
        looks.append(f"The first shot lasts {end:g} seconds. The hook should land within about 3")
    if not screen:
        looks.append("The opening has no text on screen. With the sound off the hook is lost unless captions carry it")
    if a.product:
        if first_product is None:
            problems.append("The product word never appears")
        elif first_product > 5:
            looks.append(f"The product first appears at {first_product:g} seconds")
    if a.length and abs(clock - a.length) > 0.01:
        problems.append(f"The shots end at {clock:g} and the planned length is {a.length:g}")
    total = sum(count(s[3]) for s in shots)
    print(f"\n{len(shots)} shots, {clock:g} seconds, {total} words said, {total / clock:.1f} a second.")
    for title, items in ((f"FAILED with {len(problems)} problem(s)" if problems else "OK, it fits", problems),
                         (f"{len(looks)} thing(s) to look at", looks)):
        print(f"\n{title}")
        for item in items:
            print(f" - {item}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
