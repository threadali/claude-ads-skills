# Off pace, why and what to do

Thirty six checks that find the reason a campaign is ahead or behind, then the methods for moving money, planning a sale and closing a month. Each check says what to look at, what counts as a fault and what to do.

Allowances for spending over a daily budget differ by platform and change. Read the current figure in the platform's own help page before quoting one.

## 1. Are the inputs right

- [ ] **1.1 The monthly figure was agreed.** Ask where and when. **Fault** is a number from an old plan. **Fix** by having the owner confirm it in writing.
- [ ] **1.2 Everyone means the same thing by budget.** Ad spend alone, or with fees and tax. **Fault** is a budget that includes a fee and a pace that does not. **Fix** by taking the fee out first.
- [ ] **1.3 Spend stops at the end of yesterday.** **Fault** is a part day counted as a whole one. **Fix** the date range.
- [ ] **1.4 Days follow the account's time zone.** **Fault** is two platforms cut at different hours. **Fix** by noting it. The gap is at most a part of one day.
- [ ] **1.5 Every account and platform is in the total.** Look for an old account, a second Meta account, a test on another platform. **Fault** is spend nobody was watching. **Fix** by adding a line for each.
- [ ] **1.6 Credits are shown apart.** **Fault** is a coupon that makes spend look lower. **Fix** by pacing the full spend and noting the credit.
- [ ] **1.7 Shared budgets are one line.** **Fault** is the same shared budget written against each of its campaigns, which counts it several times. **Fix** by adding the campaigns' spend and showing the budget once.
- [ ] **1.8 Lifetime budgets are paced over their own dates.** **Fault** is dividing one by the calendar month. **Fix** with spend to date against days run.
- [ ] **1.9 The daily budgets add up to the month.** Sum them and multiply by the days left, then add the spend so far. **Fault** is a total over the budget while today still looks fine. **Fix** now, since it is certain to overrun.

## 2. Why a campaign is ahead

- [ ] **2.1 The daily budget is simply too high.** Multiply it by the days in the month. **Fix** with the figure from the script.
- [ ] **2.2 It was raised and never put back.** Read the change history. **Fault** is a weekend push still running. **Fix** by returning it, once approved.
- [ ] **2.3 A few heavy days.** **Read** them as normal when the platform's own monthly or weekly limit still holds. **Fix** nothing.
- [ ] **2.4 New traffic.** Broad match, a new placement, a wider audience. **Fault** is spend up and results flat. **Fix** the source and not the budget.
- [ ] **2.5 Real demand.** More searches at the same click cost and conversion rate. **Read** it as an opening. **Fix** by asking whether the month can rise.
- [ ] **2.6 A rule or an applied recommendation raised it.** **Fix** by switching that one off, once approved.
- [ ] **2.7 A campaign budget moved the money.** On Meta the campaign may feed one ad set. **Read** the campaign and not the ad set.

## 3. Why a campaign is behind

- [ ] **3.1 It was off.** Look for days at zero, a late start, a declined payment, a disapproval. **Fix** the cause. Do not try to win the lost days back in a rush.
- [ ] **3.2 The target is tight.** **Fault** is a target cost under what the campaign ever reached. **Fix** by easing it toward the real figure in steps.
- [ ] **3.3 The bid limit is low.** Compare it with the usual click cost. **Fix** by raising it as far as `ads-unit-economics` allows.
- [ ] **3.4 Few people search.** Impression share is already high. **Read** it as covered. **Fix** by moving the money, not by raising the budget.
- [ ] **3.5 Rank is weak.** Share is lost to rank and not to budget. **Fix** through `quality-score-improvement`.
- [ ] **3.6 The audience is small or worn.** Frequency climbs and delivery falls. **Fix** with new creative or a wider audience.
- [ ] **3.7 The schedule is short.** **Fault** is a campaign that may run only a few hours. **Fix** by widening it if leads can be answered.
- [ ] **3.8 Negatives block it.** **Fault** is a list that stops the campaign's own keywords. **Fix** through `search-terms-mining`.
- [ ] **3.9 It overlaps with another.** **Fault** is Performance Max taking the searches. **Fix** by deciding which should own them.
- [ ] **3.10 It is new.** **Read** slow first days as normal. **Fix** nothing in the first week.

## 4. Is a move wise

- [ ] **4.1 Tracking is trusted** in both campaigns. **Fault** is moving money toward a count nobody checked. **Fix** the count first.
- [ ] **4.2 The receiver can spend more.** It loses share to budget, or hits its daily budget most days. **Fault** is giving money to a campaign that is already unable to use it. **Fix** by choosing another.
- [ ] **4.3 The next sale is judged and not the average.** **Read** the cost of the extra sales after the last raise. **Fault** is a good average that hides dear extra ones. **Fix** by raising in steps and watching the difference.
- [ ] **4.4 Brand is not used as the proof.** **Fault** is raising a campaign whose sales are mostly your own name. **Fix** by reading non brand alone.
- [ ] **4.5 The giver is not feeding the receiver.** **Fault** is cutting the campaign that brings new people in so that retargeting gets more. **Fix** by moving a small part and watching total sales.
- [ ] **4.6 The numbers are enough.** **Fault** is moving money on three sales. **Fix** by waiting or reading a longer period.
- [ ] **4.7 The step is small,** ideally about a fifth, unless the month is about to overrun.

