---
name: ad-creative-testing
description: Plan and read creative tests for Meta ads and other paid social, with how much to spend per concept, when a result is readable, a keep, iterate, stop or too early call for every ad, how to tell real creative fatigue from noise, and a learning log. Use when asked how to test Facebook ad creative, how many ads to test, how long to run an ad before killing it, which ad is the winner, when to turn off an ad, whether an ad is fatigued, why a winning ad stopped working, or how to scale a winning ad.
metadata:
  version: 1.0.0
---

# Ad creative testing

Most creative tests are called too early on too little spend, and most accounts keep testing small tweaks to an idea that was never strong. This skill sets a fair test for each concept, reads the result against the business's own numbers and writes down what was learned so it is not tested twice.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

- This file holds the order of work, the calls and the sums.
- `references/test-designs.md` holds the ways to set up a test on Meta, TikTok, LinkedIn, YouTube and Google, with the steps and the traps of each.
- `references/reading-results.md` holds 30 checks on a result, the reading of wear, and the learning log.

## Rules that matter

**What needs a yes first.** Launching, pausing or raising anything. The test budget, which should be money the owner can lose. Calls are recommendations.

**What is never done.**
- No ad is stopped or scaled on one day of data.
- No ad gets a verdict before its fair spend, however good or bad it looks.
- No winner is declared from clicks, views or likes alone.
- No winner is declared before platform results are compared with the business's own orders or leads.
- No ad is edited in the middle of a test. A price that is wrong is the exception, and the test starts again after it.
- No general kill number is used. Every threshold here comes from this business's target cost.
- No figure is read off the table by eye. Code adds it up.

**Where the truth comes from, in this order.** The business's own orders or leads. The final conversion in the platform. An earlier step, named as a stand in. Click and hold rates, as hints about why. When the first two disagree on the winner, the first decides.

**A long running ad from a competitor suggests it works. It does not prove it.**

## Start here, which case is it

| Case | What changes |
|---|---|
| Planning a test | Steps 1 to 5, then launch through `campaign-launch-check` |
| Reading a finished or running test | Steps 1, 6 and 7. Work out fair spend first even when nobody set one |
| "Which ones do I kill?" after a few days | Usually too early for most of them. Give each a call and the spend at which to look again |
| Something that worked is fading | Go to the wear part of `references/reading-results.md` |
| One result costs a lot, such as over 200 | Test fewer concepts, on an earlier step, for longer |
| Under one result a day in the whole account | One concept against the current best, a month at a time |
| Testing words, not pictures | The same rules. In search ads read lines through the asset report instead |
| Nothing ever wins | The ads may not be the trouble. Check offer, page and target before ordering more |

## The method

### 1. Collect the inputs
- The target cost per result from `ads-unit-economics`.
- The test budget, and by when it may be spent.
- The concepts with their angles and what each is meant to teach.
- The current best ad with its real cost over the last full weeks.
- For running ads an export by ad with spend, impressions, reach, frequency, clicks, results and cost per result by week.
- How long a sale usually takes to show up after the click.
- What was edited during the test, from the activity history.

### 2. Test concepts before details
A new angle or a new format can change results several times over. A button colour cannot.

| Order | Test | Worth it when |
|---|---|---|
| 1 | Angle or offer | Always first |
| 2 | Format or person | The angle has shown life |
| 3 | Opening | The body works and few people stay |
| 4 | Length, music, colour, button | Hardly ever on a normal budget. The difference is too small to see |

A test can only find a difference larger than its noise. With about ten results on each side, only a gap of about double stands out, and even that not surely.

### 3. Set a fair spend per concept before launch
As a working rule from practice, a concept needs to spend about two to three times the target cost per result before no results means much.

```
fair spend              = target cost x 2.5
concepts at once        = test budget / fair spend, rounded down
days                    = fair spend / daily budget for each concept
```

Why that range. If an ad truly ran at the target, it would still show no result about 14 times in 100 after spending twice the target, 8 times in 100 at two and a half times, and 5 at three times. So it is enough to stop a bad one and not enough to be sure of a good one.

For rarer conversions, judge on an earlier step such as add to cart or a submitted lead, and say that this is a proxy. Before trusting it, check on older ads that the ones that won on the early step also won on sales.

If the days come out above about three weeks, test fewer concepts. If they come out under four, spread the money so the test sees a weekday and a weekend.

### 4. Keep the test clean
- New concepts run in their own place with the same audience and the same optimisation event, so the creative is the only thing that differs.
- Give each concept its own ad set and budget when each must get a fair spend. In one shared ad set the platform picks a favourite within a day.
- Start them all at the same hour.
- Do not edit ads during the test.
- Avoid the week of a sale, unless the ad is for the sale.
- Use the same page, unless the page is part of the concept.

