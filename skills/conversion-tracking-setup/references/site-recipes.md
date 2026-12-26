# How to catch success on the site

For each kind of site, the signal to use, the trap and the test. Pick the highest row in a list that works for the site.

## Forms

| Form | Best signal | Trap | Test |
|---|---|---|---|
| Site plugin form | The plugin's own event after the message was sent. Most major form plugins raise one in the browser. Look it up in the plugin's help | An event with a close name that fires on every submit, failed ones too | Send with an empty field and see nothing |
| Hand built form | The server's yes, passed to the page | Firing before the server has answered | Switch the network off, submit, see nothing |
| Form in a frame | The tool's integration, then a redirect after success, then a message from frame to page | The page cannot see inside | Send one and look for one event |
| Several step form | The last step, with earlier steps as secondary | Counting step one | Stop at step two and see no lead |
| Popup form | Same as its plugin, with the popup's name | It is forgotten, or it fires when the popup opens | Open and close it, see nothing |
| Form inside the ad platform | The CRM connection | Nothing on the site will ever show it | Send the platform's own test lead |

**Thank you page as the trigger.** Accept it only when all four hold. The page is reached only after success. Direct visits are sent away. A reload does not count again. It is kept out of search results and the menu.

**Keep the source with the lead.** On arrival, read the click ID and campaign from the address and store them. On submit, write them into hidden fields. Test by landing on one page, walking to two others and sending the form from the third.

## Checkouts

| Shop | Best signal | Trap |
|---|---|---|
| Hosted platform | Its own Google and Meta integrations | The old hand made code in the thank you page box still runs |
| Shop plugin on a content site | One tracking plugin that sends browser and server events | Two plugins that both promise tracking |
| Own code | A purchase event with the order data when the order is stored, and a server event when it is paid | The page fires before the order data is there |
| Checkout on another domain | The checkout tool's integration | A new visitor starts on the second domain |
| Payment away from the site | The payment webhook | People who never come back to the shop |

Decide the hard cases before building, and write the answers in the sheet.
- Is an order counted when placed or when paid?
- Is value with or without tax, delivery, discount and gift cards?
- Are renewals of a subscription new conversions? Usually not for winning new customers.
- What happens with a cancelled order?
- Does an add on bought after checkout change the first order or make a second one?

## Booking and chat tools
1. Look for the tool's own field for a tag manager or pixel ID.
2. If there is none, look for a redirect after booking to a page on your site.
3. If there is none, look for a webhook, and send the conversion from the server with the click ID passed in through the booking link.
4. If there is none, count visits to the booking page as secondary, call it a stand in and match the real bookings by hand each month.

For chat, a conversation started by the visitor and answered by a person is worth recording. A greeting that opens by itself is not.

## Phone calls

| Call | Signal | Trap |
|---|---|---|
| Straight from an ad | The platform's own call reporting | It needs a minimum length, or every misdial counts |
| From the site | A forwarding or tracking number that changes by visitor | Numbers in pictures and in the footer that stay the same |
| Tap on the number on a phone | Secondary at best | It counts a tap and no conversation |
| Dialled by hand from a sign or card | Ask "how did you find us?" and log it | It never shows in any platform |

Choose the length from ten real calls. Find how long a wrong number lasts and how long the shortest real enquiry lasts, and set the limit between them. Check local rules before recording calls, and ask the business to decide.

## Snippets
Examples to adapt. A developer reviews them before they go live.

A success event for a tag manager. Leave personal details out of it.

```js
// run only after the server has confirmed that the lead was stored
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  event: 'lead_sent',
  lead_id: 'the ID the server returned',
  form_name: 'contact page'
});
```

A purchase that cannot count twice on reload in the same browser.

```js
// order comes from the server on the confirmation page
const key = 'sent_' + order.id;
if (!localStorage.getItem(key)) {
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({
    event: 'purchase',
    ecommerce: { transaction_id: order.id, value: order.total, currency: order.currency, items: order.items }
  });
  localStorage.setItem(key, '1');
}
```

The Meta browser copy with an ID that the server copy repeats.

```js
fbq('track', 'Purchase', { value: order.total, currency: order.currency }, { eventID: 'purchase-' + order.id });
// the server event for the same order sends event_name Purchase and event_id purchase-<order id>
```

A message from a form in a frame, with the sender checked.

```js
window.addEventListener('message', function (e) {
  if (e.origin !== 'https://forms.example.com') return;   // the form tool's real address
  if (e.data && e.data.type === 'form_sent') {            // the name the tool documents
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({ event: 'lead_sent', form_name: 'quote' });
  }
});
```

## Traps when putting it in
- **The page builder's preview** often runs no tags. Test on the published page.
- **Page caching** keeps the old code. Clear it, then look at the page source and not only at the preview.
- **Script delay settings in speed plugins** can hold tags back until the visitor scrolls. A buyer who leaves at once is then never seen. Leave the base tag out of the delay.
- **A theme change removes code** that was pasted into the old theme. Put it in the tag manager or a plugin made for it.
- **Two containers** on one page both listen to the same event.
- **A sensitive page address.** An address such as /hair-loss-consultation goes to every platform with each event. For clinics and similar, send only from neutral pages or strip the address on the way out.
- **Staff who test every day.** Filter by a test name and not by office address, since people work from home.
