# Settings for each platform

Tick each line when it was seen on the screen. Names are the ones in use in December 2026 and move often, so read the platform's own help page for today's steps before writing instructions for someone.

## Before any platform
- [ ] **The business owns the accounts.** Ad account, tag manager, analytics, pixel and call tracking have an administrator in the business's own name. **Fault** is the agency holding the only login. **Fix** this first, because moving later means starting the history again.
- [ ] **Time zone and currency are right.** Look before the first campaign. **Fault** is an ad account in another zone or currency than the store. **Fix** before anything runs. Google Ads does not let you change either later, so the way out is a new account. Meta closes the old ad account and opens a new one. Read on 26 December 2026.
- [ ] **Names are plain.** "Lead form sent, contact page" and not "Conversion 3". Leave out treatment names and anything private.

## Google Ads
- [ ] **One action for each real outcome.** Choose the right category, because reports and bidding goals are built on it. **Fault** is a sale filed under other.
- [ ] **Primary or secondary set on purpose.** Real outcomes primary, steps on the way secondary.
- [ ] **Count.** One for leads, bookings and calls. Every for purchases.
- [ ] **Value.** The order total for sales, with one written rule on tax and delivery. For leads a value for each type when the business can work it out, or none. **Fault** is a made up value of 1 that later gets read as money.
- [ ] **Currency** sent with every value when the shop sells in more than one.
- [ ] **Order number** in the transaction ID field, so a repeat of one order can be recognised.
- [ ] **Click window.** Long enough for how people buy. Look at how long past sales took. When unknown, keep the platform's default and note it.
- [ ] **Enhanced conversions.** On. Since 2026 it is a single switch for web and leads, and Google takes customer details from the tag, Data Manager and the API at the same time, so there is no method to choose. The diagnostics page should show that the details arrive. **Fault** is a switch turned on and a field that sends nothing.
- [ ] **Base tag on every page** and the event on the success moment. With a tag manager, the conversion linker is there as well, so that click details are stored.
- [ ] **Auto tagging on,** and the click ID still in the address after all redirects.
- [ ] **Consent signals.** The tag gets the visitor's choice before it sends anything. Test yes, no and no answer.
- [ ] **Analytics import.** Either left out or secondary, once the tag is primary.
- [ ] **Calls.** Calls from ads and calls from the site are two actions. Both have a minimum length.
- [ ] **Campaign goals.** The campaign uses the account goals, or its own for a written reason.
- [ ] **Later stages.** An action exists for a qualified lead and a customer, fed from the CRM. Secondary until the counts agree with the CRM.

## Meta
- [ ] **One pixel, owned by the business,** attached to the right ad account.
- [ ] **Domain verified** in the business settings.
- [ ] **Standard events with standard names.** Purchase, Lead, CompleteRegistration, AddToCart, InitiateCheckout, ViewContent. **Fault** is a custom name where a standard one exists.
- [ ] **Purchase carries value and currency,** and for shops the product IDs exactly as in the catalogue.
- [ ] **The Conversions API sends the same events from the server.** Use the shop platform's integration first, a gateway or server side tag manager second and own code last.
- [ ] **Same event name and same event ID on both copies.** Make the ID once. For a purchase it can be built from the order number.
- [ ] **Customer details** the visitor agreed to share, tidied and hashed the way the platform asks. Lower case, no spaces, phone with country code.
- [ ] **Browser details for the server copy.** The click cookie and browser cookie values travel with the event, or matching suffers.
- [ ] **Time of the event** is the time it happened and not the time it was sent.
- [ ] **Test events view** shows one event received from two places.
- [ ] **Test code removed** from the server feed after testing. **Fault** is live events still marked as tests.
- [ ] **Instant forms** connected to the CRM, so a lead that never touches the site is not lost.

## Google Analytics, when it is used beside the ads
- [ ] **Key events match the ad platform's outcomes** by name and moment.
- [ ] **The checkout or booking domain is joined** in the cross domain settings.
- [ ] **The payment provider is excluded as a source.** **Fault** is a payment page that gets credit for sales.
- [ ] **Internal visits are filtered.**
- [ ] **Nothing here is primary in Google Ads** while the Google Ads tag is.

## Microsoft Advertising
- [ ] **Its own tag** is on every page, or arrives through the tag manager.
- [ ] **Goals checked and not only imported.** An import from Google Ads brings conversion goals by default, and they record nothing until this platform's own tag is on the site. Open each goal and its settings and test it.
- [ ] **Auto tagging on** and the click ID kept.

## LinkedIn, TikTok and Pinterest
- [ ] **Base tag once** and the event on success and not on the page address, when the tool allows it.
- [ ] **Windows written down.** Each platform has its own defaults for clicks and for views, and they decide how many sales it claims. Read on the platforms' help pages on 26 December 2026. LinkedIn starts at 90 days for clicks and 90 for views. Google Ads starts at 30 days for clicks, 3 for engaged video views and 1 for views. Pinterest's conversion insights show 30 days for clicks and 1 for views when nobody has chosen. Meta offers 1 or 7 days for clicks and 1 for views, and its page names no default. TikTok's setting cannot be changed once the ad group is published. Read the window in the account, because someone may have changed it.
- [ ] **Server feed** for those that carry real spend, with a shared event ID.
- [ ] **Leads from forms inside the platform** go straight to the CRM.

## Who should do what

| Task | Business owner | Developer | Ads person |
|---|---|---|---|
| Say what counts as a sale or a lead | Decides | | Proposes |
| Decide what the banner asks and does | Decides with an adviser | Builds | Tests |
| Create actions and events | | | Does |
| Success event on form and checkout | | Does | Tests |
| Tokens and passwords | Enters | | |
| Publish | Approves | Does | Checks the live site |
| Test order and its refund | Approves and refunds | | Does |
