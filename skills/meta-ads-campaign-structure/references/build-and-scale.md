# Building, merging and scaling on Meta

Methods for the moves a structure plan leads to. Everything waits for approval. Before any move, note the date, the old setting and the last two full weeks of spend, results and cost per result.

## Build a new campaign
1. Confirm the event arrives once from browser and server, using the test events view.
2. Choose the objective and read which conversion place it assumes, which is website, app, form, messages or calls.
3. Set the budget at the level the plan says.
4. Choose the event, then the attribution setting. Match the rest of the account.
5. Set the real limits, which are country, legal age and excluded customers.
6. Leave placements open.
7. Add the ads. Fill the names from the pattern as you go, since nobody goes back to rename them.
8. Preview each ad in feed, Stories and Reels. Decide each automatic creative change with the preview open.
9. Add URL parameters with the dynamic name fields.
10. Start it early in a day and not late in the evening, so the first day's budget is not squeezed into a few hours.
11. Run `campaign-launch-check` before publishing.

## Merge many ad sets into one
1. List every ad set with its spend, results and cost for the last four to eight weeks.
2. Group them by event, country and offer. Each group becomes one ad set.
3. The home is the one with the most results. If it is narrow, make a new broad one instead and accept the fresh start.
4. Pick ads by results over the whole account and not by who sits in the home. Take the best three to five that give different reasons to buy.
5. Reuse the existing posts, so likes and comments stay.
6. Set the budget to the group's sum. When that is several times what the home had, go there in steps over two to three weeks and lower the others by the same amounts.
7. Switch the others off when the home holds its cost. Do not delete them.
- **Expect** a week or two of uneven results.
- **Undo** by switching the old ones on with their old budgets.

## Test new ads
**In the core ad set,** for small budgets.
1. Add two concepts on the edit day.
2. Give them a week. If neither gets spend, that is not proof they are bad. It means the system had safer choices.
3. If a concept deserves a fair trial, run it for a short time in its own ad set with a fixed budget.

**In a test campaign,** when the budget allows.
1. One ad set for each concept, two or three versions inside it.
2. Same audience, event and attribution setting as the core.
3. Ad set budgets, each large enough to spend two to three times the target cost within a week or two.
4. Decide with `ad-creative-testing`. Move winners into the core by reusing the post.
5. A winner that fails in the core was often helped by a small budget and easy buyers. Leave it a full week, then believe the core.

## Raise the budget
1. Check four things. Cost per result under the limit for two full weeks. The frequency steady. The shop's own orders rising with the reported ones. New ads ready.
2. Raise by about a fifth and hold for a week.
3. Read the extra money by itself.

```
cost of the extra results = (new spend - old spend) / (new results - old results)
```

4. Compare that figure with the most the business can pay. The average can look fine while the last step loses money.

| Extra results cost | Do |
|---|---|
| Under the target | Take the next step |
| Between target and break even | Hold. Bring new concepts before more money |
| Over break even | Go back one step |
| Too few extra results to tell | Wait another week. Do not guess |

Other ways to grow, in the order to try them. New concepts for a different buyer. A better offer or page. A new country. A second channel. A higher budget on a tired set of ads comes last.

## Bring the budget down
Step it down in the same way when the season ends. When cash forces a sudden cut, cut the test and retargeting campaigns first and leave the core whole. Halving everything leaves nothing that can learn.

## Move between events
1. Build the new event's ad set in the same campaign type, with the same best ads.
2. Run both for two weeks with separate budgets.
3. Compare the final sale from the shop's records and not each ad set's own result.
4. Switch the loser off.

## Add a country
1. Prices, delivery and the page exist in that market's own terms.
2. The budget can teach it. Do the learning sum with an assumed cost and mark it so.
3. Give it its own campaign when both countries must run. Otherwise the cheaper one takes the money.
4. Do not judge its cost against the home market. Judge it against its own margin after delivery and returns.

## When delivery is wrong

| What you see | Look in this order |
|---|---|
| No spend at all | Review status, start date, account spending limit, payment, a cost or bid limit set too low |
| Spends a little | Limit, tiny audience, daily budget under one result, few ads approved |
| Spends all on one ad | Normal. Act only when its cost is over target or the other concept needs a fair test |
| Learning limited | Merge, then an earlier event, then more budget |
| Good clicks, no results | The page, then the event, then the promise in the ad |
| Cost jumped on one date | Activity history for that day, then tracking, then the site, then a sale period where everyone bids |
| Cost creeps up over weeks | Creative wear. Use the best week table in `meta-ads-audit` |

## Worth knowing before you plan
- **Learning restarts for the ad set that was edited,** so a merged account feels each edit more. That is the price of a simple layout, and the reason for the edit day.
- **Two campaigns of one Page do not simply bid each other up.** When several of one advertiser's ads meet in an auction, Meta enters the one with the highest total value and leaves the others out, as read on 26 December 2026. The same page says a second ad account may not avoid this, since Meta can tell that both belong to one advertiser. So they lose delivery to each other instead, and they split results, budget and what is learned.
- **Duplicating a good ad set to scale it** splits its results in two. The copy is a new ad set, so it goes through the learning phase itself. Raise the budget instead.
- **A copied ad keeps its comments only if you ask.** When you duplicate, tick the box to show existing reactions, comments and shares on new ads. With creative customised by placement this works only once. Read on Meta's page on 26 December 2026.
- **The first days flatter or frighten.** The easiest buyers come first, and late sales are not in yet.
- **Broad is only as good as the event.** With junk leads as the signal, broad targeting finds more people who send junk.
