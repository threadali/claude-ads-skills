# Retargeting lists, checks and methods

Thirty eight checks for lists that run or are about to, then how to build the common ones and how to find out what they add. Each check says what to look at, what counts as a fault and what to do.

Sizes, windows and list rules change and differ by platform. Read the current figure on the platform's help page and write the date beside it.

## 1. Exclusions

- [ ] **1.1 Customers are out of campaigns meant to win new ones.** Open the exclusions of each. **Fault** is none, or a list that is months old. **Fix** with a list that updates itself, or a date for the next upload.
- [ ] **1.2 Recent buyers are out of retargeting.** Buy one or ask who did, and see whether the ads follow. **Fault** is an ad for the thing just bought. **Fix** with an exclusion for as long as a repeat is unlikely.
- [ ] **1.3 The purchase list really fills.** Look at its size and at its last change. **Fault** is a list of 0 because its event was renamed. **Fix** the rule and test it.
- [ ] **1.4 Buyers on other channels.** Phone, shop, marketplace. **Fault** is chasing somebody who bought in the shop. **Fix** by adding them to the customer list with their permission.
- [ ] **1.5 Leads already with sales are out of the first offer.** **Fix** by moving them to their own message.
- [ ] **1.6 Lost and unfit leads are out.** **Fault** is paying to bring back people that sales refused. **Fix** with a list from the CRM.
- [ ] **1.7 Staff, agencies and applicants.** **Fix** by excluding the careers page visitors, the office's addresses where the platform allows it, and the staff list.
- [ ] **1.8 People who only came to log in or for support.** **Fault** is a software firm showing trial ads to its paying users. **Fix** with a list from the login page.
- [ ] **1.9 Bounced visitors.** **Fault** is a list full of people who left in seconds. **Fix** with a rule on time or on a second page, when the list stays large enough.

## 2. Lists

- [ ] **2.1 Each list has a size today.** **Fault** is a plan built on monthly visitors. Consent, blockers and browsers make the list smaller. **Fix** by reading the size in the platform.
- [ ] **2.2 The size is for the network it will run on.** One list can be large on one network and too small on another. **Fix** by checking each.
- [ ] **2.3 Each is over the floor.** **Fault** is five lists of 60. **Fix** by one list of 300.
- [ ] **2.4 The narrow list is excluded from the wide one.** **Fault** is cart leavers who also get the general ad. **Fix** by excluding them there.
- [ ] **2.5 The window fits the time to decide.** Take it from the days between first visit and purchase. **Fault** is 90 days for a pizza or 7 for a kitchen. **Fix** the window.
- [ ] **2.6 The rule matches the right pages.** Test with three real addresses that should count and three that should not. **Fault** is contains /cart, which also takes in /cartridges. **Fix** the rule.
- [ ] **2.7 Lists were made early.** Many only collect from the day they exist. **Fix** by creating every list you may need on the first day, unused.
- [ ] **2.8 Engagement lists are clean.** Three seconds of a video is not interest. **Fix** by using people who saw at least half.
- [ ] **2.9 Names say what is inside.** Source, action, window. **Fault** is List 4 new. **Fix** the name.

## 3. Consent and data

- [ ] **3.1 The tag waits for consent** where the law asks for it. Load the site in a clean window, refuse, and see whether the ad tags still fire. **Fault** is a tag that ignores the answer. **Fix** with the site owner before anything else.
- [ ] **3.2 The privacy notice names ad use.** **Fix** by asking the owner to update it, with their own legal advice.
- [ ] **3.3 Each contact list has a known source and permission.** **Fault** is a bought list, a scraped list or a list from a partner. **Fix** by not using it.
- [ ] **3.4 People who asked to be removed are removed** from uploaded lists as well. **Fix** with a date for each refresh.
- [ ] **3.5 No list gives away something private.** **Fault** is a list from a page about debt, illness or divorce with an ad that shows it. **Fix** by not building it, whatever the rules allow.
- [ ] **3.6 Uploads use the platform's hashed form** and the raw file is deleted from shared folders.

## 4. Message

- [ ] **4.1 The ad differs from the first one.** **Fault** is the same ad again. **Fix** by answering what stopped them.
- [ ] **4.2 It does not say we saw you.** **Fault** is still thinking about those shoes, Anna. **Fix** by speaking about the product and not the person.
- [ ] **4.3 A discount is not the first answer.** **Fault** is teaching people to leave the basket for a code. **Fix** with proof, delivery or returns first. Keep a discount for a test with an end.
- [ ] **4.4 Products shown are in stock** and at today's price. **Fix** the feed.
- [ ] **4.5 There is more than one ad.** A small list sees each one often. **Fix** with three or four that make different points.
- [ ] **4.6 The link goes to where they stopped** and the basket is still full. **Fix** the link, and ask about how long the basket is kept.

