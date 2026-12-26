# Quality Score, part by part

Forty checks grouped by the three parts, with the methods for each fix. Begin with the part that carries the most cost in the script's table. Each line says what to look at, what counts as a fault and what to do.

Column names are the ones in use when this list was written in December 2026. Confirm them in Google's help pages when one cannot be found.

## 1. Read the score correctly first

- [ ] **1.1 The three part columns are in the export.** **Fault** is a file with only the score. **Fix** by adding Exp. CTR, Ad relevance and Landing page exp. to the keywords report and exporting again. A score with no parts cannot be acted on.
- [ ] **1.2 No score is not a low score.** Two dashes mean too few recent exact searches. **Fix** by counting those keywords apart.
- [ ] **1.3 Weigh by cost.** **Fault** is a plan to repair forty keywords that together spent 20. **Fix** by working from the top of the cost table and stopping when the rest is small change.
- [ ] **1.4 Brand is apart.** **Fault** is an account average that looks healthy because of the company's own name. **Fix** by giving two figures.
- [ ] **1.5 The score is about the keyword and not the match type or the ad alone.** **Fault** is judging one ad by it. **Fix** by judging ads on their results.
- [ ] **1.6 Look at the history.** Add the historical columns for the start and the end of the period. **Fault** is a fix credited for a rise that had begun before it. **Fix** by writing the score on the day of the change.
- [ ] **1.7 Compare with impression share lost to rank.** **Read** a low score with little share lost as a small matter. A low score with much share lost on a keyword that sells is the best place to work.
- [ ] **1.8 Results come first.** Set cost per conversion beside each score. **Fault** is work planned on a keyword that sells well under target. **Fix** by leaving it alone and saying so.

## 2. Expected click rate

- [ ] **2.1 The headline names what was searched.** Read the keyword, then the first two headlines. **Fault** is a slogan or the company name first. **Fix** with a headline that carries the theme's words.
- [ ] **2.2 There is a reason to choose this one.** **Fault** is an ad any rival could run. **Fix** with a price, a time, a range, a guarantee or a number that is true and on the page.
- [ ] **2.3 The results page was read.** Search the keyword in the target place. **Fault** is an offer that is weaker than the three ads beside it. **Fix** the offer or lead with what the others lack. Wording cannot hide a worse deal.
- [ ] **2.4 Enough headlines, and different ones.** **Fault** is five versions of one idea. **Fix** through `responsive-search-ads`.
- [ ] **2.5 Pins do not block the best line.** **Fault** is a weak line pinned first. **Fix** by unpinning, or by pinning two or three choices to the place.
- [ ] **2.6 Assets are filled.** Sitelinks, callouts, structured snippets, images, call or location where they fit. **Fault** is none, or ones that repeat the headline. **Fix** with links to four real pages and facts the ad has no room for.
- [ ] **2.7 The searches fit.** Read the terms behind the keyword. **Fault** is a phrase or broad keyword that shows for things people do not want from you. **Fix** with negatives through `search-terms-mining`.
- [ ] **2.8 The keyword means what you think.** **Fault** is a word whose usual meaning is another product. **Fix** with a longer keyword.
- [ ] **2.9 The place and time fit.** **Fault** is an ad for same day service shown where the team does not go. **Fix** the location or the ad.
- [ ] **2.10 No tricks.** **Fault** is a headline that wins clicks from people who will not buy. **Fix** by keeping price or limits in the ad. Fewer and better clicks can beat a higher score.

## 3. Ad relevance

- [ ] **3.1 One theme for each ad group.** Read the keywords aloud. **Fault** is two that need different ads. **Fix** by splitting.
- [ ] **3.2 The theme's words are in the ad.** **Fault** is a keyword about height adjustable tables under an ad that says only electric desks. **Fix** with its own group or its own headlines.
- [ ] **3.3 Same meaning, other words.** **Fault** is splitting sofa and couch when one ad can hold both. **Fix** by adding a headline for each word.
- [ ] **3.4 The intent matches as well as the words.** **Fault** is repair searches meeting an ad for new units. **Fix** by splitting repair and buy.
- [ ] **3.5 A keyword that fits no ad is questioned.** **Fault** is keeping it because it is popular. **Fix** by pausing it once approved.
- [ ] **3.6 Automatic keyword insertion is checked.** Read what it prints for each keyword. **Fault** is broken grammar, a rival's name or a claim that is untrue. **Fix** by writing the headlines out.
- [ ] **3.7 New groups are not made one word at a time.** **Fault** is one group for each keyword to chase relevance. **Fix** by grouping on shared ad and page.
- [ ] **3.8 Low relevance on a competitor's name is expected.** The ad cannot name them freely. **Fix** nothing here. Decide whether the campaign pays.

## 4. Landing page experience

- [ ] **4.1 The page is about this search.** Look for the keyword's subject in the headline. **Fault** is a general category or the home page. **Fix** the final URL to the closest page.
- [ ] **4.2 A closer page exists.** Search the site for the theme. **Fault** is a good page nobody linked to the ads. **Fix** by changing the URL on the ads.
- [ ] **4.3 No closer page exists.** **Fix** by writing a brief for one. Until then lower the spend on the theme.
- [ ] **4.4 The page answers.** Price, options, delivery, proof, contact. **Fault** is a thin page with a picture and a button. **Fix** by adding the facts buyers ask for.
- [ ] **4.5 It loads quickly on a phone.** **Fix** the largest picture, then unused scripts.
- [ ] **4.6 It works on a phone.** **Fault** is a pop up over the content or a form that cannot be sent. **Fix** through `ad-landing-page-check`.
- [ ] **4.7 It says who is behind it.** **Fault** is no company name, address or contact. **Fix** by adding them.
- [ ] **4.8 The ad crawler can read it.** Look in robots.txt, at logins and at blocks by country or by robot. **Fault** is a page people can see and Google's ad crawler cannot. **Fix** by letting it in.
- [ ] **4.9 Redirects are few.** **Fix** by using the last address.
- [ ] **4.10 It serves several themes.** **Fault** is one page for five ad groups. **Fix** the group with the most cost first.

