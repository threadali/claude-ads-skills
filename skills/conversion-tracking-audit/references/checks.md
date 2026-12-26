# Conversion tracking checks

Fifty two checks in eight areas, following a conversion from the site to the CRM. Mark each Pass, Fail, Not checked or Does not apply, with how it was learned. Screen names are the ones in use in December 2026 and move often, so confirm them in the platform's help pages.

## 1. Definitions

- [ ] **1.1 One record means one thing.** **Fault** is two people in the business who count differently, such as placed orders and paid orders. **Fix** by writing one definition at the top of the report.
- [ ] **1.2 Time zones are known.** Read the zone of the ad account, analytics, the store and the CRM. **Fault** is a difference nobody allowed for. **Fix** by comparing whole weeks, where the shift hardly shows. An ad account's zone cannot simply be switched, so note it.
- [ ] **1.3 Currencies match.** **Fault** is a store that sells in three currencies and sends numbers with no currency, so all read as one. **Fix** by sending the currency with each value.
- [ ] **1.4 Attribution settings are written down.** **Fault** is comparing two platforms or two periods with different settings. **Fix** with a line beside each number.
- [ ] **1.5 The dates are finished.** **Fault** is judging days whose sales have not arrived. **Fix** by ending the window earlier.

## 2. Tags on the site

- [ ] **2.1 The tag is on every page that matters.** Check home, landing pages, forms, checkout and the thank you page. **Fault** is a landing page from another tool with no tag. **Fix** by adding it to that tool's own settings.
- [ ] **2.2 It is there once.** Search the page source and the tag tool for each platform ID. **Fault** is the same ID loaded by a theme and by a tag manager. **Fix** by choosing one home and removing the other after a test.
- [ ] **2.3 No stranger is there.** **Fault** is an ID that belongs to a former agency or another brand. **Fix** by asking who owns it, then removing it.
- [ ] **2.4 The published version is the one you tested.** **Fault** is a change that only lives in preview. **Fix** by asking the person with rights to publish, and note the version number.
- [ ] **2.5 The tag fires after its data is ready.** **Fault** is a purchase sent with an empty value because the tag ran before the order details existed. **Fix** by firing on the event that carries the data and not on page load.
- [ ] **2.6 Test and live are apart.** **Fault** is a staging site sending events to the live account. **Fix** by blocking on the host name.
- [ ] **2.7 Errors were read.** Open the browser console on the thank you page. **Fault** is a script error above the tag that stops it. **Fix** the script.

## 3. Triggers and the path to the sale

- [ ] **3.1 It fires on success.** Submit an empty form. **Fault** is a conversion although the form showed an error. **Fix** by using the form's own success event.
- [ ] **3.2 It fires once.** Reload the thank you page, go back and forward, open it from the email. **Fault** is a new conversion each time. **Fix** by sending an order ID and firing only when the order is new.
- [ ] **3.3 The thank you page is private to buyers.** Type its address in a fresh window. **Fault** is a conversion with no order. **Fix** by firing on order data and not on the address, and keep the page out of search results.
- [ ] **3.4 Embedded forms and booking tools report back.** **Fault** is a form in a frame that the page cannot see into. **Fix** with the tool's own integration, its redirect to a thank you page or its message to the page.
- [ ] **3.5 The click ID survives.** Click a tagged link and follow the address through every redirect. **Fault** is an ID that is gone on arrival, often from a forced slash, a language redirect or a link shortener. **Fix** by passing the parameters on.
- [ ] **3.6 Other domains are joined.** Go from site to checkout or booking domain. **Fault** is a new visitor on the second domain and the payment provider as the source of sales. **Fix** by linking the domains in the tag settings and by leaving the payment provider out as a source.
- [ ] **3.7 Every payment method counts.** Place or read one order for each. **Fault** is buy now pay later, wallet or bank orders with no conversion. **Fix** by moving the purchase event to the server or to the order webhook.
- [ ] **3.8 Every form counts.** List them with the page source and not from memory. **Fault** is a popup or a footer form with no event. **Fix** by adding each with its own name and one shared conversion.
- [ ] **3.9 Phones and other browsers work.** **Fault** is a share that is far lower on one browser or device. **Fix** what differs there, which is often a blocked script or a layout that hides the thank you step.

## 4. Google Ads

