# Changing the structure of a live account

A live account has history, habits and sales that somebody relies on. So the aim is the smallest set of moves that fixes the layout, each one readable on its own.

## Rebuild, repair or leave it

Count the failed lines in sections 1 to 4 of `structure-checks.md` for the campaigns that hold most of the spend.

| What you count | Do |
|---|---|
| Up to three, and results are at or near target | Leave the layout. Fix those lines in place |
| Four or more, and some campaigns work | Repair. Keep the working campaigns and move the rest toward them |
| Most lines fail and nothing meets target | Rebuild beside the old account layout, one campaign at a time |
| Tracking is unproven | Neither. No layout can be judged until the count is right |
| Peak season within about six weeks | Leave it. Fix waste only, and plan the change for after |

An owner who asks for a fresh start usually wants the results to change and not the layout. Show the table of what would really improve.

## Before the first move
1. Export campaigns, ad groups, keywords, ads, assets, negatives and settings. Keep the files with the date in the name.
2. Write down the last full period for each campaign. Cost, conversions, value, cost per conversion, impression share and what share was lost to budget and to rank.
3. List everything that points at a campaign by name or label. Rules, scripts, dashboards, bid portfolios, shared budgets, experiments.
4. Find the conversion delay, which is how long until most sales have been reported. Every waiting time below means at least that long.
5. Agree what would make you stop. Ideally a number, such as total conversions a quarter below the same weeks before, after the delay.

## The moves, smallest first

### Move a theme into its own ad group
1. Create the group in the same campaign, with its ads approved and its page checked.
2. Add its keywords. Pause the same keywords in the old group on the same day, not a day earlier.
3. After a week read the search terms of both groups.
- **Expect** little change in the first days, since the campaign keeps its bidding history.
- **Undo** by enabling the old keywords and pausing the new group.

### Fold single keyword ad groups together
1. Sort the groups by page. Every set with one page is a candidate.
2. In each set choose the group with the most conversions as the home.
3. Bring over the keywords that got clicks. Leave the ones that never showed.
4. Keep the two or three best ads of the set in the home, and write a new one that covers the whole theme.
5. Pause the emptied groups. Label them with the date and the home's name.
- **Undo** by the label. Enable everything that carries it and pause the added keywords.

### Take brand out of a general campaign
1. Build the brand campaign with its own budget, taken from what brand searches cost in the last full month.
2. Enable it and check that its ads are approved.
3. Then add the brand terms as phrase negatives in the general campaigns, and to Performance Max as a brand exclusion if that was decided.
4. Tell the owner on the same day that the general campaigns will look worse from now on. They were always this good. The average hid it.
5. If the general campaign has a target, move it to what non brand searches really achieved. The old target was fed by brand sales.
- **The order matters.** Negatives first and campaign second leaves hours with no brand ads.
- **Undo** by removing the negatives and pausing the brand campaign, both at once.

### Merge two campaigns
1. Check that place, language, networks, conversion goal and bidding match. Change the smaller one first if they do not.
2. Copy its ad groups into the home. Bring negatives and campaign level assets, which are the parts most often forgotten.
3. Pause the small one and raise the home's budget by the same amount on the same day.
4. Set the home's target near the blended real cost, which is both costs added and divided by both conversions added. An average of the two averages is wrong.
- **Expect** a week or two of uneven days.
- **Undo** by enabling the paused one, taking the budget back and pausing the copied groups.

### Split one campaign in two
1. Split only for a reason in the split table, and only when each half can reach the floor.
2. Keep the bigger half where it is. It keeps the history. Move the smaller half out.
3. Start the new campaign without a target, or on the same portfolio strategy when the two may share one.
4. Add negatives if the same search could enter both.
- **Undo** by moving the half back.

### Change match types
1. Add the new match type beside the old and leave the old one on.
2. Read the search terms after a week and again after two.
3. Pause the old one only when the new one brings the same conversions at a cost you accept.
4. For broad, read the terms every few days at first and give negatives the same day.
- **Undo** by pausing the new keywords.

### Test before a big move
Use a campaign experiment when one setting is in question, such as bidding or broad match, and the campaign has the volume. Split evenly, change one thing, set the end date and the deciding number first, and leave both sides alone. With under about 30 conversions a month on each side it will rarely decide anything. Then change it plainly and compare full periods, and say that the evidence is weaker.

## A full rebuild in stages

| Stage | What happens | Go on when |
|---|---|---|
| 1 | Brand is separated and waste is stopped | Brand searches arrive in one place only |
| 2 | The strongest theme is built new with its own share of budget | It gets close to the old cost per conversion after the delay |
| 3 | The old campaign for that theme is paused | Total conversions hold for a full period |
| 4 | The next theme, the same way | The same test |
| 5 | Targets are added | Each campaign reaches the floor |

Never run old and new for the same searches at full budget for long. They split the data between them and the comparison proves nothing. Give the new one a few weeks, then choose.

**When it goes wrong.** Total conversions fall past the number agreed. Look in this order. Tracking, disapproved ads, a negative that blocks a keyword, a location or schedule setting left at its default, a target set too tight, and last the layout itself. If none explains it within a few days, go back one stage.

## The move list

| Stage | Date | What moves | Old state | New state | Approved by | Look again on | Way back |
|---|---|---|---|---|---|---|---|

## Known traps
- **A copied campaign copies its faults.** Old location options, broken templates and expired assets come along. Walk section 5 of the checks on the copy.
- **A copy brings no history.** Google Ads Help, read on 26 December 2026, says past performance and bid strategy learning are not carried over and the new campaign starts fresh.
- **New ads wait for review.** Build and submit days before the switch.
- **Uploaded sheets add and do not remove.** A keyword missing from the file stays live. Pause it in the file by name.
- **Negatives at three levels.** Ad group, campaign and shared lists do not show in one view. Export all three before moving anything.
- **Reports by name break silently.** A renamed campaign can vanish from a dashboard that filters on the old name, and the total looks like a fall in sales.
- **The old average hides in people's heads.** After brand is separated, someone will compare the new number with the old one. Put both, split the same way, in the first report.
