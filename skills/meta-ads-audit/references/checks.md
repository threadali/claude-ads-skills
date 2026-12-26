# Meta Ads audit checks

Fifty seven checks in six areas, in the order that explains the most. Each line says what to look at, what counts as a fault and what to do. Longer methods are in `references/fixes.md`.

Names and screens move often. The names here are the ones in use when this list was written in December 2026. Confirm a setting in Meta's own help pages before telling anyone it is wrong.

## 1. Signal

- [ ] **1.1 Browser and server both send the main event.** Open the event in Events Manager and read where it is received from. **Fault** is browser only, server only, or a server feed that stopped on some date. **Fix** by adding the missing side through the shop platform's own integration first.
- [ ] **1.2 The two copies are matched.** Both copies need the same event name and the same event ID. **Fault** is no ID, an ID made separately on each side, or a purchase count near twice the store's. **Fix** by making the ID once, for a purchase from the order number, and sending it on both.
- [ ] **1.3 Customer details are as complete as consent allows.** Read the match quality panel for the main event and which details arrive. **Fault** is a shop that has an email for each buyer and sends none, or details sent without permission. **Fix** by sending the hashed email and phone the buyer agreed to share. Treat the quality score as a pointer and not a goal.
- [ ] **1.4 Value and currency are right.** Compare ten purchases with the store. **Fault** is no value, one fixed value, a wrong currency, or tax and delivery counted on one side only. **Fix** the source of the value and write down what it includes.
- [ ] **1.5 The right pixel is in the right place.** **Fault** is an ad account attached to another pixel, two pixels on the site, or a domain the business has not verified. **Fix** by listing every pixel ID found on the site and removing the strays after asking who owns them.
- [ ] **1.6 Counts were compared with the business's own records.** Same dates, same time zone, attribution setting written beside the number. **Fault** is a gap nobody can explain or one that changed suddenly. **Fix** through `conversion-tracking-audit`.
- [ ] **1.7 Links carry parameters.** Open the URL of five live ads. **Fault** is no campaign and ad name in the link, or a hand typed name from an old campaign. **Fix** with one template that fills the names in by itself.
- [ ] **1.8 Lead quality comes back.** **Fault** is a lead business that optimises for raw leads while the CRM knows which were real. **Fix** by sending back one later stage and reading it before bidding on it.
- [ ] **1.9 Diagnostics were read.** **Fault** is an open warning on the main event, such as a missing value or an event from an unknown domain. **Fix** the warning, then see that it clears.
- [ ] **1.10 The catalogue matches the events.** For shops, compare the product ID in an event with the ID in the catalogue. **Fault** is a low match, which leaves catalogue ads showing the wrong things. **Fix** by using one ID everywhere, including for variants.
- [ ] **1.11 The event fires on success.** **Fault** is a Lead sent on a button click or a Purchase sent again when the thank you page is reloaded. **Fix** the trigger. Prove it by reloading the page with the test events view open.

## 2. Structure

- [ ] **2.1 The objective matches the goal.** **Fault** is sales or leads being bought with a traffic, reach or engagement objective. **Fix** by building the right campaign beside the old one and moving the budget across. The objective of a live campaign cannot be swapped like a setting.
- [ ] **2.2 The optimisation event is the deepest one that happens often enough.** **Fault** is purchase with one or two a week, or landing page views while purchases are plentiful. **Fix** by moving one step up or down the path and reading final sales, not the cheaper event.
- [ ] **2.3 Each ad set has the budget to learn.** Multiply the real cost per result by 50, which is Meta's published weekly guide for the learning phase, and set the ad set's weekly budget beside it. **Fault** is a budget far under it. **Fix** by merging ad sets first, choosing an earlier event second and raising budget last.
- [ ] **2.4 Learning limited has an answer.** **Fault** is ad sets marked learning limited for weeks that nobody merged. **Fix** by merging, or write why one stays, such as a separate country with its own page.
- [ ] **2.5 Ad sets do not chase the same people.** Compare audiences pair by pair. **Fault** is several interest groups that all describe the same buyer, or a broad ad set beside narrow ones with the same ads. **Fix** by keeping the one with the most results.
- [ ] **2.6 Tests have their own place.** **Fault** is new ads dropped into the ad set that carries sales, where they get no spend or upset what works. **Fix** with a small test campaign with its own budget, or a written rule for how a new ad enters.
- [ ] **2.7 Attribution settings match.** **Fault** is ad sets compared with different settings, or a setting changed in the review window. **Fix** by setting them alike from now on and by comparing old results with matching columns.
- [ ] **2.8 Names follow one pattern.** **Fault** is "New Sales Ad Set copy 3". **Fix** with goal, audience and date for ad sets, and concept, format and version for ads. The second is what makes a creative report possible.
- [ ] **2.9 The budget sits at the right level.** With campaign budget, read how it was spread. **Fault** is one ad set taking nearly all of it while another that matters gets nothing, or a set of strict minimums that undoes the point. **Fix** by giving the part that must run its own campaign.
- [ ] **2.10 Few enough ads for the budget.** **Fault** is twenty ads in one ad set that spends 30 a day, so most were never shown. **Fix** by keeping about three to six clearly different ones live, more only when each can get a fair amount of spend.

