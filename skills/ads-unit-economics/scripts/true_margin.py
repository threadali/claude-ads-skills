"""Turn a price into the margin that ads can really spend from. Standard library only.

    One order
    python true_margin.py --price 564 --tax 20 --discount 0 --goods 190 --delivery 35 --fee-rate 2 --fee-fixed 0 --packing 6 --return-rate 5 --return-loss 60

    With repeat purchases
    python true_margin.py --price 40 --tax 20 --goods 9 --delivery 4 --repeat 5.2,3.1,2.4,2.0 --ad-cost 27

    --price        what the buyer pays for the average order, delivery charge included
    --tax          sales tax percent contained in that price (0 when the price is without tax)
    --discount     average discount percent actually given
    --goods        cost of the goods in one order, without tax
    --delivery     what the business pays to deliver one order
    --packing      packing and handling for one order
    --fee-rate     payment and marketplace fees in percent of what the buyer pays
    --fee-fixed    fixed fee for one order
    --return-rate  percent of orders sent back
    --return-loss  what one returned order costs in freight and lost goods, besides the lost profit
    --repeat       gross profit from repeat orders for each customer won, month by month after the first
    --ad-cost      what winning one customer costs, needed for the payback month

Every figure is the business's own. Leave out what nobody knows and the output says so.
"""
import argparse


def main():
    p = argparse.ArgumentParser(description="Margin after everything that moves with an order.")
    p.add_argument("--price", type=float, required=True)
    p.add_argument("--goods", type=float, required=True)
    for name in ("tax", "discount", "delivery", "packing", "fee-rate", "fee-fixed", "return-rate", "return-loss"):
        p.add_argument(f"--{name}", type=float)
    p.add_argument("--repeat", help="comma separated amounts, one for each later month")
    p.add_argument("--ad-cost", type=float)
    a = p.parse_args()

    missing = [n for n in ("tax", "discount", "delivery", "packing", "fee_rate", "fee_fixed", "return_rate", "return_loss")
               if getattr(a, n) is None]
    get = lambda n: getattr(a, n) or 0.0
    for n in ("discount", "return_rate"):
        if not 0 <= get(n) < 100:
            p.error(f"--{n.replace('_', '-')} must be from 0 to under 100")

    paid = a.price * (1 - get("discount") / 100)
    net = paid / (1 + get("tax") / 100)
    fees = paid * get("fee_rate") / 100 + get("fee_fixed")
    rows = [("Buyer pays after discount", paid), ("Revenue without tax", net), ("Goods", -a.goods),
            ("Delivery", -get("delivery")), ("Packing", -get("packing")), ("Payment and marketplace fees", -fees)]
    kept = net - a.goods - get("delivery") - get("packing") - fees
    rows.append(("Profit on an order that is kept", kept))
    rate = get("return_rate") / 100
    final = kept * (1 - rate) - get("return_loss") * rate
    if rate:
        rows.append((f"Lost to returns at {get('return_rate'):.0f}%", final - kept))
    rows.append(("Gross profit per order placed", final))

    print("| Line | Amount |\n|---|---|")
    for label, value in rows:
        if value:
            print(f"| {label} | {value:,.2f} |")
    print(f"| Margin on revenue without tax | {100 * final / net:.1f}% |")
    if final > 0:
        print(f"| Break even ROAS, on value without tax | {net / final:.2f} |")
        if get("tax"):
            print(f"| Break even ROAS, if the platform is sent value with tax | {paid / final:.2f} |")
    else:
        print("\nThe order loses money before any ad. No cost per sale can fix that.")

    if a.repeat:
        extra = [float(x) for x in a.repeat.split(",")]
        print("\n| Month after the first order | Gross profit that month | Total for each customer |\n|---|---|---|")
        total, payback = final, 0 if a.ad_cost is not None and final >= a.ad_cost else None
        print(f"| 0 | {final:,.2f} | {total:,.2f} |")
        for month, value in enumerate(extra, 1):
            total += value
            if payback is None and a.ad_cost is not None and total >= a.ad_cost:
                payback = month
            print(f"| {month} | {value:,.2f} | {total:,.2f} |")
        if a.ad_cost is not None:
            if payback is None:
                print(f"\nAn ad cost of {a.ad_cost:,.2f} is not earned back in the {len(extra)} months given. Still short {a.ad_cost - total:,.2f}.")
            else:
                print(f"\nAn ad cost of {a.ad_cost:,.2f} is earned back in month {payback}.")
            gap = max(a.ad_cost - final, 0)
            print(f"Cash out for each 100 customers after their first order: {100 * gap:,.2f}.")
    if missing:
        print("\nNot given, counted as zero: " + ", ".join(m.replace("_", " ") for m in missing) + ".")


if __name__ == "__main__":
    main()
