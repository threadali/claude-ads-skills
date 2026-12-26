# Tracing, repairs and quirks

## The trace, step by step

Agree the test first. Who cancels the order, what name marks it as a test, and that nobody ships it. Use a fresh private window with ad blockers off. Note the time at each step.

| Step | Do | Right looks like | If not |
|---|---|---|---|
| 1. Arrive | Open the landing page with a made up click ID in the address, as in the example below | The ID is still in the address when the page has settled | A redirect strips it. Check 3.5 |
| 2. Consent | Accept the banner | Waiting tags fire on this page and not on the next | Checks 7.1 and 7.2 |
| 3. Storage | Look in the browser's cookies | The platforms' click cookies hold the ID you typed | The base tag is missing or blocked. Check 2.1 |
| 4. Walk | Go to the form or checkout by clicking | The same cookies on the next domain | Check 3.6 |
| 5. Fail on purpose | Submit an empty form or leave the checkout | No conversion | Check 3.1 |
| 6. Succeed | Send the test lead or place the test order | One conversion event with ID, value and currency | Checks 2.5, 3.1 and 4.3 |
| 7. Repeat | Reload the thank you page, then go back and forward | No second conversion | Check 3.2 |
| 8. Platform | Open the platform's test view, then its report the next day | One conversion | Checks 4.1 and 5.2 |
| 9. Records | Find it in the store or CRM | One record with its source and the same value | Checks 1.1 and 6.3 |

A made up click ID proves that the ID travels. It does not prove that the platform credits the sale, because no real ad was clicked. For that, wait for the next real one and follow its ID, or read the platform's own diagnostics. Do not click your own live ad to test. It costs money and spoils the numbers.

The address for step 1 looks like this.

```
https://www.example.com/landing-page?gclid=TEST-2026-12-02-a&fbclid=TEST-2026-12-02-a&utm_source=test&utm_medium=test
```

What to type in the browser console to see what the page holds.

```js
// which tag IDs are in the page source
[...new Set(document.documentElement.innerHTML.match(/\b(GTM|AW|G)-[A-Z0-9]{6,}\b/g))]

// what the site has told the tag manager, newest last
(window.dataLayer || []).slice(-10)

// click cookies set by Google and Meta tags
document.cookie.split('; ').filter(c => /^(_gcl|_fbc|_fbp)/.test(c))
```

What to filter for in the network tab. Keep the log on, or the thank you page wipes it.

| Platform | Filter | Read |
|---|---|---|
| Google Ads | `conversion` | The label, value, currency and order ID |
| Google Analytics | `collect` | The event name |
| Meta | `facebook.com/tr` | The event name in `ev` and the event ID in `eid` |
| Microsoft Ads | `bat.bing` | The event sent |
| Pinterest | `ct.pinterest.com` | The event sent |

A server event never shows in the browser. Look for it in the platform's test view or in the sending tool's own log.

**With no browser tool,** give the person this list and ask for a screenshot at steps 1, 6, 7 and 9. Mark what they send as reported until you have read the screenshot.

## Repairs

### Two actions count one outcome
1. Prove it with the test order or with the same ID on both.
2. Keep the one that carries value and order ID.
3. Set the other to secondary, or stop one of the two senders on Meta.
4. Correct the targets that bidding uses on the same day.
5. Test again.
- **Undo** by restoring the setting and the target together.

### The thank you page counts again
1. Send the order ID with the conversion. The platform can then drop a repeat of the same order.
2. Make the page fire only when the order was just placed. Hosted shops have a first time check for this. On own code, set a flag on the order once it was sent.
3. Reload and compare.

### A form in a frame
1. Look for the tool's own integration with the ad platform or the tag manager.
2. If none exists, use its option to go to your own thank you page after a success.
3. If that is missing too, let the frame send a message to the page on success and fire on that. Check the message's origin, so that nobody else can trigger it.

### The click ID is lost
1. Find the step at which it goes, by following the address one redirect at a time.
2. Fix the redirect rule so that it passes parameters on.
3. For a second domain, use the tag's linking setting on both.
4. For a CRM, store the ID in a hidden field when the visitor arrives and keep it until the form is sent.

### Purchases with no thank you page
1. Send the purchase from the server when payment is confirmed.
2. Give it the same event ID as the browser copy.
3. Send the time of the order and not the time of the upload.

### Uploads from the CRM fail
1. Open the upload's error list.
2. Check the time format and the zone first, then whether the spreadsheet cut or changed the click ID. Long IDs and leading zeros suffer when a file is opened and saved by hand.
3. Check that the sale is inside the action's window.
4. Send ten rows, read the result, then send the rest.

## Which gap to expect when a repair goes in

| Repair | Reported count | Tell the owner |
|---|---|---|
| Double count removed | Falls | Sales did not fall. The old figure was wrong from this date |
| Missing form or payment method added | Rises | Ads did not get better. More of the sales are now seen |
| Refunds sent back | Value falls | It now matches what was kept |
| Value without tax | Value falls | Targets have to move with it |
| Consent banner wired properly | Can fall | Some visitors are no longer measured |

Put the date in the report as a line, and never draw one trend across it.

## Quirks that waste an afternoon
- **Your own ad blocker.** Many missing tags are only missing for you.
- **Preview mode hides consent faults,** because you accepted the banner days ago. Use a fresh window.
- **Reports lag.** A conversion can take hours to show. Write the time of the test and look the next day before calling it missing.
- **The day of the click.** A test after an old click lands on an earlier day in the report.
- **A test order with a full discount** may send a value of zero, and some set ups skip those.
- **Browser tag helpers show that a tag fired.** They do not show that the platform accepted it.
- **One order with three products** can be read as three purchases when a tag sits inside the product list.
- **A page that never reloads.** On one page apps the thank you view has no page load, so a page view trigger stays silent or fires at the wrong time.
- **Cached pages** can hold an old tag, or worse, somebody else's order value.
- **Two people testing at once** in the same test view. Put your initials in the made up ID.
- **Status words mislead.** A tag can read as recording because of last month's sale.