## 3. Audience

- [ ] **3.1 Prospecting is broad enough.** **Fault** is stacked interests, narrow ages or tiny areas with no business reason. **Fix** by keeping only real limits, which are country, legal age, language and delivery area.
- [ ] **3.2 Existing customers are handled.** Use the breakdown by new, engaged and existing people if the segments are defined. **Fault** is no definition, or a large share of prospecting spend on people who already bought. **Fix** by defining the segments, then excluding or capping where the campaign type allows it.
- [ ] **3.3 Customer lists are fresh.** Read the date each list was last updated and its match rate. **Fault** is a list uploaded once, long ago. **Fix** with a scheduled sync, once the business confirms it may use the data.
- [ ] **3.4 Retargeting fits the size of the warm audience.** Read its frequency apart. **Fault** is a small list seeing the same ad again and again, or retargeting taking a third of a small budget. **Fix** by lowering the budget until frequency is bearable or by adding new messages. Size it in `retargeting-audiences`.
- [ ] **3.5 Placements are open.** **Fault** is placements removed on a hunch, or ones kept that spend with nothing to show over a fair period. **Fix** by opening them, and exclude only on the account's own results for the final conversion.
- [ ] **3.6 The location setting is right.** **Fault** is a wrong radius, a missing exclusion of a place not served, or two countries in one ad set with one eating the budget. **Fix** the area. Split countries when prices, language or delivery differ.
- [ ] **3.7 Catalogue audiences exclude buyers.** **Fault** is people being chased with the thing they bought yesterday. **Fix** by excluding recent purchasers for as long as the product usually lasts.
- [ ] **3.8 Lookalikes come from good people.** **Fault** is a lookalike built from all leads or all visitors when a list of real customers exists. **Fix** by using the best customers as the source, and compare it with broad on cost per final sale.

## 4. Creative

Judge these from the ads themselves. A file name does not count as having looked.

- [ ] **4.1 Several truly different concepts are live.** Use the five answers for each ad. **Fault** is one promise in many colours. **Fix** by briefing a different reason to buy, a different buyer or a different kind of proof.
- [ ] **4.2 Formats are mixed.** **Fault** is only still images, or wide video shown in a tall space with bars above and below. **Fix** by adding vertical video and one still for each concept that works.
- [ ] **4.3 Spend does not rest on one or two ageing ads.** Use the script's spread table. **Fault** is one ad with more than about half the spend and no successor in test. **Fix** by starting two new concepts now, while the old one still pays.
- [ ] **4.4 Top ads were compared with their own best week.** Use the script. **Fault** is a click rate down by a quarter or more and a dearer result, on enough results. **Fix** by replacing the opening first, because it is the cheapest part to change, and the concept second.
- [ ] **4.5 New concepts launched in the last 30 days.** Read the created date. **Fault** is none. **Fix** with a monthly number the team can really make.
- [ ] **4.6 Claims hold and rules are kept.** Read every text variant, headline, overlay and spoken line. **Fault** is a result nobody can prove, words that tell the reader what they are, such as "struggling with debt?", an undeclared special category or a before and after picture that Meta's health and wellness page does not allow. **Fix** the words today through `ad-policy-disapprovals`.
- [ ] **4.7 The message lands without sound.** Watch the first three seconds muted at phone size. **Fault** is a logo opening, no caption, or text too small to read. **Fix** with the promise on screen from the first frame and captions throughout.
- [ ] **4.8 Offers and dates are current.** Read every variant for prices, seasons and end dates. **Fault** is one ended offer among the variants. **Fix** by removing that variant.
- [ ] **4.9 The safe areas are clear.** Preview in Reels and Stories. **Fault** is a price, face or button text under the account name or the call to action. **Fix** by keeping the important parts in the middle of the frame.
- [ ] **4.10 The automatic changes are wanted.** Open the enhancements for the top ads and preview each. **Fault** is cropped products, odd music, altered colours where colour matters, or text the brand would not say. **Fix** by switching off the type that does harm and keeping the rest.
- [ ] **4.11 Comments were read.** **Fault** is complaints, spam or an unanswered question about price under a top ad. **Fix** by answering, hiding spam and passing repeated questions to whoever writes the next ad.