## 5. Is it under control

- [ ] **5.1 Who may change a budget is known.** **Fix** by naming them.
- [ ] **5.2 There is a limit on the account** where the platform offers one. **Fix** by proposing it to the owner, set a little above the plan. Say that ads stop when it is reached.
- [ ] **5.3 The next look has a date.**

## Methods

### Bring an overrun back
1. Work out what is left and divide by the days left.
2. Take the money first from what misses its target. Then from what is untested. Leave the best seller for last.
3. Lower daily budgets rather than pausing, since a pause loses the bidding's footing.
4. When less than a fifth of the budget is left and more than a third of the month, tell the owner today. The choices are a higher budget, or quiet weeks.
5. Look again after two days, since platforms take a little time to settle.
- **Undo** by restoring the old figures, which are in the draft.

### Move money between campaigns
1. Name the giver, the receiver, the daily amount and the reason in cost per conversion.
2. Lower the giver and raise the receiver on the same day by the same amount.
3. Write down both campaigns' last full weeks.
4. After one full conversion delay, compare the total of both and not each alone.
- **Undo** with the two old figures.

### Raise the month when the ads earn it
1. Show the cost per sale now, the target and what share is lost to budget.
2. Ask for a step and not for a blank cheque. A fifth more for four weeks.
3. Say what would end it. The cost of the extra sales passes the target.
4. Work out the extra sales alone.

```
cost of the extra sales = (new spend - old spend) / (new sales - old sales)
```

Spend from 3,000 to 3,600 with sales from 40 to 45 looks like 80 each. The five extra ones cost 120 each. These figures are made up.

### Plan a sale or a season
1. Mark the days. The start, the peak, the last order date, the day after.
2. Give each a multiple of a normal day, from last year's orders when there are any. Without them, use a modest one and mark it assumed.
3. Run `scripts/plan_month.py` with those days as events.
4. Raise budgets a few days ahead in one or two steps, so the campaigns are not relearning on the day.
5. Write the date the budgets come back down. This is the step most often forgotten.
6. Expect cheaper looking results right after, and a dip later. Judge the sale and the two weeks behind it together.

### Hold money back
Keep something for the last week only when there is a reason to spend it then. Money held for safety and burned on the last two days buys the worst clicks of the month. Unspent money is a fine result when nothing under target could use it, and the report should say so.

### Close the month
1. Final spend against budget, by platform, once the last day is complete.
2. One reason for each gap over about a tenth.
3. Next month's daily budgets, worked out for its own number of days. A budget that fitted February runs over in March.
4. Any step that has to be undone on the first.

## What to say to the owner

| Case | Words to adapt |
|---|---|
| Ahead, and it pays | We will run out on the 23rd. Each order costs 61 against a target of 75. Would you like to add 900, or shall we slow down from tomorrow? |
| Ahead, and it does not pay | Spend is a third ahead and orders are not. We propose lowering it today while we find out why |
| Behind, and that is fine | We expect to finish 400 under. Nothing under target can use it, so we suggest keeping it |
| Behind through a fault | Ads were off for four days because a card was declined. We will not rush to catch up |

## Working out the weekday weights
1. Take orders or good leads by day for eight to twelve full weeks, from the business's own records.
2. Leave out sale days, holidays and days with an outage.
3. Add them up by weekday and divide each by the average of the seven.
4. Round to one decimal. More precision than that is noise.
5. Ask whether the leads of a quiet day are worse or only fewer. Weekend leads that nobody calls until Monday may deserve less money until someone does.

Made up counts of 90, 90, 90, 90, 108, 63 and 63 from Monday to Sunday average 84.9. Divided by it they give 1.1, 1.1, 1.1, 1.1, 1.3, 0.7 and 0.7. The script only uses the proportions, so 1, 1, 1, 1, 1.2, 0.7, 0.7 is the same pattern.

With fewer than about twenty orders on each weekday, the pattern is mostly chance. Use two groups, weekdays and weekends, or stay with the even spread.

## Setting the first daily budgets of a month
1. Write the budget for each campaign from the plan and not from last month's leftovers.
2. Divide by the days it will really run.
3. Check that one day buys at least a few clicks. A budget of 5 with clicks at 4 shows for minutes.
4. Add up all campaigns, all platforms, and compare with the month.
5. Put the dates of sales and budget steps in the calendar now, with the day each one ends.

## A pacing log
One line for each look makes the next month easier to set.

| Date | Spent | Pace | Changed | By | Why | Result at the next look |
|---|---|---|---|---|---|---|

Three months of it show whether the same campaign is always behind, which means its budget is wrong and not its pace.
