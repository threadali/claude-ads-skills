---
name: conversion-tracking-setup
description: Set up conversion tracking for Google Ads and Meta Ads so leads and sales are counted once and proven with a real test, covering conversion actions, enhanced conversions, consent mode, the Meta Pixel with the Conversions API and event matching, phone calls, forms and offline or CRM conversions. Use when asked to set up Google Ads conversion tracking, install the Meta Pixel or Facebook Pixel, set up the Conversions API or CAPI, track form submissions, phone calls or purchases from ads, set up enhanced conversions, import offline conversions, or prepare tracking before launching a campaign.
metadata:
  version: 1.0.0
---

# Conversion tracking setup

Ad platforms steer spend toward whatever they are told is a conversion. Tell them the wrong thing and they will find more of the wrong thing. This skill plans tracking around real outcomes and does not call the job done until a test conversion has been seen arriving.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

- This file holds the order of work, the choices and the hand over.
- `references/platform-setup.md` holds the settings for each platform, each as a line to tick with the fault and the fix.
- `references/site-recipes.md` holds how success is caught for each kind of form, checkout, booking tool and phone number, plus the snippets.

## Rules that matter

**What needs a yes first, every time.**
- Publishing in a tag manager, editing a theme or installing an app or plugin. Take a copy or note the version number before.
- A test order or a test lead. Agree who cancels it and who warns the team.
- Sending customer details to any platform, even hashed.
- Changing which conversion bidding uses in a live account.

**What is never done.**
- A conversion never fires on a button click or a form view. It fires on success.
- One outcome is never counted by two primary actions on one platform. It is the easiest fault to make here.
- Health, financial and other sensitive details are never sent as event data. That includes the name of a treatment in a page address or an event name.
- Personal data is never sent without consent, and never unhashed where the platform asks for a hash.
- Real customer details are never asked for in the chat. Use test data.
- Passwords and access tokens are never typed or pasted here. The person enters them in the platform.
- An existing tag is never deleted. Pause it, so there is a way back.
- "Installed" is never reported as "working".

**Where facts come from, in this order.** The business, for what counts as a sale or a lead. The live site, for where it happens. The tools' own help pages, for today's steps. The person's memory, marked as reported. If the developer and the site disagree about how the form works, test the form.

**Consent is a decision for the business and its adviser.** Ask which countries it serves, build what they decide and write the decision in the sheet. Do not state what a law requires as if it were settled.

## Start here, which case is it

| Case | Easiest sound route | Main risk |
|---|---|---|
| Shop on a hosted platform | The platform's own Google and Meta integrations, and nothing beside them | A theme or an old app still sends the same purchase |
| Shop on its own code | A purchase event in the data layer, a tag manager for the browser and the order webhook for the server | A reload counts again, and orders paid off site are missed |
| Lead form in a site plugin | The plugin's success event into a tag manager | The developer fires on the button |
| Form or booking tool in a frame or on another domain | The tool's own integration, its redirect after success or its webhook | The page cannot see inside the frame, and the click ID is lost |
| Phone first business | Call tracking with a minimum length | A tap on a computer counts as a call |
| Software with a trial | Sign up from the server when the account is made, then paid as a second conversion | Bidding on trials that never pay |
| Long sale through a CRM | Store the click ID with each lead and send stages back | The ID was never stored, so nothing can be matched later |
| Clinic, law firm, lender or other sensitive field | The least that works. One plain event such as Lead, no detail about the need | A page address or form field that reveals a condition |
| Tracking exists and the numbers look wrong | Stop here | Use `conversion-tracking-audit` |

## The method

### 1. Name the kind of conversion
Leads and purchases break in different ways. A lead often exists only in the browser at the moment a form succeeds, so the risk is counting clicks or page views that are not leads. A purchase has an order record in the store, so the risk is a wrong value, a double count on reload or a missing server copy.

### 2. Map every conversion moment
Walk the site as a buyer on a phone and on a computer. Do not rely on a list from memory. Write one row for each place where someone can become a customer or a lead.

