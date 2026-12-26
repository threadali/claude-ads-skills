# Microsoft Ads import and account checks

Forty six checks for an import and for an account that already runs, then the import step by step, how to scale budgets, the test for profile targeting and how to read the two platforms side by side.

Screens, names and what an import carries change. Each check names the job of a setting. Look in Microsoft's help pages before calling a setting wrong, and write the day you looked.

## 1. Before the import

- [ ] **1.1 Google Search pays.** Cost per order under the target for the last full month, brand taken out. **Fault** is copying a campaign that loses money. **Fix** Google first.
- [ ] **1.2 There is somebody to reach.** Read the share of organic search visits from Bing and its partners in analytics, and what those visitors do. **Fault** is nearly none. **Fix** by waiting, or by a very small test.
- [ ] **1.3 The master is chosen.** Google leads and Microsoft follows, or each is run by hand. **Fault** is both. **Fix** by writing one sentence in the plan.
- [ ] **1.4 A list of what comes over exists.** **Fault** is all. **Fix** by naming the campaigns that meet their target.
- [ ] **1.5 Account basics are right.** Time zone, currency, billing and the name of the business. **Fault** is a currency that differs from the Google account. **Fix** before the first import.
- [ ] **1.6 The old state is exported,** when the account is not new.

## 2. Money after the import

- [ ] **2.1 Daily budgets were scaled.** **Fault** is Google's figures. **Fix** with the sum below.
- [ ] **2.2 Shared budgets still make sense.** **Fault** is a small campaign tied to a hungry one.
- [ ] **2.3 Targets from Google were removed.** **Fault** is a target cost with no conversion here yet. **Fix** by starting without one.
- [ ] **2.4 The bid method exists here** and is the one you meant. **Fault** is a strategy swapped for another on import. **Fix** by reading it in each campaign.
- [ ] **2.5 Bid limits are in the right currency** and under the highest affordable click.
- [ ] **2.6 Bid adjustments were read.** Device, place, hour, audience. **Fault** is a cut for desktop that made sense on Google. **Fix** by setting them to none until this account has its own data.

## 3. Reach after the import

- [ ] **3.1 Places are the same places.** Open the map. **Fault** is a radius lost or a town not found. **Fix** by hand.
- [ ] **3.2 It targets people in the place** and not people interested in it, unless wanted.
- [ ] **3.3 Excluded places came along.**
- [ ] **3.4 Language is right.**
- [ ] **3.5 The network of search partners was chosen.** **Fault** is on with nobody reading it. **Fix** by looking at it as its own line in the report, then excluding poor sites or switching it off.
- [ ] **3.6 The audience network was chosen.** **Fault** is spend outside search in a search campaign. **Fix** with the narrowest option offered under ad distribution on the ad group, then with site exclusions read from the report by website address. Microsoft took away the bid adjustment for this network in 2023, and a full switch off may not be offered. Read its current page before promising one.
- [ ] **3.7 The schedule uses the right clock.** Microsoft runs an ad schedule on the searcher's own time. **Fault** is hours that moved. **Fix** by comparing one campaign with the Google one.

## 4. Keywords and negatives

- [ ] **4.1 Counts match.** Campaigns, ad groups, keywords, ads and negatives in both. **Fault** is fewer here. **Fix** by reading the import's report of what was skipped.
- [ ] **4.2 Match types are as planned.** **Fault** is a phrase keyword that arrived as broad.
- [ ] **4.3 Shared negative lists arrived and are attached** to each campaign. **Fault** is a list in the library with nothing linked.
- [ ] **4.4 Negatives work as you expect here.** Microsoft has phrase and exact negatives only. A broad negative from Google is treated as a phrase, so two words in another order get through. Read in Microsoft's documentation on 26 December 2026. **Fix** by adding the other order as its own line, then reading the search terms after a week.
- [ ] **4.5 Brand sits apart** here too, with its terms as negatives elsewhere.
- [ ] **4.6 Its own search terms are read** every week at first. **Fault** is relying on the list from Google, since the words can differ. **Fix** through `search-terms-mining`.
- [ ] **4.7 Keywords with too few searches** were left out. **Fault** is hundreds of lines that never show. **Fix** by wider phrase versions.

## 5. Ads and assets

