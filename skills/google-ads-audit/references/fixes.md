# Google Ads fix methods

How to make each common fix, what it does to the account, and how to go back. Everything here is written up as a draft and waits for approval. Fixes run from the quickest to the slowest.

Before any fix, write down the date, the exact old value and the last full period's cost, conversions and value for the campaigns it touches. Without that line there is no way back and no way to tell whether it helped.

**How many at once.** Settings that only stop waste can go in together. Changes that move bidding go one per campaign at a time, with a full conversion delay between them, or nobody can say which one worked.

## Minutes, low risk

### Stop spend on a dead page
1. Pause the ads and sitelinks that point to it. Leave the ad group on when other ads in it are fine.
2. Send the site owner the exact URL and what it showed.
3. When it is fixed, load the URL from the live ad and not from memory, then enable.
- **Undo** by enabling the same ads.

### Change location targeting to presence
1. Open the campaign settings, then locations, then location options.
2. Choose the option for people in or regularly in the places listed.
3. Do the same for each campaign that serves an area. New campaigns do not inherit it.
4. Read the user location report for the same dates first and save it. It shows how much went outside, which is the real size of the fault.
- **Expect** fewer impressions and clicks. That is the point, so say it in advance.
- **Undo** by choosing the former option.

### Turn the Display Network off in a search campaign
1. Segment the campaign by network and save the numbers.
2. Clear the Display box in the campaign's network settings.
3. If display really earned its cost, plan it as its own campaign with its own ads.
- **Undo** by ticking the box.

### Attach a negative list
1. Run the list against converting terms first with the script in `search-terms-mining`.
2. Attach it at the campaigns that need it and leave brand out unless a line is meant for brand.
3. Write the list's name and the date in the fix log.
- **Undo** by detaching. The list itself stays.

### Switch off automatic changes
1. Take a screenshot of what is on, because this is the only record of the old state.
2. Turn off every type nobody chose. Types that only remove exact duplicates are a judgement call.
3. Read the change history for edits made by that feature in the window, and list the ones that added keywords or changed bids.
- **Undo** from the screenshot.

### Remove an expired offer
1. Search every ad, asset and image for the offer's words.
2. Pause the line or asset. Replace it in the same sitting when it leaves the ad with too few headlines.
3. Look at the landing page too. The banner is often still there.

## Under an hour

### Set a duplicate conversion action to secondary
1. Prove the double. Place one approved test order, or compare the two actions day by day for two weeks.
2. Choose the one to keep. Prefer the one that carries the right value, an order ID and enhanced conversions.
3. Set the other to secondary. Do not remove it, because its history explains old reports.
4. Check the goals inside each campaign, since a campaign can still point at the old action.
5. If a target is set, plan it with the correction. When every sale was counted twice, a target cost of 25 was really 50. Leave the old target in place and bidding will try to buy real sales at half the price and stop spending.
6. Tell whoever reads the reports the date and that the drop is a correction.
- **Expect** reported conversions to fall and results to wobble while bidding relearns. Often that takes a week or two, and longer when conversions arrive late.
- **Undo** by setting it back to primary and restoring the old target on the same day.

### Separate brand from the rest
1. Write the brand list. Company name, misspellings, web address, product names only you sell, and the name with words such as login or reviews.
2. Build one campaign for it with its own budget. Start from what brand searches really spent.
3. Add the same terms as negatives in the general search campaigns, in phrase form.
4. Decide on Performance Max on its own. An exclusion there changes its reported return more than anything else.
5. Check after three days that brand searches moved and did not vanish.
- **Undo** by enabling the old brand keywords and removing the negatives. Do both, or neither works.

### Move budget from a loser to a winner
1. Confirm the winner loses impressions to budget and not to rank.
2. Confirm it is not a brand campaign.
3. Move a step of about a fifth of the winner's budget. It is a cautious starting value and not a Google limit, so change it when the account's own history says otherwise.
4. Hold it for a full week plus the conversion delay. Read the cost of the extra conversions and not only the new average.
- **Undo** by moving the same amount back.

### Repair a tracking template
1. Copy the template from every level into the log.
2. Load a real final URL with everything added and look for an error, a lost page or a missing click ID.
3. Remove the broken one from the lowest level first.
4. Use the test button in the URL options before saving.
- **Undo** by pasting the old template back.

## Longer work

### Merge campaigns that are too small to learn
1. List pairs with the same goal, place, language and landing pages.
2. Choose the one with more history as the home.
3. Move ad groups across, bring the negatives and the assets, and pause the old copy.
4. Give the home the two budgets added together and a target near the blended real result.
5. Move one pair, wait a full conversion delay, then the next.
- **Undo** by enabling the paused copy and pausing the moved ad groups.

### Bring lead quality back
1. Agree with sales on one stage that means a real opportunity, with a definition both sides accept.
2. Make sure the click ID or the contact details needed for matching are stored with each lead. This is the step that is missing most often.
3. Send the stage back on a schedule, daily if possible.
4. Leave it secondary until it has run for a full sales delay and the counts match the CRM.
5. Then choose. Make it primary when volume allows. Otherwise give the stages different values and bid on value.
- **Undo** by setting it to secondary.

### Tame an account that is changed every day
1. Print the change history by user and by day beside cost and conversions.
2. Show the owner two or three changes that were reversed within a week.
3. Agree one change day, one person and a line in a log for each change.
4. Leave the emergency list open, which is a dead page, a runaway budget and a disapproved ad.

## Needs approval in writing
- A change of primary conversion.
- A change of bid strategy, or of a target by more than about a fifth.
- Pausing a campaign that brings sales.
- Raising the total monthly spend.
- Anything on brand terms when the owner cares about seeing the name.
- Removing a person's access.

## Fix log
One row per change.

| Date | Campaign | Check | Old value | New value | Approved by | Look again on | Result |
|---|---|---|---|---|---|---|---|

## Quirks of exports and reports
- **Title rows and total rows.** Reports downloaded from the interface can carry a title and dates above the header and totals below. The script skips them. A spreadsheet formula does not, and a total row doubles a sum.
- **Tabs in a file called csv.** Some exports are separated by tabs and saved in a different text encoding. If a file opens as one column of odd characters, that is why. The script reads both.
- **Two number formats.** An account in another language can export 1.234,50 where another writes 1,234.50. Set the export language to English or check one known figure after import.
- **Dashes instead of numbers.** A lost impression share can read as "< 10%" or "> 90%". Treat it as a limit and never as the figure itself.
- **Hidden rows by filter.** The interface remembers filters and often hides paused or removed items. Read the filter bar before every download, and look at removed campaigns when the total does not match the bill.
- **Conversions by click day.** Standard columns credit a sale to the day of the click, so last week's figure keeps growing. Columns by conversion time exist for comparing with the order book.
- **Totals that do not match the search terms.** The search terms report leaves out searches made by very few people. The gap is normal and has to be stated.
- **Segmented rows.** A report segmented by device, network or day repeats the campaign name. Sum before you compare and do not average the percentages.
- **Quality Score has no history unless you ask for it.** Add the historical columns, or save the export each month.
- **Change history does not go back for ever.** Export it early in an account takeover.
