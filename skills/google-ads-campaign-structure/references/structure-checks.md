# Google Ads structure checks

Forty eight checks for a planned or a live search structure. Each line says what to look at, what counts as a fault and what to do. For a plan, skip the lines that need history and say so. The full account audit is in `google-ads-audit`. This list goes deeper on layout alone.

Menu names are the ones in use when this list was written in December 2026. Confirm a setting in Google's help pages before calling it wrong.

## 1. Does the money fit the layout

- [ ] **1.1 The ceiling sum was done.** Budget divided by target cost per conversion. **Fault** is a plan with no such line. **Fix** by doing it first and removing campaigns until it fits.
- [ ] **1.2 Daily budgets add up.** Sum them and multiply by 30.4. **Fault** is more than a few percent over the month. **Fix** by cutting the last campaign in the intent order and not a slice off each.
- [ ] **1.3 Each campaign can buy enough.** **Fault** is one that can buy under about ten conversions a month with no reason to stand apart. **Fix** by merging it into its nearest neighbour.
- [ ] **1.4 Each ad group gets clicks.** Its likely share of budget divided by the click cost. **Fault** is under about three clicks a day. **Fix** by launching it later or folding it into a wider theme.
- [ ] **1.5 One click does not eat the day.** **Fault** is a daily budget under about five times the usual click cost, so the campaign shows for an hour. **Fix** with cheaper themes, fewer places or a larger budget.
- [ ] **1.6 No split pot for testing that cannot test.** **Fault** is 5 a day set aside for ideas that each need 300 to judge. **Fix** by testing one idea at a time with a full budget.
- [ ] **1.7 Shared budgets have a reason.** **Fault** is brand and general campaigns on one budget, so the cheap one or the hungry one decides for both. **Fix** by giving each its own.

## 2. Are the splits real

- [ ] **2.1 Each campaign names its difference.** Write the setting that differs beside each. **Fault** is an empty line. **Fix** by merging.
- [ ] **2.2 Brand sits apart.** Search the keyword list for the company name, product names only it sells, misspellings and the web address. **Fault** is any in a general campaign. **Fix** by moving them and adding the phrase negatives.
- [ ] **2.3 Brand with a general word is decided.** Example Desk Co standing desk is a brand search. **Fault** is letting it count as general success. **Fix** by treating every search with the name as brand.
- [ ] **2.4 No split by match type.** **Fault** is one campaign for exact and one for broad with the same words. **Fix** by keeping both match types in one ad group and letting bidding choose.
- [ ] **2.5 No split by device.** **Fault** is a mobile copy of each campaign. **Fix** by merging, unless the conversion itself differs, such as calls only.
- [ ] **2.6 Margins that differ do not share a target.** List each line's target cost. **Fault** is lines whose targets differ by more than about double inside one campaign. **Fix** by splitting, or by passing profit as the value and bidding on that.
- [ ] **2.7 Places are split only for a reason.** **Fault** is twenty town campaigns with one page and one price. **Fix** by one campaign with all the towns, and read the results by place.
- [ ] **2.8 Countries are not mixed.** **Fault** is several countries in one campaign with one currency on the page, or one country taking nearly all the spend. **Fix** by splitting the country that matters most first.
- [ ] **2.9 Competitor names stand alone or stay out.** **Fault** is another company's name inside a general ad group. **Fix** by moving or pausing it, and keep the name out of the ad text.
- [ ] **2.10 Goals are not mixed.** **Fault** is guide downloads and purchases feeding one campaign's bidding. **Fix** with separate goals or a value for each.

## 3. Is each ad group one theme

- [ ] **3.1 The ad test.** Read the keywords, then the ad. **Fault** is a keyword the ad does not answer. **Fix** by moving the keyword to a group with an ad that does.
- [ ] **3.2 The page test.** Open the page and look for each keyword's subject in the first screen. **Fault** is a subject that is missing or deep in the page. **Fix** with a closer page or flag a page to write.
- [ ] **3.3 The twin test.** **Fault** is two ad groups with the same page and near identical ads. **Fix** by merging into the one with more history.
- [ ] **3.4 No two groups for one meaning.** Singular and plural, word order, misspellings. **Fault** is groups that differ only by these. **Fix** by keeping one.
- [ ] **3.5 Opposite buyers are apart.** Words such as cheap and premium, or home and office. **Fault** is one ad trying to please both. **Fix** by splitting when the page and the offer differ, and by choosing one when they do not.
- [ ] **3.6 No parking lot.** **Fault** is a group called Other, General or Misc with spend. **Fix** by sorting its top searches into themes and pausing the rest.
- [ ] **3.7 Every live group has enough ads.** **Fault** is a group with no approved responsive search ad. **Fix** through `responsive-search-ads` before launch.

