---
name: ads-unit-economics
description: Work out what a business can afford to pay for a click, a lead and a sale from its own margin and close rate, including break even ROAS, target CPA, highest affordable cost per click, the clicks needed before zero conversions means something, and the budget a campaign needs to learn. Use when asked what ROAS do I need, what is a good CPA or cost per lead, is this cost per click too high, how much should I spend on ads, what ad budget do I need, can we afford Google Ads or Facebook ads, or whether ads are worth it for this business.
metadata:
  version: 1.0.0
---

# Ads unit economics

A cost per click or cost per lead is never good or bad by itself. It is good or bad against what a customer is worth to this business. This skill turns the business's own numbers into the limits every other ads decision needs.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

- This file holds the order of work, the sums and the verdicts.
- `references/inputs.md` holds 32 checks on the inputs, which is where most wrong answers come from, and how to get a number the owner does not have.
- `references/by-business.md` holds the sums for leads, subscriptions, repeat purchases, marketplaces, stores and appointments.

## Rules that matter

**What needs a yes first.** The share of profit to spend on winning a customer. It is the owner's risk and the owner's choice. Counting on repeat purchases to pay for the first order needs a yes too, since it uses the owner's cash.

**What is never done.**
- No industry average stands in for a missing input. Every input is the business's own figure, or it is marked missing.
- Revenue is never treated as profit. A ROAS target that ignores margin is a guess.
- No sum is done in the head. Code computes it.
- Spend is not called wasted before it has had the clicks in the clicks to judge row.
- A blended lifetime value ratio is not permission to spend more. Work it out per product or plan and include the payback time.
- No return is promised. The output is a limit and not a forecast. Forecasts belong to `paid-media-plan`.
- Margins are private. They go into the answer only where the person asked for them, and never into ad text or a shared page.

**Where facts come from, in this order.** The accounts or the shop system. Supplier and courier invoices. The CRM, for the close rate. The owner's estimate, marked as one. The ad platform last, for click cost and page rate. When the owner says the margin is 60% and the invoices say 45%, show both and ask.

**Compare any benchmark in this order.** The account's own earlier period, the business's own records, then outside figures labelled as rough context.

## Start here, which case is it

| Case | What changes |
|---|---|
| Shop, one time purchase | Steps 1 to 6 as written |
| Shop with repeat purchases | First order sums, then step 7. Never the other way round |
| Leads | Close rate enters. Work on qualified leads when raw ones include junk |
| Subscription | Monthly gross profit and how long people stay replace the order value |
| Several products with different margins | One set of sums for each margin band. A blended target overpays for the thin ones |
| Marketplace seller | Marketplace fees come off before ads, and part of the sales would have come anyway |
| New business with no history | Costs are known, rates are not. Give the page rate and close rate that would be needed, and test the smallest amount that can answer |
| Someone asks for a good ROAS | There is no general answer. Ask for the margin and give theirs |

## The method

### 1. Collect the business's own numbers
Ask for each one. Never assume a margin or a close rate.

| Number | Shop | Lead business |
|---|---|---|
| Value | Average order without tax | First year revenue from a new customer |
| What it costs to supply | Goods, delivery, packing, fees, returns | Hours at their real cost, materials, commission |
| Rate after the click | Orders per ad click | Leads per ad click, then customers per lead |
| Share of profit to spend | The owner's choice | The owner's choice |
| Click cost | The account, or an estimate marked so | The same |
| Repeat | Gross profit by month after the first order | Renewals or later jobs |

Walk each figure through `references/inputs.md`. The five that go wrong most are tax left in the order value, delivery forgotten, returns forgotten, a close rate from the best month, and an average pulled up by a few very large orders.

### 2. Build the margin when nobody knows it

```
python scripts/true_margin.py --price 564 --tax 20 --goods 190 --delivery 35 --packing 8 --fee-rate 2 --return-rate 5 --return-loss 60
```

It takes off everything that moves with an order and prints the margin, with the break even ROAS both ways when the platform is sent values with tax. Only costs that grow with each order belong in it. Rent and salaries do not, but they have to be paid from what is left, which is one reason the share in step 3 is under 100%.

### 3. Agree the share of profit to spend

| Share of gross profit spent on ads | Suits |
|---|---|
| 30% to 50% | Ads have to pay for rent and wages this month |
| 50% to 70% | A business that wants growth and profit together |
| 70% to 100% | Winning share, with cash behind it and an end date |
| Over 100% | Only with proven repeat profit and the payback sum from step 7 |

