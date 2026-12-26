# The money gate checklist

Twenty checks in five areas. Mark each one Pass, Part, Fail, Not checked or Does not apply, and write the evidence next to it. Part means the check holds for some of the account, so name the part that fails. Five checks are critical, because more money on top of any of them makes the damage bigger.

## Truth of the numbers

- [ ] **T1 The count was compared with the business's own records. Critical.**
  - *Look at* own orders or leads and each platform's count for the same dates and time zone.
  - *Pass* when the gap has a known cause and a steady size.
  - *Fail* when one platform reports more than the business took from every source, or the gap moved and nobody knows why.
  - *Not checked* when the business has not supplied its records. This is the most common missing item.
  - *Fix* through `conversion-tracking-audit`.
- [ ] **T2 Nothing is counted twice. Critical.**
  - *Look at* primary actions with the same goal and different sources, and at browser and server events without a shared ID.
  - *Pass* when one test order gave one conversion, or order IDs in the platform are unique.
  - *Fail* when two active senders for one outcome are proven to count the same order.
  - *Part* when two exist and nobody has tested whether they overlap.
  - *Fix* by making one of them secondary.
- [ ] **T3 Bidding aims at a real outcome. Critical.**
  - *Look at* the conversion each campaign optimises for and not only at the account default.
  - *Pass* when it is a sale, a customer or a lead that sales would recognise.
  - *Fail* when it is a page view, a click or time on site.
  - *Part* when some campaigns, named, still aim at a soft step.
  - *Fix* by changing the goal in those campaigns, and expect relearning.
- [ ] **T4 Settings are known and matched.**
  - *Look at* attribution setting, currency and time zone for each platform.
  - *Pass* when they are written down and comparisons use the same ones.
  - *Fail* when a decision was made by comparing two platforms with different settings.
  - *Fix* by putting the setting beside each number from now on.

## Profit

- [ ] **P1 The break even cost is known. Critical.**
  - *Look at* the margin and where it came from.
  - *Pass* when it comes from the business's own costs, after goods, delivery, payment fees and usual discounts.
  - *Fail* when the target in use is above break even and nobody noticed.
  - *Not checked* when there is no margin. A target copied from last year is not evidence.
  - *Fix* with `ads-unit-economics`.
- [ ] **P2 Cost per sale holds on the business's own records.**
  - *Look at* spend divided by own sales that came from ads, over a period long enough for late sales to arrive.
  - *Pass* when it is under the limit in most weeks and not only on average.
  - *Part* when it holds only with brand or returning buyers inside it.
  - *Fail* when it is over the limit on enough sales to judge.
  - *Fix* by moving money to what holds, then cutting waste, then the page.
- [ ] **P3 The last increase paid for itself.**
  - *Look at* extra spend divided by extra own sales, two periods of the same length, with the script.
  - *Pass* when the cost of the extra sales is under break even and chance does not explain it.
  - *Part* when it is too close to call.
  - *Fail* when the extra sales cost more than break even.
  - *Not checked* when the budget was never raised. When everything else passes, an approved test step of about a fifth with an end date settles it. That is a test and not a Scale verdict.
- [ ] **P4 Brand and returning buyers are apart.**
  - *Look at* brand campaigns, brand searches inside other campaigns, and new against returning in the order list.
  - *Pass* when the return without both is known.
  - *Part* when brand is split by campaign and still leaks into Shopping or Performance Max.
  - *Fail* when one average is reported and decisions rest on it.
  - *Fix* by splitting the report today and the campaigns after.

## Reach

- [ ] **R1 The money reaches the intended buyer.**
  - *Look at* the top 50 searches, the top placements, and the age, place and device breakdowns, by cost.
  - *Pass* when nearly all the visible spend fits.
  - *Part* when one campaign, named, brings most of the misfit.
  - *Fail* when a fair share goes to people who could never buy. State the share and the amount.
  - *Fix* with `search-terms-mining`, exclusions or the location setting.
- [ ] **R2 Exclusions are kept up.**
  - *Look at* the date of the last negative or exclusion, where the lists are attached and how old customer lists are.
  - *Pass* when they were touched in the last month and reach every campaign that needs them.
  - *Fail* when lists are missing, detached or a year old.
  - *Fix* the attachments first, then the content.