### 5. Write the deciding line first
Before launch, write the fair spend, the date, the measure and what happens on each outcome. "On 14 March, at 75 spent each, cost per purchase from the shop. Under 30 moves to the main campaign." A test without that line ends in an argument.

### 6. Give every ad one call, with the script when there is an export

```
python scripts/read_creative_test.py ads.csv --target-cost 30 --test-budget 750
```

Paths are relative to this skill's folder. If `python` is not found, use `python3`. It reads an ad level export from Ads Manager, totals each ad, works out the fair spend and prints one call per ad with its reason. Run it even when the table looks easy to read by eye. With no export, apply the same table by hand and show the sums.

| Call | When |
|---|---|
| Too early | The ad has not reached its fair spend, or is still inside the days when sales arrive late |
| Keep | It beats the target cost at fair spend. Move it to the main campaign |
| Iterate | A cost near the target, which the script takes as within 30% of it, often with strong early signs such as a high click rate or hold rate. Make a variation |
| Stop | It reached fair spend and its cost is well over the target with no strong early signs |

### 7. Ask how much is luck

```
python scripts/how_sure.py ads.csv --target-cost 30
```

It reads the same file and prints, for each ad, how likely that count would be if the ad truly ran at the target, and the range its true cost plausibly sits in. Keep is a decision about money and not a proof. It says that this ad has earned more spend, and more spend will show the rest.

| Call and luck | Do |
|---|---|
| Keep, and luck is unlikely | Move it and step the budget up |
| Keep, and it cannot be told from target | Move it, leave the budget alone and read it again after another two fair spends |
| Stop, and luck is unlikely | Stop it and write the lesson |
| Stop, and it only leans worse | Stop it when others wait for the money. Do not call the angle dead |
| Several ads tested, one lone winner | Expect it to do a little worse later. The best of many was also the luckiest |

### 8. Find out why
The call says what. These say where it broke.

| Sign | Looks at | If low |
|---|---|---|
| Share who watch past about three seconds | The opening | New opening, same body |
| Share who watch most of it | The body | Cut it, or show the product earlier |
| Click rate on links | The reason to act | A clearer offer or ask |
| Page views per link click | Page speed, wrong taps | Fix the page before the ad |
| Results per page view | The promise and the page | Compare what the ad says with the first screen |

Compare each only with other ads of the same format in the same account. A film and a still do not share a scale.

**Then watch the ad itself.** The numbers tell you which second. Only looking tells you why.

### 9. Read fatigue against the ad's own past
An ad is fatigued when its click rate falls and its cost per result rises against its own best weeks while frequency climbs. One bad week is noise. A change of audience, budget or season explains many drops, so check the change history first.

### 10. Refresh by repurposing
Keep the message that won and change the hook, the format or the person saying it. Do not clone the same ad with a new name.

### 11. Write the learning log
One line per concept with the angle, format, spend, result, call and what it taught. Write the lesson about people and not about pixels. "Buyers fear the wobble more than the price" can feed ten ads. "Blue did better" feeds none.

## Look in the places a quick pass misses
- **Late sales.** The last days always look dear.
- **Doubled or missing events.** A winner on a doubled event is a winner by half.
- **Placement mix.** One ad went to Reels and the other to the feed. Compare within a placement when the split differs a lot.
- **Old buyers.** The winner may have been shown mostly to customers.
- **View based sales** that make up most of one ad's results.
- **One large order** that carries the return. Look at the count and not only at the value.
- **An offer in one ad only.** Then the offer won and not the film.
- **Refunds.** An ad that promises too much sells well and comes back.
- **An ad that gets no spend.** That is not a loss. It was never tested.

## Questions worth asking
- **What would you do with a winner?** If there is no budget behind it, test less and make fewer.
- **Did anything else change in these weeks?** Price, stock, page, email campaigns.
- **Can you give me orders with their source for the same days?** Without it, each call is marked platform only.
- **Is there a cost at which you would rather have fewer sales?** It settles the near ones.

## Output format

**The calls and the log are tables. The reading is short bullets.**

1. **Conclusion.** What moves up, what stops, what needs more time.
2. **The fair spend sum** and how many concepts fit the budget.
3. **Call table.** Ad, angle, spend, results, cost per result, call, reason.
4. **Luck table** from the second script, for the ads with a Keep or Stop.
5. **Why,** one line for each decided ad, with the second or the line that broke.
6. **Fatigue reading** for top spending ads against their own best weeks.
7. **Too early ones,** each with the spend and date at which to look again.
8. **Next concepts to make,** tied to what was learned.
9. **The learning log,** updated.
10. **Not checked,** such as orders in the shop.