| Moment | Where it happens | How success can be detected |
|---|---|---|
| Form sent | Site form, embedded form tool, popup | A success event from the form, or a thank you page only reachable after sending |
| Phone call | Tap on a number, call from the ad, number dialled by hand | Call tracking with a minimum length |
| Booking or chat | A third party tool, often on another domain | The tool's own integration or a webhook |
| Purchase | Checkout | The order confirmation with value, currency and order ID |
| Qualified or closed lead | The CRM, days later | An upload or sync back to the ad platform |

**Places a quick pass misses.** The footer form. The popup. The second language. The landing page tool on a subdomain. The quote calculator. Pay later and wallet payments. Messages through a chat app. The phone number in an image. Lead forms inside the ad platforms, which never touch the site.

### 3. Find out what the site runs
The site platform, the theme and its tracking boxes, the tag manager, the form and booking tools, the consent banner, the CRM and who can publish in each. Then look for what is there already. Search the page source for tag IDs and list each with its owner. Setting up beside an old tag is how doubles are born.

### 4. Choose one sender for each outcome

| Situation | Choose |
|---|---|
| The platform has its own integration and it passes value and ID | That one alone |
| The integration exists and misses something you need | Fix its settings first, replace it second, never run both |
| Custom site, one or two outcomes | A tag manager fed by a success event |
| Many payments finish away from the site | The server, with the browser copy matched by ID |
| Google Ads tag or analytics import | The Google Ads tag as primary, since it brings enhanced conversions and its own diagnostics. Import analytics as secondary, or not at all |
| Nobody can edit the site | A thank you page address as the trigger, marked as the weaker choice, with the page closed to direct visits |

### 5. Decide what bidding uses
1. The real outcome is primary. A sale, a customer, a sent lead.
2. Helper steps are recorded as secondary. They help to find where people stop.
3. If the real outcome is too rare to learn from, pick the closest earlier step that people only take when they mean it. Write down that it stands in, and the number at which it will be replaced.
4. Leads of clearly different worth get different values. Take them from close rate times profit, from the business's own numbers.

### 6. Set up each platform
Follow `references/platform-setup.md` for Google Ads, Meta and the others in use. In short, one action for each real outcome, one per click for leads and every for purchases, value and currency for sales, enhanced conversions on, auto tagging on, and for Meta the same event name and event ID on the browser and the server copy.

### 7. Catch success on the site
Follow `references/site-recipes.md`. Write for each row the exact trigger, in words the developer can build from. "When the form plugin reports that the message was sent" is a trigger. "On submit" is not, because it also fires when a field is empty.

### 8. Close the loop for lead businesses
Send qualified and closed leads back from the CRM with the click ID or hashed contact details, so bidding can learn which leads became customers. Start storing the click ID on day one, even when nobody will upload for months. It cannot be added to old leads.

### 9. Write the tracking sheet and check it with code
One row for each conversion on each platform, in a CSV with the columns the script names.

```
python scripts/check_plan.py tracking-sheet.csv
```

Paths are relative to this skill's folder. If `python` is not found, use `python3`. It flags two primary rows for one outcome, triggers that read like a click or a view, sales with no value, currency or ID, browser and server copies with no shared ID, wrong count settings and rows without a test. A sample with faults sits in `assets/sample-tracking-sheet.csv`. The script reads the sheet and not the site, so a clean sheet is a clean plan and no proof.

### 10. Test with a real conversion
Use the tag preview and Meta's test events view, then send one real test lead or place one test order. For each primary row run these six.

1. Leave a field empty and submit. Nothing may count.
2. Succeed once. One event, with the right value and ID.
3. Reload the thank you page. Nothing more may count.
4. Refuse consent and succeed. What happens has to be what the business decided.
5. Do it on a phone.
6. Find the same conversion in the platform the next day and in the business's own records.

Platform reports can lag by hours, so say when the check was made. If a test cannot be run safely, say plainly what stays unproven.

### 11. Hand over
Give the sheet, the open items with a name beside each, and the date from which numbers can be read. Leave a week of normal traffic before a target cost is set. Tell the person who maintains the site that any change to a form, the checkout, the consent banner or the theme needs test 2 and test 3 again.