These bands are a way to start the talk and not a standard. Without an answer use 60%, mark it assumed and show the result at 40% and 80% beside it.

### 4. Run the limits

```
python scripts/ads_math.py --sale-value 470 --margin 45 --profit-share 60 --cpc 1.55 --page-rate 3
python scripts/ads_math.py --sale-value 2400 --margin 60 --close-rate 20 --cpc 6 --page-rate 8
```

Paths are relative to this skill's folder. If `python` is not found, use `python3`. It prints break even ROAS, break even and target cost per sale or lead, the highest cost per click the target allows, and the budget needed to learn. Run it even when the sums look easy. The formulas, for when the script cannot run, are these.

```
break even ROAS        = 1 / gross margin
break even cost / sale = sale value x gross margin
break even cost / lead = break even cost per sale x close rate
target cost            = break even cost x share of profit to spend
highest cost per click = target cost x landing page conversion rate
page rate needed       = cost per click / target cost
clicks to judge zero   = 3 / page rate needed
```

### 5. Judge the channel
Compare the highest affordable cost per click with real click costs for the searches or audience in question.

| Highest click against real click | Verdict |
|---|---|
| Twice the real cost or more | Fits. The limit is demand or budget |
| Between the real cost and twice it | Fits with care. A weak page or a weak month turns it into a loss |
| A little under | Fits only if one named thing improves. Say which and by how much |
| Under half | Does not fit yet at any realistic page rate |

When it does not fit, say what would have to change, in this order. The offer or order value, since a bundle moves every sum at once. The page rate. The close rate, since it costs nothing in clicks. A cheaper kind of search. Repeat purchases. A cheaper bid comes last, because it mostly buys fewer clicks.

### 6. Check the learning volume
Ad platforms need a steady flow of conversions to learn. Meta's published guide is about 50 optimisation events a week for each ad set. Google's conversion based bidding also steadies with volume. If the budget cannot buy that many conversions at the target cost, plan fewer campaigns or optimise for an earlier step.

Also give the smallest honest test, which is the spend that can answer the question at all.

```
smallest test = clicks to judge zero x cost per click
```

If the owner cannot afford to lose that amount, the test should not start.

### 7. Add repeat purchases only with evidence
A customer who buys again is worth more than one order, so a higher first cost can be right. Use it only when the business can show repeat profit per customer by month.

```
python scripts/true_margin.py --price 40 --tax 20 --goods 9 --delivery 4 --repeat 5.2,3.1,2.4,2.0 --ad-cost 27
```

It prints the month in which the ad cost is earned back and the cash that 100 new customers tie up. Follow one group of customers who first bought in the same month, count those who never came back as zero, and use only months that have really passed. State how many months it takes and compare that with the cash the business has.

### 8. Test how fragile the answer is
Run it again with the page rate a quarter lower, then with the click cost a quarter higher, then with the margin five points lower. If one of them turns the verdict, name it. That is the number to watch each week.

## Look in the places a quick pass misses
- **The value sent to the ad platform.** If it holds tax, a platform ROAS of 2.22 is already a loss at a 45% margin. Match the target to what is sent.
- **Ad management fees and creative costs.** Leave them out of the margin and take them from the profit left. On a small budget they can be larger than the profit.
- **The orders ads really bring** differ from the average order. Look at the order value of paid visitors.
- **Discount codes in the ad** cut the margin on exactly these orders.
- **New against returning buyers.** A cost per sale that mixes them is lower than the cost of a new customer.
- **Cancelled leads and no shows** inside the close rate.
- **Currency.** Ads billed in one and sales made in another.
- **Capacity.** A target that would bring 40 jobs a month to a team that can do 15.

## Questions worth asking
- **Is that margin after delivery, fees and returns?** If the person is not sure, it is before.
- **How many of your last fifty leads became customers?** A counted answer beats a feeling. Without it, give the table of needed close rates and no verdict.
- **How much may winning a customer cost you?** Recommended, 60% of gross profit.
- **How long can you wait to get the money back?** Recommended, count the first order only.

## Output format

**The numbers are tables. The verdict and the reasons are short bullets.**

