# The six questions, check by check

Forty four checks behind the six questions. Walk them in order. Each line says what to look at, what counts as a fault and what to do about it. A line that needs data nobody supplied is written as skipped with the reason.

Stop going deeper once a cause explains the size of the movement. Still finish question 6, because broken counting can imitate every other fault.

Menu and column names are the ones in use when this list was written in December 2026. Confirm a name in the platform's help pages when it cannot be found.

## 1. Did spend move

- [ ] **1.1 Spend against the plan.** Divide the week's spend by the weekly share of the monthly budget. **Fault** is a gap nobody planned. **Fix** through `ads-budget-pacing`, which works out the daily figure for the rest of the month.
- [ ] **1.2 One campaign or all of them.** List the change in spend by campaign, largest first. **Fault** is a flat total that hides one campaign doubling while another stopped. **Fix** by reading those two and leaving the rest.
- [ ] **1.3 Days with no spend.** Look at the week by day. **Fault** is a day at or near zero. **Fix** by checking payment, an end date, a schedule, a rule that paused things and the account status, in that order.
- [ ] **1.4 Payment.** Open the billing page or ask the owner to. **Fault** is a declined card, a reached spending limit or an account budget that ran out. **Fix** is the owner's to make, since payment details are theirs.
- [ ] **1.5 Impression share lost to budget.** Read it for each search campaign. **Fault** is a campaign that beats its target and still loses share to budget. **Fix** by drafting a raise paid for by the weakest campaign.
- [ ] **1.6 Impression share lost to rank.** **Fault** is a rise with bids and budget untouched, which points at a rival or at quality. **Fix** by reading auction insights for the same dates, then `quality-score-improvement`.
- [ ] **1.7 A target that chokes.** **Fault** is spend falling after a target was tightened. **Fix** by moving the target back toward the last full month's real result.
- [ ] **1.8 Things that ended.** Promotions, experiments, seasonal campaigns, scheduled ads. **Fault** is an end date that passed with nothing in its place. **Fix** by asking whether the end was meant.
- [ ] **1.9 Disapproved or limited ads.** Filter ads and assets by status. **Fault** is a main ad that stopped showing. **Fix** through `ad-policy-disapprovals`.

## 2. Did traffic change

- [ ] **2.1 Clicks against impressions.** **Read** fewer impressions as less demand, less budget or lost rank. Read the same impressions with fewer clicks as a weaker ad or a stronger rival. The two have different fixes, so name which one it is.
- [ ] **2.2 Cost per click.** **Fault** is a value outside the earlier range. **Fix** by finding the campaign that moved, then its bid strategy, then its search terms. A dearer click with the same mix of searches is competition. A dearer click with a new mix is a targeting change.
- [ ] **2.3 The mix.** Compare the share of clicks from brand, general, retargeting and each network. **Fault** is an average that moved only because the mix did. **Fix** by reporting each part on its own.
- [ ] **2.4 New search terms.** Sort this week's terms by cost and mark those absent in the weeks before. **Fault** is spend on a meaning the business does not sell. **Fix** through `search-terms-mining`.
- [ ] **2.5 New placements.** On Meta read results by placement, and on Google display and video read where ads showed. **Fault** is a placement with a large share of spend and no result it can explain. **Fix** by asking first whether it had enough clicks to show one.
- [ ] **2.6 Place and hour.** **Fault** is spend outside the area served, or at hours when nobody answers a call campaign. **Fix** the location option or the schedule.
- [ ] **2.7 Cost per thousand impressions on Meta.** **Fault** is a rise with a steady click rate. **Read** it as a dearer auction and not as a bad ad. **Fix** nothing in week one. Look at the season and at audience size.
- [ ] **2.8 Clicks against sessions.** Compare ad clicks with sessions in analytics for the same days. **Fault** is a gap that grew this week. **Fix** by testing the final URL, redirects, the consent banner and the tags on the link.

## 3. Did conversions change

- [ ] **3.1 Count or rate.** **Read** fewer conversions at the same rate as a traffic matter, back to question 2. Fewer at a lower rate sits after the click.
- [ ] **3.2 Which conversion.** Split by conversion action. **Fault** is a total that moved because a soft action such as a page view started or stopped counting. **Fix** by reading the main action alone and passing the rest to `conversion-tracking-audit`.
- [ ] **3.3 The delay.** Find how long most sales take to appear. **Fault** is judging days that are still filling. **Fix** by moving the window back until it is full, and by saying which days were left out.
- [ ] **3.4 Value per conversion.** **Fault** is a return that fell while the cost per sale held. **Read** it as smaller baskets or a sale price. **Fix** by asking what was discounted.
- [ ] **3.5 One large order.** Take the largest order out and read the return again. **Fault** is a week that looks great or poor because of one order. **Fix** by showing both figures.
- [ ] **3.6 Lead quality.** Ask how many of the week's leads were real, reached and fit. **Fault** is a cheap lead week with few real ones. **Fix** by judging on cost per good lead, and by checking what form or audience was added.
- [ ] **3.7 The offer.** Prices, stock, delivery times, a code that expired. **Fault** is a change on the site the ads do not know about. **Fix** the ad or the page so they agree.
- [ ] **3.8 The rest of the business.** Compare with orders that did not come from ads. **Read** a fall in both as demand, stock or the site. A fall in ads alone is inside the account or its tracking.

## 4. Did creative wear out