## Worked example
A made up desk shop tested seven ads on Meta with a target cost per purchase of 30. The sample export ships with the skill in `assets/sample-ads.csv`. This is the call table the script printed, unedited.

```
python scripts/read_creative_test.py assets/sample-ads.csv --target-cost 30 --test-budget 750
```

| Ad | Spend | Results | Cost per result | Click rate | Frequency | Call | Reason |
|---|---|---|---|---|---|---|---|
| Video_BackPainHook_v1 | 214.60 | 9 | 23.84 | 1.65% | 1.4 | Keep | Beats the target cost at fair spend. Move it to the main campaign |
| Static_WarrantyProof_v1 | 96.30 | 3 | 32.10 | 1.08% | 1.2 | Iterate | Within 30% of the target. Make a variation of it |
| Video_FounderStory_v1 | 131.40 | 1 | 131.40 | 1.95% | 1.3 | Stop | Well over the target at fair spend. The click rate is strong, so reuse the hook on a new body |
| Video_AssemblyDemo_v1 | 118.75 | 2 | 59.38 | 1.14% | 1.3 | Stop | Well over the target at fair spend with no strong early sign |
| Static_PriceFrom349_v1 | 88.90 | 0 | none | 0.71% | 1.2 | Stop | Reached fair spend with no result and no strong early sign |
| UGC_TallPersonReview_v1 | 52.10 | 3 | 17.37 | 1.50% | 1.1 | Too early | Under target so far, but only 69% of fair spend. Keep it running |
| Carousel_TopsAndFrames_v1 | 41.20 | 1 | 41.20 | 0.89% | 1.1 | Too early | Has spent 55% of the fair spend. Do not judge it yet |

Fair spend was 75 an ad, which is 2.5 times the target. Two things in this table are easy to get wrong by eye. The review ad has the best cost per result and is still too early, because three sales on 52 of spend can be luck. The founder story has the best click rate and is stopped, because clicks that do not buy are not a win. The learning log line for it reads "story hook earns the click, body does not sell, reuse the hook on the back pain body".

**How sure is it?** The second script was run on the same file. Part of its table.

| Ad | Spend | Results | Expected at target | Chance by luck if truly at target | Plausible cost per result | Reading |
|---|---|---|---|---|---|---|
| Video_BackPainHook_v1 | 214.60 | 9 | 7.2 | 29% | 15.11 to 39.50 | Cannot tell from target yet |
| Video_FounderStory_v1 | 131.40 | 1 | 4.4 | 7% | 33.78 to 1,247.15 | Worse than target, luck is unlikely |
| Video_AssemblyDemo_v1 | 118.75 | 2 | 4.0 | 24% | 22.31 to 223.29 | Leans worse |
| Static_PriceFrom349_v1 | 88.90 | 0 | 3.0 | 5% | 38.61 or more | Worse than target, luck is unlikely |

So the winner is moved to the main campaign and its budget is not doubled, because nine sales could still come from an ad that costs 39. The assembly film is stopped to free money, while the log says "leans worse, angle not settled" instead of "nobody cares about assembly". The price ad is a firm no.

The back pain film also needs its words read before it gets more money. Its name alone suggests a claim that `meta-ad-copy` would question.

## Illustration
Why ideas come before details. Picture an invented shaving soap, Harrow & Pine, that has always advertised to older men with a photo of the tin. A new film speaks instead to the people who buy it for them as a present, in one absurd unbroken scene. That is a change of listener, message and form at once. No test of button colours on the old ads could have led there. Small tests make a known idea better. Only a different idea finds a different result. The brand is made up to show the reasoning.

## Check before you send
- The fair spend sum is shown with the target cost it came from.
- Every ad has exactly one call, and no ad under fair spend is called Keep or Stop.
- Every Keep carries its luck reading, and an unsure one does not get a larger budget yet.
- Ads that got no spend are called too early and not failed.
- Winners are checked against the business's own orders or leads, or that check is marked not done.
- The last days, whose sales are still coming in, are left out or named.
- Fatigue is read against the ad's own best weeks, with the change history looked at first.
- Each decided ad was watched or read, and has a reason besides its numbers.
- The learning log has one line per concept, about people.

## What comes next

| Now you have | Go next to | Take with you |
|---|---|---|
| A lesson and no new ads | `ad-creative-briefs` | The log and the angles never tried |
| A winner to scale | `meta-ads-campaign-structure` | The ad, its real cost and its luck reading |
| Strong clicks and few sales everywhere | `ad-landing-page-check` | The ads and the results per page view |
| Results the shop cannot see | `conversion-tracking-audit` | The dates and both counts |
| A tired account, not one tired ad | `meta-ads-audit` | The weekly export |