## 5. Spend and frequency

- [ ] **5.1 The budget came from the size of the list.** **Fault** is a fixed share of the total. **Fix** with the script.
- [ ] **5.2 Frequency is read for the week** and for each list. **Fault** is one average for the account. **Fix** the view.
- [ ] **5.3 Results fall as frequency climbs.** **Fix** by lowering the budget first and changing the ads second.
- [ ] **5.4 Two platforms chase the same person.** Google, Meta and an email flow may each think three a week is modest. **Fix** by adding them up and cutting the weakest.
- [ ] **5.5 It stops.** **Fault** is a list with no end. **Fix** with a window.

## 6. Honest results

- [ ] **6.1 Retargeting has its own line** in every report.
- [ ] **6.2 Sales after a view only are in their own column.** **Fix** by splitting the attribution setting.
- [ ] **6.3 Hidden retargeting is found.** Broad and automatic campaigns show ads to past visitors too. **Fix** by reading new against returning customers where the platform shows it.

## How to build the common lists

| List | Rule | Take out |
|---|---|---|
| Cart leavers | Reached the cart or checkout event | Purchase, same window |
| Form leavers | Loaded the form page | Thank you event |
| Product viewers | Viewed a product, at least two when the traffic allows | Cart leavers and buyers |
| Price page readers | Loaded the price page | Logged in users and leads |
| Video viewers | Saw at least half | Site visitors, who have a better list |
| Open leads | From the CRM, open stage | Won and lost |
| Due for a repeat | Bought as long ago as the usual gap | Bought since |
| Best customers, as a seed | Repeat or high value buyers | One time buyers at a discount |

**Test a list before spending.** Visit as a stranger, do the action, and see the size or your own membership change after the platform's delay. Then buy, and see that you leave it.

## Messages by reason for leaving

| Why they left | What the ad says | Where it comes from |
|---|---|---|
| Unsure it fits or works | A demonstration, sizes, a customer with the same need | Product questions and returns |
| Surprised by the cost | Total price, delivery terms, what it saves | Checkout drop off |
| Not sure of the seller | Guarantee, returns, reviews with a source, who is behind it | Enquiries |
| Comparing | An honest comparison, the one thing others lack | Searches for alternatives |
| Not now | A reminder near the end of the usual time to decide | Days from visit to sale |
| Needs a yes from someone | A page to forward, a one page summary | Sales calls |

## Finding out what it adds

**The size of the problem.** People on a cart list are the likeliest to buy anyway. The platform counts all of them that saw an ad.

### Pause test
1. Choose two weeks with no sale or holiday, or one region of two that move alike.
2. Write down total sales from the order book, not from the platform.
3. Stop retargeting there and change nothing else.
4. Compare total sales with the weeks before, or with the other region.
5. Divide what was saved by the sales that were lost. That is the true cost of a retargeted sale.
- **Read it with care.** With fewer than about 100 sales in each period, only a large effect will show. Say so.

### Platform holdout
Where the platform offers a lift test and the account is eligible, it keeps some people from seeing the ads and compares them. It is better evidence than a pause and usually needs more volume.

### No volume for either
Report it apart, keep it near the budget from the script, and judge it by the total of the business. Do not raise it because its own number looks good.

### A pause test worked through
Every figure here is made up, and the point is the sum.

| | Two weeks before | Two weeks paused |
|---|---|---|
| Orders in the shop, all sources | 212 | 204 |
| Retargeting spend | 876 | 0 |
| Orders the platform claimed for retargeting | 40 | 0 |

- The platform claimed 40 orders, which looks like 21.90 each.
- The shop lost 8 orders, so the money bought about 8 and not 40. That is 109.50 each.
- With counts near 200, a difference of 8 is well inside what chance produces. The honest reading is that the effect is small, and its exact size is not known.
- The decision. Keep the cart list, stop the wide one, and read total orders again after a month.

**What spoils the test.** A sale, a price change, an email to the whole list, or another campaign raised in the same weeks. Automatic campaigns that take over the same people also hide the effect, so look at their spend on returning visitors during the pause.
