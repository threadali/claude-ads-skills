# Checking the inputs

Thirty two checks. The sums are simple, so a wrong answer nearly always starts with a wrong input. Each line says what to look at, what counts as a fault and what to do.

## 1. Order value

- [ ] **1.1 Tax is out.** Ask whether the figure is what the buyer pays or what the business keeps. **Fault** is a price with sales tax. **Fix** by dividing by one plus the rate. Taking the percent off instead gives the wrong number.
- [ ] **1.2 Discounts are in.** **Fault** is the list price while most orders use a code. **Fix** with revenue divided by orders for the last three full months.
- [ ] **1.3 The average is not a story about five orders.** Compare the average with the middle order. **Fault** is an average far above it. **Fix** by using the middle one for the limits, or by splitting trade and private buyers.
- [ ] **1.4 Paid visitors were read apart.** **Fault** is a site average that loyal customers pull up. **Fix** with the order value of ad visitors, when there are enough.
- [ ] **1.5 The season is typical.** **Fault** is an average from December. **Fix** with twelve months, or one figure for each season.
- [ ] **1.6 Cancelled and unpaid orders are out.** **Fault** is orders placed counted as orders paid. **Fix** in the shop export.

## 2. Costs that move with the order

- [ ] **2.1 Goods are at landed cost.** **Fault** is the supplier's price with no freight or duty. **Fix** from invoices.
- [ ] **2.2 Delivery is what the business pays.** **Fault** is the fee shown to the buyer. **Fix** with the courier's bill divided by parcels, surcharges included.
- [ ] **2.3 Free delivery is counted.** **Fault** is a margin worked out as if the buyer paid for it. **Fix** by taking the full cost off.
- [ ] **2.4 Fees are on the whole payment.** **Fault** is a fee worked out on the price without tax. **Fix** by applying it to what the buyer pays.
- [ ] **2.5 Returns are counted twice over.** They lose the profit and they cost freight and damaged goods. **Fault** is only the first, or neither. **Fix** with `true_margin.py`.
- [ ] **2.6 Labour that grows with each job is in** for services. **Fault** is a plumber's margin with no wages, because the owner does the work. **Fix** with what it would cost to pay someone.
- [ ] **2.7 Fixed costs are out.** **Fault** is rent spread over orders, which changes the margin each time volume changes. **Fix** by keeping it for the share of profit question.
- [ ] **2.8 Support and warranty are in where they are large.** **Fault** is a product with one repair in ten and no line for it. **Fix** with last year's cost divided by orders.

## 3. Rates

- [ ] **3.1 The page rate is for ad clicks.** **Fault** is the whole site's rate with brand searches and newsletter readers in it. **Fix** with conversions divided by clicks for the campaign type in question.
- [ ] **3.2 Enough clicks stand behind it.** **Fault** is a rate from 60 clicks. **Fix** by giving the range it could be, and say how many clicks would settle it.
- [ ] **3.3 The close rate counts all leads.** **Fault** is customers divided by quotes sent. **Fix** with customers divided by leads received.
- [ ] **3.4 It has had time to finish.** **Fault** is this month's leads when a sale takes three. **Fix** by using leads old enough to have decided.
- [ ] **3.5 It is for this source.** **Fault** is the rate of referrals used for cold ad leads, which is nearly always better. **Fix** with ad leads only. If there are none yet, show the result at half the referral rate as well and mark it assumed.
- [ ] **3.6 Junk is in or out on both sides.** **Fault** is a cost per raw lead set against a target per qualified lead. **Fix** by using one kind throughout.

## 4. Click cost

- [ ] **4.1 It comes from the right place.** **Fault** is an account average that includes cheap brand clicks. **Fix** with the click cost of the searches in question.
- [ ] **4.2 An estimate is marked as one.** **Fault** is a tool's figure written like a fact. **Fix** by giving low and high and running both.
- [ ] **4.3 It is what growth will cost.** **Fault** is today's click cost for a plan that triples the spend. **Fix** by testing a click cost a quarter higher.
- [ ] **4.4 Clicks are the right clicks.** **Fault** is all clicks on Meta, likes included. **Fix** with link clicks.

## 5. Repeat purchases

- [ ] **5.1 They follow one group.** **Fault** is all revenue divided by all customers. **Fix** by taking everyone who first bought in one month and following them.
- [ ] **5.2 People who never returned count as zero.** **Fault** is an average over repeat buyers only. **Fix** by dividing by everyone who started.
- [ ] **5.3 It is profit and not revenue.** **Fix** by applying the margin of the later orders, which often differs.
- [ ] **5.4 The time has passed.** **Fault** is a five year value from a two year old business. **Fix** by stopping at the last real month.
- [ ] **5.5 Ad customers behave like the rest.** **Fault** is loyal early customers standing in for bargain hunters from an offer ad. **Fix** by looking at ad customers alone, or halve it and say so.

## 6. The answer itself

- [ ] **6.1 The target matches what the platform counts.** Tax, delivery, view based sales and later refunds. **Fault** is a target from the books set in a platform that counts differently. **Fix** by converting it.
- [ ] **6.2 The business can deliver the volume.** **Fault** is a budget that buys more than the team can serve. **Fix** by capping it at capacity.
- [ ] **6.3 The cash lasts.** **Fault** is a plan that pays back in month five with two months of cash. **Fix** by slowing the spend to what the cash can carry.

## When a number is missing

| Missing | How to get it in a day | What to say until then |
|---|---|---|
| Margin | One recent supplier invoice, one courier bill and the payment provider's statement for the three best sellers | No target. Only the page rate needed for a range of margins |
| Close rate | The last fifty leads, read with the person who answers them | Cost per lead allowed at 10%, 20% and 30%, marked as a table to choose from |
| Page rate | Ad clicks and conversions for the last 90 days | The page rate needed. The reader can judge whether it is likely |
| Click cost | A keyword tool's low and high for ten buying searches | Both ends of the range |
| Repeat profit | An order export with customer and date | First order only |

A table of needed values is a real answer. A single number built on a guess only looks like one.