1. **Verdict** in one line. The channel can pay, can pay if one named thing changes, or does not fit yet.
2. **Inputs** with the source of each, and any that are missing or estimated.
3. **The margin table,** when it was built here.
4. **The results table** from the script.
5. **Limits to use.** Target cost, highest click, target ROAS as the platform counts it. These go to the other skills.
6. **Budget and campaign count** that the learning volume supports, and the smallest honest test.
7. **What would flip it,** from step 8.
8. **What would have to be true** for a worse looking number to be fine.
9. **Open questions,** each with your recommended answer.

## Worked example
A made up shop sells standing desks. The owner gave an average order of 470, a gross margin of 45%, a wish to spend no more than 60% of gross profit on winning a sale, a current cost per click of 1.55 and a landing page that converts 3% of ad clicks. This is what the first command above printed, unedited.

| Measure | Value |
|---|---|
| Gross profit per sale | 211.50 |
| Break even ROAS | 2.22 |
| Break even cost per sale | 211.50 |
| Target cost per sale at 60% of profit | 126.90 |
| ROAS at that target | 3.70 |
| Highest cost per click the target allows | 3.81 |
| Page conversion rate needed at this cost per click | 1.22% |
| Clicks with no conversion before that rate is ruled out | 246 |
| Spend that many clicks cost | 380.70 |
| Weekly budget for 50 conversions at target | 6,345.00 |
| Daily budget for that | 906.43 |

How the answer reads it. The shop loses money under a ROAS of 2.22 and should aim for 3.70. It can afford 3.81 a click and pays 1.55, so paid search fits. A keyword needs about 246 clicks, which is about 381 of spend, before no sale means anything. Fifty sales a week would cost 6,345 a week, and the shop has 3,000 a month, which buys about 24 sales at the target. So the plan is one campaign judged over a month, not several judged each week.

**Where the 45% came from.** The owner first said 60%, which was price less goods. The command in step 2 printed this.

| Line | Amount |
|---|---|
| Buyer pays after discount | 564.00 |
| Revenue without tax | 470.00 |
| Goods | -190.00 |
| Delivery | -35.00 |
| Packing | -8.00 |
| Payment and marketplace fees | -11.28 |
| Profit on an order that is kept | 225.72 |
| Lost to returns at 5% | -14.29 |
| Gross profit per order placed | 211.43 |
| Margin on revenue without tax | 45.0% |
| Break even ROAS, on value without tax | 2.22 |
| Break even ROAS, if the platform is sent value with tax | 2.67 |

The shop's tag sends the value with tax. So the figure to watch in Google Ads is 2.67 for break even and not 2.22, and the 3.70 target becomes about 4.44. Without this line the owner would have read a ROAS of 2.50 as a small profit while losing money on each sale.

**What would flip it.** With a page rate a quarter lower the highest click falls to 2.86, and the shop still fits. With a click cost a quarter higher it pays 1.94, and it still fits. With a margin of 40% the highest click is 3.38, and it still fits. Nothing single turns the verdict, so the limit here is budget.

## Illustration
Why the same cost can be a bargain or a disaster. Printer makers and coffee capsule brands such as Nespresso sell a machine once and supplies for years, so the first sale does not have to carry the whole cost of winning the buyer. A shop that sells one garden shed to each customer has only that sale. If both paid 80 for a customer, the first would need to know how many capsules people really go on to buy, and the second would need 80 of profit in the shed. The 80 is illustrative and no company's real cost is claimed.

## Check before you send
- Every input is shown with who gave it, and a missing one is named as missing.
- The order value is without tax, or the tax is named and the target ROAS matches what the platform is sent.
- The margin is after delivery, fees and returns, or the answer says which are not in it.
- The numbers come from the script or from code, never from mental sums.
- The verdict says whether the channel can pay at the real cost per click, in one line.
- The budget line says how many conversions a month the money buys at the target.
- The three what if runs were made and any that flips the verdict is named.
- Repeat purchases are counted only with monthly figures from the business.
- Nothing in the answer promises a return.

## What comes next

| Now you have | Go next to | Take with you |
|---|---|---|
| Limits, no plan | `paid-media-plan` | Target cost, highest click, budget |
| Limits and a chosen channel | `google-ads-campaign-structure` or `meta-ads-campaign-structure` | The target cost and the conversions the budget buys |
| A live account to judge | `ad-account-audit` | The break even and target figures |
| Fits only with a better page | `ad-landing-page-check` | The page rate needed |
| Target ROAS that depends on the value sent | `conversion-tracking-audit` | Ten orders with and without tax |
