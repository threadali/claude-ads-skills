"""Set a campaign build beside the plan it came from and list every difference.

Standard library only. Reads two CSV files, prints Markdown and changes nothing.

    python compare_build.py plan.csv build.csv
    python compare_build.py plan.csv build.csv --key Campaign "Ad set"

Both files need the same column names for the things you want compared. A row is matched by
the key columns (default Campaign and Ad group). Capitals, spaces, a slash at the end of an
address and 90 against 90.00 are not counted as differences. A column that only one file has
is listed as not compared.
"""
import argparse
import csv
import re
import sys


def encoding_of(path):
    with open(path, "rb") as handle:
        return "utf-16" if handle.read(2) in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"


def plain(text):
    text = " ".join((text or "").lower().split())
    bare = re.sub(r"[,$€£\s]", "", text)
    if re.fullmatch(r"\d+(\.\d+)?", bare):
        return f"{float(bare):.2f}"
    return text.rstrip("/") if text.startswith("http") else text


def load(path, keys):
    with open(path, encoding=encoding_of(path), newline="") as handle:
        sample = handle.read(4096)
        handle.seek(0)
        reader = csv.DictReader(handle, delimiter="\t" if sample.count("\t") > sample.count(",") else ",")
        names = [n.strip() for n in reader.fieldnames or []]
        reader.fieldnames = names
        missing = [k for k in keys if k not in names]
        if missing:
            sys.exit(f"{path} has no column called {', '.join(missing)}. Its columns are {', '.join(names)}")
        rows = {}
        for row in reader:
            key = tuple((row[k] or "").strip() for k in keys)
            if not any(key):
                continue
            if tuple(map(plain, key)) in rows:
                sys.exit(f"{path} has two rows for {' / '.join(key)}. Add a column to --key that tells them apart.")
            rows[tuple(map(plain, key))] = (key, row)
    return names, rows


def main():
    parser = argparse.ArgumentParser(description="List every difference between a plan and a build.")
    parser.add_argument("plan")
    parser.add_argument("build")
    parser.add_argument("--key", nargs="+", default=["Campaign", "Ad group"])
    args = parser.parse_args()
    plan_names, plan = load(args.plan, args.key)
    build_names, build = load(args.build, args.key)
    shared = [n for n in plan_names if n in build_names and n not in args.key]

    found = {}
    for key in plan:
        if key in build:
            for name in shared:
                was, now = (plan[key][1][name] or "").strip(), (build[key][1][name] or "").strip()
                if plain(was) != plain(now):
                    found.setdefault((name, was, now), []).append(" / ".join(plan[key][0]))
    print(f"## {len(found)} difference(s) in {len([k for k in plan if k in build])} matched row(s)\n")
    if found:
        print("| Setting | Plan | Build | Rows | First place |")
        print("|---|---|---|---|---|")
        for (name, was, now), places in found.items():
            print(f"| {name} | {was or 'empty'} | {now or 'empty'} | {len(places)} | {places[0]} |")
    for title, left, right in (("In the plan and not in the build", plan, build), ("In the build and not in the plan", build, plan)):
        lost = [" / ".join(left[k][0]) for k in left if k not in right]
        if lost:
            print(f"\n**{title}**\n")
            for line in lost:
                print(f"- {line}")
    apart = [n for n in plan_names if n not in build_names] + [n for n in build_names if n not in plan_names]
    if apart:
        print("\nNot compared, because only one file has the column. " + ", ".join(apart))
    print("\nA match means the build follows the plan. It does not mean the plan was right.")


if __name__ == "__main__":
    main()