- [ ] **4.1 One primary action for each outcome.** **Fault** is a website tag and an analytics import both primary. **Fix** by making one secondary.
- [ ] **4.2 Count is right.** One for leads, every for purchases. **Fault** is the reverse. **Fix** the setting.
- [ ] **4.3 The order ID is sent.** **Fault** is purchases with no ID, so a repeat cannot be recognised. **Fix** by filling the ID field from the order number.
- [ ] **4.4 Status and diagnostics are clean.** **Fault** is an action that is inactive or needs attention. **Fix** what the diagnostic names.
- [ ] **4.5 Enhanced conversions work.** **Fault** is the setting on and the data empty, or a warning nobody opened. Data from more than one source is no longer a fault, because Google has taken it from the tag, Data Manager and the API together since April 2026. **Fix** the source that sends nothing and read the diagnostics after a few days.
- [ ] **4.6 Campaign goals follow the account.** **Fault** is one campaign with its own old goal. **Fix** by returning it.
- [ ] **4.7 The right columns are compared.** **Fault** is All conversions set beside the store. **Fix** by using Conversions, and the by conversion time version when comparing with the order book.
- [ ] **4.8 Imports still run.** **Fault** is an import from an analytics property nobody uses now. **Fix** by removing it from bidding and noting the date.

## 5. Meta and other social platforms

- [ ] **5.1 Browser and server both arrive.** **Fault** is one that stopped. **Fix** the connection, which is often an expired token or an app that lost access.
- [ ] **5.2 They are matched.** **Fault** is different event names or IDs on the two. **Fix** by one ID made once.
- [ ] **5.3 Two integrations are not both sending.** **Fault** is the shop's own integration beside a plugin or a hand made tag. **Fix** by keeping one.
- [ ] **5.4 People who only saw an ad are known.** Read results with the view part shown apart. **Fault** is a report that hides it. **Fix** by showing click and view side by side.
- [ ] **5.5 The event is the right one.** **Fault** is a Lead event on a contact page view. **Fix** the trigger.
- [ ] **5.6 Warnings are read.** **Fault** is an open warning on the main event. **Fix** it and see it clear.
- [ ] **5.7 The same holds for LinkedIn, TikTok, Microsoft and Pinterest where used.** Tag there once, right event, own window written down. **Fault** is a tag left from a test that still claims sales. **Fix** by removing it from reports and then from the site.

## 6. Calls, leads and later stages

- [ ] **6.1 Calls are calls.** **Fault** is a tap on the number counted as a call. **Fix** with a forwarding or tracking number and a minimum length.
- [ ] **6.2 The number swaps on every page.** **Fault** is a number inside an image or a chat box that never changes. **Fix** by using text.
- [ ] **6.3 Leads carry their source.** Open ten leads in the CRM. **Fault** is no click ID and no campaign. **Fix** with hidden fields filled from the landing address and kept while the visitor moves around.
- [ ] **6.4 Later stages go back.** **Fault** is uploads that fail or match few rows. **Fix** by reading the upload's own error list. The usual causes are date format, time zone and an ID that was cut short.
- [ ] **6.5 A stage is sent once.** **Fault** is a lead sent again on each edit in the CRM. **Fix** by sending on the first change into that stage.
- [ ] **6.6 Junk is marked.** **Fault** is spam leads counted for bidding. **Fix** by adding spam protection first and sending the good stage back second.
- [ ] **6.7 Phone and shop sales have a home.** **Fault** is a business that closes half its sales offline and judges ads on the other half. **Fix** by asking each new customer and logging it, even by hand.

## 7. Consent and browsers

- [ ] **7.1 The banner is wired to the tags.** Refuse everything and watch what fires. **Fault** is tags that ignore the answer, or tags that stay off after a yes. **Fix** the link between banner and tags.
- [ ] **7.2 The first page is not lost.** **Fault** is a visitor who agrees on page one and is first seen on page two, with the click ID gone. **Fix** by firing the waiting tags at once after a yes.
- [ ] **7.3 The banner shows where it should.** Check it for the countries served and not only from your desk. **Fault** is a region setting that hides it. **Fix** the region list after the business has confirmed what applies.
- [ ] **7.4 The refusal rate is known.** **Fault** is a new banner on the date the count fell, with nobody comparing. **Fix** by reading the banner's own report and treating the drop as lost measurement and not lost sales.
- [ ] **7.5 No sensitive data is sent.** Read the event details and page addresses. **Fault** is a name, email, health word or search text in an address or an event. **Fix** at once and tell the owner, because this is more than a tracking fault.

## 8. Records and people

- [ ] **8.1 Refunds and cancellations are treated the same way each time.** **Fault** is records without them beside platforms with them. **Fix** by one rule. For shops with many returns, send refunds back.
- [ ] **8.2 Test and staff orders are out.** **Fix** by one test name and one filter.
- [ ] **8.3 The change log exists.** **Fault** is nobody knowing what was released on the date the gap moved. **Fix** by a shared line for each change on the site, in tags and in consent.
- [ ] **8.4 Someone owns it.** **Fault** is a tag manager only a former agency can open. **Fix** by getting an administrator login for the business.