## 4. Do keywords and match types behave

- [ ] **4.1 No keyword lives twice.** The script lists exact copies. **Fault** is the same words and match type in two places that reach the same people. **Fix** by keeping the one with the better page.
- [ ] **4.2 Broad match has its four conditions.** Conversion bidding, real primary conversion, attached negatives, weekly reader. **Fault** is broad with any missing. **Fix** by going to phrase.
- [ ] **4.3 Single common words are not live.** **Fault** is desk or insurance in broad or phrase. **Fix** by adding the word that shows what kind and what for.
- [ ] **4.4 Learning words are out of buying groups.** **Fault** is how to and what is in a group with a price ad. **Fix** by removing them, or by giving them their own page and goal.
- [ ] **4.5 Low volume marks are understood.** **Fault** is a theme built only from keywords too rare to show. **Fix** by adding a wider phrase version of the theme.
- [ ] **4.6 Searches reach the right group.** Filter the search terms report by ad group and read the top ten of each. **Fault** is a search that belongs to a neighbour. **Fix** by adding it as exact where it belongs first, and a negative only if it keeps straying.

## 5. Are the campaign settings chosen

- [ ] **5.1 Location means presence** for a business that serves an area. **Fault** is the wider option that includes interest in the place. **Fix** in location options. Travel and moving firms may want it wide.
- [ ] **5.2 Places not served are excluded.** **Fault** is a radius that crosses a border, a river or a county the team does not visit. **Fix** by excluding them by name.
- [ ] **5.3 Display is off in search campaigns.** **Fix** by clearing the box.
- [ ] **5.4 Search partners were decided.** **Fault** is on with nobody reading it. **Fix** by leaving it off for a small launch and testing it later on its own numbers.
- [ ] **5.5 Language fits the ad and the page.** **Fault** is a campaign in one language leading to a page in another. **Fix** the page or the setting.
- [ ] **5.6 Schedule fits the goal.** **Fault** is calls bought while nobody answers. **Fix** by matching the hours for call goals and leaving forms and shops open.
- [ ] **5.7 The conversion goal is the intended one.** Open it in each campaign. **Fault** is a new campaign that took every account goal, soft ones too. **Fix** by choosing the goal.
- [ ] **5.8 Automatic assets and changes are decided.** **Fault** is on by default with nobody told. **Fix** by choosing each and writing it down.
- [ ] **5.9 Audiences are on observation** in search campaigns. **Fault** is the narrowing option chosen by accident, seen as very few impressions. **Fix** by switching it to observation.

## 6. Does bidding match today

- [ ] **6.1 No target on day one.** **Fault** is a new campaign with a target cost and no history. **Fix** by launching without one.
- [ ] **6.2 Targets sit near the truth.** **Fault** is a target more than about a fifth better than the last full month. **Fix** by setting it near the real figure and moving in steps.
- [ ] **6.3 Bid limits are affordable and not choking.** Compare with the usual click cost and with the highest affordable click. **Fault** is a limit under the first or over the second. **Fix** by setting it between them. If the first is above the second, the theme does not pay.
- [ ] **6.4 Value bidding has real values.** **Fault** is a target return on one fixed value. **Fix** the values or bid on conversions.
- [ ] **6.5 Portfolio strategies group like with like.** **Fault** is campaigns with different margins under one target. **Fix** by splitting the portfolio.

## 7. Can someone else run it

- [ ] **7.1 Names filter cleanly.** Filter for NonBrand and see that nothing is missing. **Fault** is one name in another order. **Fix** the name after checking what relies on it.
- [ ] **7.2 Links between campaigns are written down.** Which owns brand, best sellers and general. **Fault** is a rule only one person knows. **Fix** by adding it to the plan.
- [ ] **7.3 Each later step has a number.** **Fault** is "add broad match soon". **Fix** by writing the conversions a month that open it.
- [ ] **7.4 The old layout can come back.** **Fault** is old campaigns removed. **Fix** by pausing only, with an export of settings taken first.
