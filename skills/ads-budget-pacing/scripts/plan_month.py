"""Spread a monthly ad budget over the days by the shop's own pattern, and pace against that.

Standard library only. Prints Markdown. It changes nothing in any ad account.

    python plan_month.py --month 2026-11 --budget 6000 --weights 1,1,1,1,1.2,0.7,0.7
    python plan_month.py --month 2026-11 --budget 6000 --weights 1,1,1,1,1.2,0.7,0.7 \
        --event 2026-11-27:2.5 --event 2026-11-30:2 --through 12 --spent 2100

    --weights  seven numbers from Monday to Sunday. 1 is a normal day. Take them from the share of
               orders or good leads by weekday in earlier months, and not from past spend
    --event    a date and how many times its normal day it should get. Repeat for each day
    --through  days finished, up to the end of yesterday
    --spent    spend up to the end of that day
"""
import argparse
import calendar
import datetime as dt
import sys

NAMES = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")


def main():
    parser = argparse.ArgumentParser(description="Spread a monthly budget by weekday and events.")
    parser.add_argument("--month", required=True, help="YYYY-MM")
    parser.add_argument("--budget", type=float, required=True)
    parser.add_argument("--weights", default="1,1,1,1,1,1,1")
    parser.add_argument("--event", action="append", default=[], help="YYYY-MM-DD:times")
    parser.add_argument("--through", type=int)
    parser.add_argument("--spent", type=float)
    args = parser.parse_args()
    try:
        year, month = (int(x) for x in args.month.split("-"))
        count = calendar.monthrange(year, month)[1]
        weights = [float(x) for x in args.weights.split(",")]
        events = {dt.date.fromisoformat(e.split(":")[0]): float(e.split(":")[1]) for e in args.event}
    except (ValueError, IndexError):
        sys.exit("Could not read the month, the weights or an event. See the examples at the top of this file.")
    if len(weights) != 7 or min(weights) < 0 or sum(weights) <= 0:
        sys.exit("Give seven weights from Monday to Sunday, none below zero and not all zero.")
    days = [dt.date(year, month, d) for d in range(1, count + 1)]
    outside = [str(e) for e in events if e not in days]
    if outside:
        sys.exit("These events are not in the month. " + ", ".join(outside))
    parts = [weights[d.weekday()] * events.get(d, 1) for d in days]
    if sum(parts) <= 0:
        sys.exit("Nothing is left to spend on. Every day has a weight of zero.")

    unit = args.budget / sum(parts)
    plan = [p * unit for p in parts]
    print(f"## Plan for {args.month}, {args.budget:,.2f} over {count} days\n")
    print("| Days | Weekday | Daily figure | Total |")
    print("|---|---|---|---|")
    for w in range(7):
        chosen = [i for i, d in enumerate(days) if d.weekday() == w and d not in events]
        if chosen:
            print(f"| {len(chosen)} | {NAMES[w]} | {plan[chosen[0]]:,.2f} | {sum(plan[i] for i in chosen):,.2f} |")
    for d in sorted(events):
        i = days.index(d)
        print(f"| {d.isoformat()} | {NAMES[d.weekday()]}, event | {plan[i]:,.2f} | {plan[i]:,.2f} |")

    if args.through is not None and args.spent is not None:
        if not 0 < args.through <= count:
            sys.exit(f"--through must be between 1 and {count}")
        due, even = sum(plan[:args.through]), args.budget * args.through / count
        rest, left = sum(parts[args.through:]), args.budget - args.spent
        print(f"\n- Due by the end of day {args.through} on this pattern: {due:,.2f}. On an even spread: {even:,.2f}.")
        print(f"- Spent: {args.spent:,.2f}, which is {args.spent / due:.0%} of the pattern." if due else "- Nothing was due yet.")
        if left <= 0:
            print("- The budget is already spent.")
        elif rest:
            print(f"- To finish on budget, a normal day (weight 1) gets {left / rest:,.2f} from here. "
                  "Multiply by the weight of each day.")
    print("\nPlatforms do not follow a daily plan to the penny. Use this to judge pace and to plan steps, and")
    print("change a live budget only a few times in a month.")


if __name__ == "__main__":
    main()
