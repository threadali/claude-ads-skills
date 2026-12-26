# Product feed checks for Shopping and Performance Max

Work in this order. Each step is wasted if the one above it is still broken.

## 1. Disapprovals and account issues

Start with the needs attention list in Merchant Center. Account level problems such as a misrepresentation flag, an unverified site or a missing returns policy come before any single product.

| Item or group | Status | Cause | Fix | Owner |
|---|---|---|---|---|

Usual causes are a price or stock mismatch with the page, a missing or invalid product identifier, an image that is too small or carries promotional text, missing delivery details, a restricted product and a landing page that does not load.

Sort by cause and not by product. One wrong rule often stands behind hundreds of rows.

| Cause | How to prove it | Fix |
|---|---|---|
| Price or stock mismatch | Open the exact link in a private window, on a phone too | Part 2 below |
| Invalid identifier | The check digit test in the script, then the number on the box | Ask the maker. Leave it empty before you guess |
| Image refused | Look at the picture itself for a border, a logo, a price or a placeholder | Send the plain product photo |
| Delivery missing | Compare Merchant Center delivery settings with a real basket | Set it once at account level, with the exceptions |
| Page not reached | Load the link signed out, and check that the site does not block Google's crawler | Fix the link, the block or the server |
| Restricted product | Read the exact policy named in the notice | Remove it from ads. Use `ad-policy-disapprovals` when the notice is wrong |
| Misrepresentation | Read the site as a stranger. Who runs it, where, how to return, how to complain | Complete contact, returns, delivery and payment pages, and remove claims nobody can prove. Ask for review once and only after that |

A product marked limited or pending is not disapproved and still loses reach. Count it apart.

## 2. Feed, page and structured data agree

| Check | What must match |
|---|---|
| Price | The feed price, the price a buyer sees on the page, and the price in the page's product markup, in the same currency |
| Stock | The feed availability and what the page says |
| Sale price | A discount sits in the sale price field. The regular price field keeps the regular price |

Start with the products that get the most spend. When two sources disagree, report it and ask which is right.

**Where the difference usually comes from.**
- **Timing.** The feed is read once a day and prices change at noon. Fix by updating more often around price changes, or by changing both at night.
- **Tax.** One side shows it and the other does not. Check what the target country expects to see.
- **The chosen variant.** The link opens the default size at another price. Fix by linking to the exact variant.
- **Currency by visitor.** The page switches with the visitor's country. Fix by a link that forces the currency of the feed.
- **Old markup.** A theme or plugin prints the regular price in the product markup during a sale. Fix in the theme.
- **A cached page.** The shop is right and the copy served to visitors is old. Clear it and test in a private window.

## 3. Attributes present

| Attribute | Note |
|---|---|
| id, title, description, link, image link, availability, price | Needed for every product. The id never changes once set |
| brand | Needed for new products. Films, books and recorded music are the exception |
| gtin | Send it wherever the maker assigned one. Use mpn only when there is none |
| condition | For used or refurbished goods |
| colour, size, gender, age group, item group id | For clothing and anything sold in variants |
| product type | Your own category path. Reports and campaign splits use it |
| google product category | Optional. Google assigns one, and yours can correct it |
| custom labels 0 to 4 | Margin band, best sellers, season, price band, stock priority |

A missing value is written as needs source. It is never filled with a guess.

## 4. Titles

Put the words people search for at the front, because long titles are cut off where the ad shows.

| Product kind | Order that tends to work |
|---|---|
| Branded goods people ask for by name | Brand, product type, key attribute, size or colour |
| Clothing | Brand, gender, product type, colour, size, material |
| Parts and accessories | Brand, part type, what it fits, specification, part number |
| Unbranded goods | Product type first, then the attribute buyers care about most |

- One key specification beats three.
- Colour and size in the title match the colour and size attributes.
- No promotional text, capitals for emphasis, symbols or emoji.
- A true short title beats a padded long one.

**How to rewrite them without harm.**
1. Take the twenty products with the most impressions and few clicks, and the twenty that never show.
2. Collect the words buyers used from `search-terms-mining`.
3. Write the new title beside the old one. Change only the title and note the date.
4. Do it through an attribute rule or a second data source when there is one, so the shop's own product name stays as it is.
5. Compare impressions and clicks for the same products after three to four weeks, against products you did not touch.

**Before and after, made up.**

| Old | New | Why |
|---|---|---|
| Oslo 140 | Electric Standing Desk 140 cm Oak, Dual Motor, Example Desk Co Oslo | Nobody searches Oslo and means a desk |
| BEST PRICE STANDING DESK 160 CM FREE SHIPPING! | Electric Standing Desk 160 cm Black, Example Desk Co | Offers belong in their own fields |
| Desk leg assembly kit part B | Desk Leg, Right, Fits Example Desk Co Oslo 120 to 160 cm | What it fits is what the buyer checks |

## 4b. Images

- [ ] The picture shows this variant, in this colour, and only what is in the box.
- [ ] The product fills most of the frame on a plain background.
- [ ] No text, logo, border or price is on it.
- [ ] Extra images show scale, a detail and the product in use.
- [ ] It opens over https, without a login.

**Fault** on any line goes to whoever holds the photos. An AI made picture that changes the product is a false picture.

## 5. Claims and policy

Flag superlatives, guarantees, and health or money claims with no proof, plus trademark and restricted product risks. Report them. Do not delete them silently.

## 6. Structure from real fields

Build product groups and asset groups on product type, brand and custom labels, so bids and targets can follow margin.

## 7. Traps in feed files

- **Spreadsheets damage identifiers.** They drop a leading zero or show 5.90123E+12. Set the column to text before opening the file.
- **An id that changes loses its history.** A new shop system often makes new ids. Map the old ones first.
- **Two sources for one product.** A shop app and a file both send it, and the last one wins. Find out which.
- **A rule nobody remembers.** Attribute rules in Merchant Center, once called feed rules, can overwrite the file you are looking at. Read the final value there and not only the file.
- **Automatic item updates hide a fault.** They patch price, stock and condition from the page and are on by default. Useful as a net and no reason to leave the feed wrong.
- **One feed for two countries** carries one price and one language.
- **Test products** and gift cards slip in from the shop system.

## Done when

- Every disapproved product has a named cause and a fix.
- Price and stock mismatches are listed with the side that is right.
- Missing attributes are listed per product group.
- New titles are shown next to the old ones for approval.

Attribute rules change. This list reflects Merchant Center as of December 2026. Check the current product data specification before sending a feed change live.