- [ ] **R3 Campaigns do not compete with each other.**
  - *Look at* the same keyword or product in two campaigns, and ad sets with the same people.
  - *Pass* when each search or person has one intended home.
  - *Fail* when two campaigns trade the same sales back and forth.
  - *Fix* by choosing the home and excluding it from the other.
- [ ] **R4 There is room to grow.**
  - *Look at* impression share lost to budget on search outside brand, and at reach against spend on social.
  - *Pass* when winners lose impressions to budget, or when reach still rises with spend.
  - *Part* when room exists only in campaigns that miss the limit.
  - *Fail* when share is lost to rank only, or reach stands still. More budget would buy the same people again.
  - *Fix* with new themes, places, products or messages before more money.

## Message

- [ ] **M1 Claims are true and allowed. Critical.**
  - *Look at* every live headline, description, asset, picture and spoken line in the ads with most of the spend.
  - *Pass* when each claim has proof on file, categories that must be declared are declared and nothing is rejected.
  - *Fail* when a claim cannot be proven, a review or number is made up, or a rule was plainly broken.
  - *Fix* by pausing the ad today and going to `ad-policy-disapprovals`.
- [ ] **M2 The promise is the same all the way.**
  - *Look at* the search or audience, the ad and the first screen of the page, side by side, for the five dearest pairs.
  - *Pass* when the page repeats the ad's main words and offer.
  - *Fail* when ads lead to a home page or a price differs.
  - *Fix* by choosing a closer page, then changing the words.
- [ ] **M3 The page works on a phone.**
  - *Look at* the page on a real phone and follow it to the last step. Ask before sending a test.
  - *Pass* when a form or checkout completes.
  - *Fail* when any step breaks, hides the button or loses the basket.
  - *Fix* before anything else in this area, because every channel pays for it.
- [ ] **M4 Creative is fresh and the next one is ready.**
  - *Look at* top ads against their own best weeks and at the date of the newest concept.
  - *Pass* when the top ads hold and something new is in test.
  - *Fail* when one ageing ad carries the account.
  - *Does not apply* to an account with text ads only, where 5.1 and 5.2 of `google-ads-audit` do the job.
  - *Fix* with `ad-creative-briefs`.

## Control

- [ ] **C1 Money goes to what earns.**
  - *Look at* cost per own sale by campaign beside its budget limits.
  - *Pass* when the best campaigns are not capped while weak ones spend freely.
  - *Fail* when they are. Moving money inside the account comes before adding any.
  - *Fix* by moving a step from the weak to the strong.
- [ ] **C2 Bidding fits the volume.**
  - *Look at* conversions per campaign or ad set beside the strategy in use.
  - *Pass* when targets have enough recent conversions behind them.
  - *Fail* when many small parts each run a target on a handful.
  - *Fix* by merging before changing the strategy.
- [ ] **C3 Changes are few and explained.**
  - *Look at* 90 days of change history, by person and by day.
  - *Pass* when each large change has a reason and time to settle.
  - *Fail* when there are daily edits, changes that undo each other or automatic changes nobody chose.
  - *Fix* with one change day a week and a log.
- [ ] **C4 Someone is in charge.**
  - *Look at* who checks the account each week, what they wrote last time and how a bad change is undone.
  - *Pass* when a name, a date and a way back exist.
  - *Fail* when nobody has looked for weeks, or only one person has access.
  - *Fix* with `ads-weekly-check` and a second administrator.

## Verdict

Read from the top. The first row that fits is the verdict.

| Verdict | When |
|---|---|
| Stop new spend | A critical check is a proven Fail |
| Not decided | A critical check, P2 or P3 is Not checked. Name the export that would settle it |
| Fix first | A critical check is Part, or P2 or P3 is Fail or Part, or three or more other checks are Fail or Part |
| Scale | Critical checks Pass, P2 and P3 Pass, and fewer than three others Fail or Part |

A critical check that does not apply needs its reason in writing. P2 and P3 always apply to a business that wants to spend more.

When the verdict is Scale, say by how much and how the result will be read. A step of about a fifth of the budget, held for a full week before the next one, is a cautious starting value that the owner can change. One of Meta's own pages suggests no more than 20% a day.

## Things this checklist will not let you do

- Turn a missing export into a Fail.
- Treat frequency, worn out creative and a saturated audience as one finding. They are three, each with its own evidence.
- Add conversions from two platforms into one total.
- Call spend wasted before it has had enough clicks to judge.
- Hide a critical Fail behind nineteen good marks.