- [ ] **4.1 Each top ad against its own best weeks.** **Fault** is a main ad whose click rate and conversion rate both slid over several weeks. **Fix** by briefing its replacement through `ad-creative-briefs` before pausing it.
- [ ] **4.2 Frequency.** **Read** it beside results and never alone. High frequency with steady results is fine, above all in retargeting. **Fault** is frequency climbing while results fall. **Fix** with new ideas first and a wider audience second.
- [ ] **4.3 Spend resting on one ad.** **Fault** is most of the budget on one ad with nothing tested behind it. **Fix** by opening a test through `ad-creative-testing`. Leave the winner on.
- [ ] **4.4 New ads that get no spend.** **Fault** is calling them losers. They were never tested. **Fix** by testing them where they are given a budget.
- [ ] **4.5 Wear or demand.** Compare old and new ads in the same week. **Read** all ads falling together as something other than wear.
- [ ] **4.6 Comments under the ads.** Read them on the live posts. **Fault** is an unanswered complaint or a spam link at the top. **Fix** by drafting a reply for the owner, and hide spam only with their yes.
- [ ] **4.7 Out of date words.** Last month's sale, a year, an event that passed. **Fix** by listing the exact line and its replacement.

## 5. Did the landing page break

- [ ] **5.1 Load the live URL.** Copy it from the running ad with its tracking tags. **Fault** is an error, a redirect to the home page or a page for a product that is gone. **Fix** by pausing the ads that point to it, once approved, until the page is back.
- [ ] **5.2 Conversion rate by device.** **Fault** is a phone rate that fell while the computer rate held. **Fix** by walking the page on a phone and naming the step that fails.
- [ ] **5.3 Conversion rate by page.** **Fault** is one page falling while the others held. **Fix** through `ad-landing-page-check`.
- [ ] **5.4 Site changes.** Ask what went live and on which day. Themes, apps, checkout steps, forms, pop ups, consent banners. **Fault** is a change dated the day the number moved. **Fix** by asking the site owner to undo or repair it.
- [ ] **5.5 Form and checkout, end to end.** Ask the owner to send one real test. **Fault** is an error, a missing payment method, or a message that never reached the inbox. **Fix** with whoever runs the site.
- [ ] **5.6 The phone line.** For call goals ask who answered and how many calls were missed. **Fault** is paid calls going to voicemail. **Fix** the schedule or the cover.

## 6. Did tracking break

- [ ] **6.1 Platform against the order book.** Put both counts side by side by day. **Fault** is a gap that changed. A steady gap is normal, since each counts in its own way. **Fix** by calling it Check tracking first and handing over to `conversion-tracking-audit`.
- [ ] **6.2 Conversions doubled.** **Fault** is a jump in counted sales with flat orders. **Read** it as a tag that fires twice. It is as serious as a fall, because bidding will spend more on it.
- [ ] **6.3 A rate too good to be true.** **Fault** is a conversion rate that suddenly passes anything the site ever did. **Fix** by finding which action rose.
- [ ] **6.4 Consent.** **Fault** is a new or changed banner, or a drop in the share of visitors who accept. **Fix** by testing both answers in a clean browser window.
- [ ] **6.5 Imports.** Read the date of the last offline import. **Fault** is an import that stopped. **Fix** by asking who owns it and sending the missed days if the platform still takes them.
- [ ] **6.6 Settings that change the count.** Attribution setting, counting one or every, conversion window, primary or secondary. **Fault** is an edit inside the period. **Fix** by comparing only periods on the same setting.

## What a pattern usually means

Use this after the checks. A pattern is a place to look and never a verdict.

| Pattern | Look first at |
|---|---|
| Impressions down, click rate and conversion rate steady | Budget, payment, demand, a tightened target |
| Impressions up, click rate down, cost up | Wider match, a new network, a new audience |
| Clicks steady, conversions down, orders steady | Tracking |
| Clicks steady, conversions down, orders down | Page, checkout, stock or price |
| Everything down on one platform only | Account status, payment, an edit |
| Everything down on every platform | Site, season, stock |
| Cost per click up, impression share down | A rival, then ad quality |
| Conversions up, orders flat | Double counting or a soft action |
| Cost per lead down, good leads down | An easier form or a looser audience |
| Return down, cost per sale flat | Order value |

## The daily look in a launch week

A new campaign gets a short look each day for faults only. Judging cost this early leads to edits, and edits delay the learning the launch is waiting for.

| Day | Look for | Fault | Do |
|---|---|---|---|
| 1 | Ads approved, spend above zero, one click landed on the right page with its tags intact | No impressions by the end of the day | Check approval, payment, dates, bid limit, then audience or keyword status |
| 2 | Search terms or placements so far | A meaning the business does not sell | Add the negative the same day. This edit is safe early |
| 3 | A first conversion, compared with the order book | Orders from ads in the shop and none counted | Call Check tracking first and stop adding budget |
| 4 to 6 | Spend by ad group or ad set | One part takes everything while the others never show | Note it. Change it only when the starved part is one the plan depends on |
| 7 | The first weekly check | Fewer than three earlier weeks to compare with | Use the plan's assumptions as the yardstick and say so |

**Leave alone in week one.** Bids, targets, audiences and budgets, unless spend is running away or going to the wrong place.

**What running away means.** Spend past the daily figure agreed in the plan for two days, or a full target cost spent several times over on something that plainly does not fit. A day above the daily budget by itself is normal on platforms that average spend over a longer period.

## A weekly note in the shape to copy

Keep one short note per week in the same file. Three notes side by side show what one cannot.

```
Week        2 to 8 November
Call        Hold
Because     Cost per sale 52.10, inside the range of 44 to 55
Moved       Clicks from phones up, no edit found, unexplained
Order book  208 orders, platform 31 from ads, usual gap
Last call   Fix on the capped brand campaign. It no longer loses share to budget
Next look   16 November, phone conversion rate
```

**Reading several notes together.** The same unexplained item twice is worth an hour of digging. The same Fix twice means the repair did not hold. Hold for six weeks in an account that misses its target means the weekly check is the wrong tool, and an audit is due.