- [ ] **5.1 Each ad is approved.** **Fault** is refused under Microsoft's own rules although Google took it. **Fix** through `ad-policy-disapprovals`.
- [ ] **5.2 Texts are whole.** Read them in the preview. **Fault** is a cut line, a lost sign or an inserted keyword that shows its code.
- [ ] **5.3 No ad names the other platform** or an offer meant for it alone.
- [ ] **5.4 Assets came over** and lead to live pages. **Fault** is none, or last year's.
- [ ] **5.5 Phone numbers and call tracking are its own,** or calls from here are booked under Google.
- [ ] **5.6 Pictures fit** where picture ads run.

## 6. Tracking

- [ ] **6.1 The UET tag is on every page,** the thank you page included. Look for requests to `bat.bing` in the browser's network tab.
- [ ] **6.2 A conversion goal exists for each real outcome,** with value where there are sales.
- [ ] **6.3 The goal has recorded a test** that is also in the business's records. **Fault** is a goal that says no recent activity.
- [ ] **6.4 Google's tag was not counted on.** Goals come across by default. An imported goal with no UET tag behind it records nothing.
- [ ] **6.5 Consent is handled** where the law asks. **Fault** is a tag that ignores refusal, or conversions that vanish because no signal is sent.
- [ ] **6.6 Auto tagging is on,** so that the click identifier is added.
- [ ] **6.7 No tag still says google.** Read the final address, the tracking template and the suffix at each level. **Fault** is source google on Microsoft clicks, which gives its sales to Google in analytics.
- [ ] **6.8 One sale counts once.** **Fault** is a goal on the thank you page that counts each reload. **Fix** the count setting or send the order number.
- [ ] **6.9 Soft goals do not steer bidding.** Time on site and pages seen are out of the goals used for bids.

## 7. Running it

- [ ] **7.1 The import schedule is off or understood.** **Fault** is a cut you made here that is back tomorrow.
- [ ] **7.2 Automatic recommendations were read** and each one accepted was chosen.
- [ ] **7.3 Automated campaign types were read line by line** before being switched on.
- [ ] **7.4 The report by publisher site is read monthly.** **Fault** is one unknown site with much spend and no orders. **Fix** with an exclusion.
- [ ] **7.5 It has its own row** in reports and is never added to Google's figures.

## The import, step by step

1. Export the campaign list from Google with cost, conversions and status for the last full month.
2. Mark what comes over. Meets its target, runs now, has its own page.
3. Create the tag and the goals first, then test them. An import without tracking buys clicks you cannot judge.
4. Import with everything paused. The option to pause new campaigns exists and was off by default in December 2026, so tick it. Look also at the options for budgets, bids and replaced text in addresses.
5. Choose once and not on a schedule for the first import.
6. Save the import's own report. It lists what was skipped or changed.
7. Export both accounts with the same columns and compare them. `campaign-launch-check` has a script that lists each difference between two files. Google's export is the plan and Microsoft's is the build.
8. Walk parts 2 to 6 above and correct.
9. Switch on brand and the best general campaign. Leave the rest for two weeks.

## Scale a budget

Nobody can know the volume before the start. Use a share that you can defend.

```
first daily budget = Google's daily budget x (Bing organic visits / Google organic visits) x 1.5
```

Both visit counts come from the site's analytics for the same dates. The half on top leaves room, since a budget that is not spent costs nothing. This is a starting rule of this skill and not Microsoft's. If the result buys fewer than about five clicks a day, run one campaign only.

After two weeks read impressions lost to budget. Raise while the cost per order is under target. When the budget is no longer spent, the market has been reached. That is normal here and no fault.

## Test the profile adjustments

1. Pick one trait that your buyers share. An industry, a function or a company.
2. Add it to a search campaign so that it only observes, with no change to the bid.
3. Wait until the trait has enough clicks to have brought about five conversions at the usual rate.
4. If its cost per conversion is clearly lower, raise the bid for it by a tenth to a fifth.
5. Look again after a month. Remove it if the difference went away.

It is offered in some markets only. If it is not in your account, look at Microsoft's help page for your country and do not promise it.

## Read the two side by side

| Compare | Fair | Not fair |
|---|---|---|
| Cost per order | General searches here against general searches there | Everything here, with much brand in it |
| Orders | From the shop, by the source of the click | Each platform's own count, added up |
| Search terms | The same theme in both | One week here against a year there |
| Growth | Total orders in the shop before and after | Orders that moved from one to the other |

People who would have found you anyway may now click an ad here. Watch total orders and organic visits from Bing during the first month. If ads rise and organic falls by as much, little was added.