## 5. Delivery and spend

- [ ] **5.1 Edits are small and spaced out.** Count edits per ad set in the activity history. **Fault** is a change every few days or a budget doubled overnight. **Fix** by agreeing one edit day and steps of about a fifth. That step is a starting value to adjust. Meta's own pages say that the larger the change, the likelier learning restarts, and one of them suggests no more than 20% a day.
- [ ] **5.2 Trends were read over weeks.** **Fault** is a decision based on one week against the last. **Fix** by using the script's weekly table over six to eight weeks.
- [ ] **5.3 Reach still grows when spend grows.** **Fault** is spend up and reach level or falling, with the cost per 1,000 people reached rising. **Fix** with a wider audience or a message for different people. More budget makes it worse.
- [ ] **5.4 Cost and bid limits are not choking delivery.** Compare the limit with the real cost per result. **Fault** is an ad set that spends a small part of its budget because the limit is a wish. **Fix** by raising it near the real cost or removing it.
- [ ] **5.5 No pocket spends for nothing.** Read breakdowns by placement, age, device and country on the final conversion. **Fault** is a pocket with several times the target cost in spend and no result. **Fix** by asking why first. The system may use a cheap pocket to reach people who buy elsewhere, so change one and read the total.
- [ ] **5.6 The budget is really spent.** **Fault** is delivery well under budget. **Fix** by looking for a limit, a tiny audience, a rejected ad or an account spending limit, in that order.
- [ ] **5.7 Short campaigns ran evenly.** **Fault** is an event or sale whose budget was gone early or left over. **Fix** by planning spend by days left, using `ads-budget-pacing`.
- [ ] **5.8 The account is in good standing.** Read account quality and billing. **Fault** is an open restriction, an unpaid bill or repeated rejections. **Fix** by clearing the cause before scaling. One person with access and no backup is a fault too.
- [ ] **5.9 The mix of campaigns adds up.** Add spend by purpose, which is new people, warm people and customers. **Fault** is a split nobody chose, or a return that rests on warm people. **Fix** by reporting the three apart.

## 6. After the click

- [ ] **6.1 The page keeps the promise and works on a phone.** Tap through from the live ad inside the app. **Fault** is a page about something else, a cookie banner that hides the button, a login wall or a video that blocks the text. **Fix** through `ad-landing-page-check`.
- [ ] **6.2 Forms keep junk out.** **Fault** is a form with only filled in contact details and no question that takes thought. **Fix** by adding one or two questions a real buyer can answer easily and turning on the review step. Expect fewer leads and count the good ones.
- [ ] **6.3 Leads are answered fast.** Ask for the time each of the last twenty leads arrived and was first contacted. **Fault** is hours, or leads that wait in a download list. **Fix** by connecting the form to the CRM or phone and sending an instant message that says who will call.
- [ ] **6.4 The way in works.** For messages, calls and bookings, ask before testing one. **Fault** is an unwatched inbox or ads for calls running while nobody answers. **Fix** the route or the hours.
- [ ] **6.5 The form says what happens next.** **Fault** is a thank you screen with no time, no name and no link, or a dead privacy link. **Fix** the text and the links.
- [ ] **6.6 The offer is the same all the way.** Follow price, discount and delivery promise from ad to page to checkout. **Fault** is any that changes on the way. **Fix** the wrong one after asking which is right.
- [ ] **6.7 Loss after the click was measured.** Compare link clicks with landing page views. **Fault** is a large gap, which means slow loading, a redirect or accidental taps. **Fix** the page speed first, then look at the placement that makes the gap.
- [ ] **6.8 The post purchase side is healthy.** For shops, compare the refund and cancel rate of Meta orders with the rest. **Fault** is a higher one, which means the ad promises what the product does not do. **Fix** the promise.