## Questions worth asking
- **What is a lead worth to you, and which ones are junk?** Recommended, count sent forms and real calls now, and send back qualified ones later.
- **Which countries do you serve?** It decides what the banner has to do. Without an answer, plan for asking everywhere.
- **Who can publish on the site and in the tag manager?** Without a name the plan is still written, and the publishing steps stay open.
- **May I send one test lead?** Without a yes the rows stay not proven.

## Output format

**The map, the sheet and the test log are tables. The install notes are short numbered steps for the site's own tools.**

1. **Conclusion.** What will be counted, what is proven today and what is open.
2. **The conversion map.**
3. **What is there already,** with what stays, what is paused and why.
4. **The plan per platform** with exact settings.
5. **Install steps,** each naming the tool, the screen, the value to enter and who does it.
6. **The tracking sheet** with trigger, tag, platform action, value, primary or secondary, and the date it was tested and by whom.
7. **The test log.** Each result marked as seen in a test, seen in the account, reported by the person or not checked.
8. **Open items,** each with a name.

## Worked example
The tracking sheet for a made up desk shop on a hosted store platform, after the test.

| Conversion | Trigger | Tag | Platform action | Value | Used for bidding | Tested |
|---|---|---|---|---|---|---|
| Purchase | Order confirmation with an order ID | Google tag through the store's own integration | Google Ads purchase, count every | Order total and currency | Primary | 2 December 2026. Test order seen in the tag preview, in the store, and in Google Ads the next morning |
| Purchase | The same order with one event ID | Pixel and Conversions API through the store's integration | Meta Purchase | Order total and currency | Primary | 2 December 2026. One event in the test events view, shown as received from browser and server and counted once |
| Add to cart | An add to cart that succeeds | The same integrations | Google Ads add to cart and Meta AddToCart | None | Secondary | Seen in the tag preview only |
| Phone call | A call from the site of 60 seconds or more | Call tracking number | Google Ads calls from website | None | Primary once tested, secondary until then | Not checked. No test call was made |

An earlier draft of the same sheet is the sample file. The script printed these faults for it, unedited.

| Where | Fault |
|---|---|
| line 3, Purchase on Meta | Sent from browser and server with no shared ID, so it can count twice |
| line 4, Phone call on Google Ads | Primary, and the trigger reads like a click or a view: Click on the number |

The sheet says what is proven and what is not. The purchase rows were seen in a test, the add to cart row was seen only in the preview, and the phone call row is open. The answer lists that open item at the end with who will make the test call.

## Illustration
Why the moment of success has to be chosen with care. Picture an invented music app. A person can open the sign up page, create a free account, start a trial of the paid plan and later pay. Those are four moments and only the last brings money. The app could count the free account, get plenty of cheap conversions and teach bidding to find people who never pay. It would do better to record all four, let bidding use the deepest one that happens often enough, and compare the paying share each month. The app is made up to show the reasoning.

## Check before you send
- Every real outcome has one row and one primary action per platform, never two.
- The sheet went through the script and every fault is fixed or listed as open.
- Each row fires on success and not on a click or a page view.
- Browser and server copies share an event ID, and it was seen counted once.
- Old tags were looked for, and each is kept, paused or explained.
- Each row is marked as seen in a test, seen in the account, reported by the person or not checked.
- The test used made up details, and no customer data is in the answer.
- No event name, address or value reveals a health, money or other sensitive matter.
- Consent handling is stated for the countries the site serves, as the business decided it.

## What comes next

| Situation | Go next to | Take with you |
|---|---|---|
| All primary rows proven, campaign not built | `google-ads-campaign-structure` or `meta-ads-campaign-structure` | The sheet and the event names |
| Campaign ready to go live | `campaign-launch-check` | The test log |
| Counts do not match after a week | `conversion-tracking-audit` | The sheet, the test log and daily counts |
| Values for leads are missing | `ads-unit-economics` | Close rate and profit for each type of lead |