## 5. Is the plan worth doing

- [ ] **5.1 The cost behind each fix is stated.** **Fix** by ranking on it.
- [ ] **5.2 One fix for one part.** **Fault** is a new ad, a new page and new keywords on one day. **Fix** by doing them in turn, unless the ad group is clearly broken in all three.
- [ ] **5.3 The effect is stated in results.** **Fault** is raise the score from 4 to 7 as the goal. **Fix** with the click rate, the conversion rate or the cost per conversion expected to move.
- [ ] **5.4 There is a date and a way back.**

## Fix methods

### Move a keyword to its own ad group
1. Write its ad and choose its page first.
2. Create the group in the same campaign and wait until the ad is approved.
3. Add the keyword there and pause it in the old group on the same day.
4. Read both groups' search terms after a week.
- **Expect** the new place to show no score at first, or an unstable one.
- **Undo** by enabling the old keyword and pausing the new group.

### Write the ad for one weak theme
1. List the five searches with the most cost in the ad group.
2. Write one headline that answers each, in the searcher's words.
3. Add three facts from the page that rivals do not show.
4. Add it as a new responsive search ad beside the old one. Do not edit the old one, so its history can be read.
5. Pause the weaker one when each has had enough clicks for a verdict.
- **Undo** by enabling the old ad.

### Point a theme at a better page
1. Load the page on a phone and check the conversion counts there.
2. Change the final URL on the ads of that group. Check sitelinks and keyword level URLs, which win over the ad's.
3. Compare the conversion rate for full weeks before and after.
- **Undo** with the old URL, which was written down first.

### Fill the assets
1. Choose four pages a buyer would really want next. Not Home and Contact.
2. Write callouts that are facts, such as delivery time or warranty.
3. Attach at campaign or ad group level when they fit only that theme, since account level ones show everywhere.
- **Undo** by removing the asset from that level.

## Reading combinations

| Click rate | Relevance | Page | Usually means | Start with |
|---|---|---|---|---|
| Low | Low | Fine | The keyword sits in the wrong ad group | Move it |
| Low | Fine | Fine | The ad fits and does not win | The offer and the first headline |
| Fine | Low | Fine | People click although the words differ | Add the theme's words. Low urgency |
| Fine | Fine | Low | A good ad to a poor page | The page |
| Low | Low | Low | The business may not serve this search | Ask whether to keep it at all |
| Fine | Fine | Fine | Nothing to do here | Bids, budget or the offer |

## Things often said about the score that lead to bad work
- **Pausing low keywords lifts the account.** It lifts an average nobody is charged by. Pause for waste and not for the score.
- **A 10 is the goal.** A 6 that sells beats a 10 that does not.
- **Bidding more raises it.** Position is allowed for in the click rate part. Bid for results.
- **A new account starts clean.** The page, the ads and the offer come along to the new one.
- **The ad strength label is part of it.** That label rates variety inside one ad and is a different thing.

## Three fixes written out
The desk shop from the example in `SKILL.md` is made up, and so are its facts. The point is the shape of a draft that someone can approve.

### Ad relevance, height adjustable table
- **Found.** The keyword `height adjustable table` spent 91.00 with no sale. Its ad opens with "Electric Standing Desks". The word table is nowhere in it.
- **First question.** Do people who say table want a desk? The search terms behind it decide. Dining and medical tables mean the wrong buyer, and the draft becomes a negative instead.
- **Draft, if they want a desk.** A headline that says "Height Adjustable Tables For Work", and one with a true fact such as the height range from the product page. Same page, if it uses the word table somewhere a visitor sees.
- **Expect** a better click rate on that keyword. Judge it by sales after about 100 more clicks.
- **Undo** by pausing the new ad.

### Expected click rate, adjustable desk
- **Found.** The ad beside it on the results page gives a price and a delivery time. This one says "Quality You Can Trust".
- **Draft.** Replace the slogan with the from price, the delivery time and the warranty, each copied from the page.
- **Expect** more clicks from the same impressions, and perhaps a few less serious ones, so watch the conversion rate as well.
- **Undo** by enabling the old ad, which stayed in the group.

### Landing page experience, frames
- **Found.** Three frame keywords spent 144.70 and land on the desk category, where the first frame is nineteen products down.
- **Draft.** Final URL to the frame page for every ad in the group. No other change.
- **Expect** a better conversion rate within a few weeks of clicks. The page part may follow later.
- **Undo** with the former URL, noted in the draft.

## A brief for a page that does not exist yet

| Part | Write down |
|---|---|
| Theme | The keywords it serves and their cost last month |
| Visitor | What they want and what they already know |
| Headline | The theme in the searcher's words |
| Facts | Price or how it is worked out, options, delivery, warranty, who makes it |
| Doubts | The three questions asked most, with answers |
| Action | One, and what happens after it |
| Proof | What the owner can supply |
| Count | The conversion to be recorded and how it will be tested |

## A log that makes the next look easy

| Date | Ad group or keyword | Part | Old value | New value | Score and cost per conversion that day | Look again on | Result |
|---|---|---|---|---|---|---|---|

Write the score down on the day, since the plain columns show only today's. When a fix lifted the score and not the sales, say so in the result column. That row stops the same work being done twice.
