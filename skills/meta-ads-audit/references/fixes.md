# Meta Ads fix methods

How to make each common fix, what it does to delivery, and how to go back. Everything is a draft until someone approves it. Quickest first.

Before any fix, note the date, the old value and the last two full weeks of spend, results and cost per result for what it touches.

**Protect the learning.** Edits that restart learning go in together, once, on one day. Names and comments can be done at any time. URL parameters wait for the edit day, as explained below.

## Minutes, low risk

### Remove a wrong price or claim
1. Find every place it sits. Primary text variants, headline variants, description, overlay, voice, the page and the form.
2. Take out the one variant when the others still stand. When it is burned into the picture, switch the ad off.
3. Add the right version as a new ad and keep the old one for its history.

### Stop a leak
1. For a dead link or sold out product, switch the ad off and not the ad set, when other ads in it are fine.
2. Fix the page, load it from the ad preview, and switch the ad on.
- **Undo** by switching the ad back on.

### Add URL parameters
1. Use the dynamic fields for campaign, ad set and ad name, so nobody types them again.
2. Keep one spelling of source and medium that analytics already groups the way you want.
3. Click a preview and read the address on the page after all redirects.
- Adding parameters to a live ad can count as an edit and send it to review again. On a strong ad, wait for the next planned edit.

### Turn off one automatic change
1. Preview the ad with and without it.
2. Turn off the type that harms this ad and say which one in the log.

## Under an hour

### Match browser and server events
1. Find out what sends each side. A shop app, a tag manager, a theme file or a plugin.
2. If the shop's own integration can send both, use it alone and remove hand made copies. Most doubles come from an app and a theme both sending.
3. If both sides are custom, make one event ID at the moment of success and hand the same one to browser and server. For a purchase the order number is the natural choice.
4. Use the same event name on both, letter for letter.
5. Place one approved test order with the test events view open. Look for one event received from two places.
6. Reload the thank you page and see that nothing new counts.
7. Compare a full week with the store before anyone judges cost again.
- **Expect** fewer reported purchases and a higher cost for each. Tell the owner the day before.
- **Undo** by restoring the former integration.

### Merge ad sets that cannot learn
1. Work out what one ad set needs, which is the real cost per result times 50 a week.
2. Choose the home. Take the one with the most results and the broadest audience.
3. Bring in only the ads that did well elsewhere. Reuse the existing post where you can, so likes and comments come along.
4. Give the home the summed budget. When that is far more than it had, step it up over two or three weeks.
5. Switch the others off on the same day.
6. Leave it alone for two weeks, apart from a dead link or a rejected ad.
- **Undo** by switching the old ad sets on and the merged budget back.
- When even one ad set cannot reach the guide, choose an earlier event, or accept slow learning and judge by month. Both are honest. Pretending is not.

### Replace a tired ad without losing sales
1. Keep the old ad live.
2. Change the opening first. New first three seconds or first line, same body, same offer.
3. Add one new concept with a different reason to buy.
4. Give the new ones a fair amount of spend before a call. The rule is in `ad-creative-testing`.
5. Switch the old one off when a new one beats it on cost per result, or when it passes the most you can afford.

### Separate existing customers
1. Upload or sync the customer list once the business confirms it may.
2. Define existing and engaged people in the account settings, so reports can split them.
3. Exclude customers from prospecting where the campaign type allows it, or cap their share.
4. Expect the reported return to fall. Those sales were partly going to happen anyway. Watch the store's count of new customers.
- **Undo** by removing the exclusion.

## Longer work

### Move from a traffic objective to sales or leads
1. Build the new campaign beside the old one, with the best two or three ads.
2. Confirm the event it optimises for arrives and is counted once.
3. Move budget across over one to two weeks.
4. Warn the owner that clicks will be fewer and dearer. Results are what is being bought.
5. Switch the old campaign off when the new one holds its cost.

### Raise lead quality
1. Read the last fifty leads with the person who calls them. Mark each good, wrong fit, unreachable or fake.
2. Compare the marks by ad and by form. A bad ad promise and a too easy form look alike in the totals.
3. For fakes and unreachable leads, add the review step and one question typed by hand.
4. For wrong fit, put the price range, the area or the minimum order in the ad itself.
5. Send the good mark back to Meta as its own event, read it for a month, then decide whether to optimise for it.

### Set up a steady supply of ads
1. Agree the number of new concepts a month the team can truly make.
2. Keep one list with concept, version, date, result and what was learned.
3. Take the next idea from comments, reviews and sales calls, and not from the last winner's colours.
4. Look every two weeks at the script's own best week table.

## Needs approval in writing
- A changed optimisation event or attribution setting.
- Switching off anything that brings sales.
- Total spend going up.
- Uploading or syncing customer data.
- Declaring or removing a special ad category.
- Replying to customers in public in the brand's name.

## Fix log

| Date | Campaign, ad set or ad | Check | Old value | New value | Approved by | Look again on | Result |
|---|---|---|---|---|---|---|---|

## Quirks of Ads Manager and its exports
- **The current day and the last few days are unfinished.** Results keep arriving, so a drop at the right hand edge of a chart is often only the delay.
- **Rows do not add up to the total for reach.** The total counts each person once. Use the total from the screen.
- **The results column follows the ad set.** Mixed goals in one export put purchases and leads in one column. Export them apart or add the event columns by name.
- **Currency in the column name.** The spend column carries it, as in Amount spent (GBP). The script removes it.
- **Ads that share a name are not one ad.** Export the ad ID when names repeat. The script reads ad name within its ad set.
- **Switched off items hide.** The default view and saved filters can leave out ads that spent money in the window. Filter by had delivery.
- **Clicks (all) and link clicks differ a lot.** The first counts likes and profile taps. Use link clicks everywhere.
- **A copied ad keeps likes and comments only if you ask.** Duplicating offers a box to show existing reactions, comments and shares on new ads. Its results are counted apart from the original's, so compare the two by ad ID.
- **Changing the attribution setting changes what the results column shows.** Save an export before touching it. Meta's page, read on 26 December 2026, warns that results cannot be compared in the overview across ad sets with different attribution models, and points to its compare attribution settings feature.
- **Breakdowns shift credit.** Results by age or placement can be missing or estimated for some actions, so do not switch a pocket off on one breakdown alone.
