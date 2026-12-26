# Example Google Ads audit report

The account is made up for the example. It belongs to a shop that sells standing desks and spends about 3,160 a month. The review covered 1 to 30 November 2026. The layout is the one the skill asks for. A real report carries every finding and the full check list. This one shows five findings.

## Conclusion

Tracking is broken. Conversions are counted twice, so every cost and return figure in the account is wrong and comes first. After that, about 450 a month goes to three kinds of search that never sold a desk, and the one general campaign that beats its target is held back by its budget.

## What was checked

- **Type.** Online shop.
- **Evidence.** Campaigns, keywords, search terms, conversion actions, ads and change history as exports. Location options as screenshots. Paid orders from the store.
- **Assumption.** The target cost of 50 came from the owner and was not worked out from margin.

| Area | Checks that apply | With evidence | Passed |
|---|---|---|---|
| 1. Conversion tracking | 11 | 11 | 9 |
| 2. Structure | 11 | 11 | 10 |
| 3. Keywords and search terms | 9 | 8 | 5 |
| 4. Bidding and budget | 10 | 10 | 8 |
| 5. Ads and assets | 9 | 9 | 8 |
| 6. Landing pages | 7 | 0 | 0 |
| 7. Performance Max and Shopping | 11 | 5 | 4 |
| 8. Account hygiene | 7 | 7 | 5 |
| All | 75 | 61 | 49 |

Checks with evidence, 61 of 75. Checks passed, 49 of 61. The two figures are kept apart on purpose. Checks 1.8 and 1.12 do not apply, because the shop takes no leads or phone orders. Landing pages were not checked because no browser was available, and six Performance Max checks need Merchant Center access.

## Findings

- **1.3 One order is counted by two primary actions**
  - The list shows "Purchase" from the website tag and "GA4 purchase" from Google Analytics, both primary and both set to every.
  - Seen in the conversion actions export, rows 1 and 2. They report 61 and 35 purchases, and the second one first recorded on 14 November.
  - It touches all 3,164.55 of the spend.
  - From that day each order counts twice. The shop looks better than it is, and bidding pays for sales that did not happen.
- **1.13 Google reports more sales than the shop made**
  - Google Ads shows 96 purchases. The store took 82 paid orders from every source.
  - This is the proof for 1.3 and has no spend of its own.
- **2.5 Ads reach people outside the delivery area**
  - "Search Non Brand" is set to people in, regularly in or interested in the United Kingdom.
  - Seen in the location options screenshot of 2 December 2026.
  - It touches 1,612.75. How much went abroad is not known until the user location report arrives.
- **3.4 No negative list exists**
  - The shared library holds none. Searches with converter, diy and used spent 451.50 with no sale.
  - Seen in the search terms export. Only 55% of clicks had a visible search term, so the true figure may be higher.
- **8.1 Google changes the account by itself**
  - Four types of automatic change are on, including "Add broad match keywords".
  - Seen in the settings screenshot. The change history shows two keywords added this way in November.

## Top five fixes by money at stake

| # | Check | Spend it touches | What it is now | The change | Effect to expect | How to undo | Time |
|---|---|---|---|---|---|---|---|
| 1 | 1.3 | All 3,164.55 | Two primary purchase actions, a Google tag and an imported analytics purchase, count the same order | Set the imported action to secondary and correct any target on the same day | Reported purchases fall by the doubled share and bidding relearns for a week or two | Set the action back to primary and restore the target | 20 minutes and one test order |
| 2 | 2.5 | 1,612.75 | The non brand search campaign targets people in or interested in the United Kingdom | Change to presence only | Fewer clicks from people the shop cannot deliver to | Switch the setting back | 5 minutes |
| 3 | 3.4 | 451.50 | No negative list. Three word groups (converter, diy, used) spent this with no sale | Add the three negatives worked out by `search-terms-mining` | That spend stops. The converting searches were checked and none is blocked | Remove the negatives | 15 minutes |
| 4 | 4.3 | 402.10 | Non brand search beats its target and lost 22% of impressions to budget, while Performance Max spends freely over target | Move 10 a day from Performance Max to non brand search, after fix 1 has settled | More of the searches that already sell. Judge after two weeks | Move the 10 a day back | 5 minutes |
| 5 | 8.1 | Whole account | Auto applied recommendations are on, including one that adds broad match keywords | Turn off every one that was not chosen on purpose | No keyword or bid change arrives unreviewed | Turn them back on from the screenshot | 10 minutes |

Fix 1 comes before the rest whatever the spend, because fix 4 is judged on conversion data. Fixes 2, 3 and 5 do not depend on it and can go in the same day.

## What already works

- Brand searches have their own campaign.
- The Display Network is off in both search campaigns.
- Every live ad group has an approved ad with most of its slots filled.

## Not checked, and what would settle it

| Checks | What is needed |
|---|---|
| 6.1 to 6.7 | A browser tool, or screenshots of the three highest spend landing pages on a phone |
| 7.4 to 7.9 | The Merchant Center issues list, the product feed and the Performance Max insights export |
| 3.6 | The keywords export with the Quality Score columns added |

## Answers needed

1. Does the shop deliver outside the United Kingdom? Fix 2 assumes it does not.
2. What is the gross margin on a desk? It would replace the target of 50 with one that is worked out.

Nothing was changed in the account. Each fix waits for approval.
