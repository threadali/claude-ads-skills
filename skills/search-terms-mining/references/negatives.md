# Negative keywords, the working reference

## How a negative matches
A negative does not work like a normal keyword of the same type. Normal keywords reach similar meanings. Negatives are far more literal, which is why a plural or a similar word gets past them.

| Match type | Written as | Blocks | Lets through |
|---|---|---|---|
| Broad | `used desk` | desk used, used standing desk, desk for sale used | used table, second hand desk, used desks |
| Phrase | `"used desk"` | cheap used desk, used desk near me | used standing desk, desk used, used desks |
| Exact | `[used desk]` | used desk | every longer search |

- **Broad on one word is the strongest line you can write.** It blocks every search with that word anywhere in it.
- **Broad on two words needs both.** Order does not matter.
- **Phrase keeps the order.** Another word in the middle breaks it.
- **Plurals and similar words need their own lines.** Write desk and desks. Misspellings and capitals are covered by Google by themselves, so they need no line of their own. Read in Google Ads Help on 26 December 2026. Other platforms may differ.
- **Symbols** are mostly ignored or refused. The ampersand, accents and the asterisk count. Write words.
- **Very long searches** can get past a negative. Google's page speaks of searches with more than 16 words.

## Which match type

| The unwanted thing | Use | Example for a desk shop |
|---|---|---|
| A word with no innocent use in this business | Broad, one word | jobs, diy, rental |
| A word with an innocent use | Phrase, with the word beside it | "free plans", since free delivery is good |
| Two words that are only wrong together | Broad, two words | desk calculator |
| One search that is wrong while longer ones are right | Exact | [standing desk], if the head term burns money and longer ones sell |
| Another brand | Phrase | the brand's name as people type it |

## Which level

| Level | Use it when | Watch out for |
|---|---|---|
| Ad group | Two groups compete and each search has one right home | It takes work to maintain. Keep these few |
| Campaign | The word is wrong here and right in another campaign, such as brand terms in general campaigns | A new campaign starts without it |
| Shared list | The word is wrong in several campaigns | The list has to be attached. Check that it is |
| Account | The word is wrong for the whole business for good | It also reaches campaign types where a mistake is hard to see. Keep it to a short list of certain words |

Keep three shared lists rather than one.

- **Never for us** holds jobs, free downloads and the like.
- **Not sold today** holds products and places that may change, each with a date. When the shop starts selling frames, someone can open this list and know what to remove.
- **Brand terms** is attached to general campaigns only.

## Word families to look for
Starting points and not a list to paste. Each word has to appear in the search terms, or be plainly unwanted by this business, before it goes in. Look at the innocent use first.

| Family | Words | Innocent use to rule out |
|---|---|---|
| Work and study | jobs, salary, vacancy, career, course, training, certificate, apprenticeship | The business trains or recruits |
| Free and copied | free, download, template, pdf, plans, printable | Free delivery, free trial, free quote |
| Do it yourself | diy, how to make, homemade, build your own | The shop sells parts and kits |
| Second hand and hire | used, second hand, refurbished, hire, rental, lease | A phrase such as used for |
| Already an owner | manual, instructions, repair, spare parts, error code, reset, login, cancel, refund | A repair firm, or your own customers who need the support page |
| Research | what is, meaning, definition, history, statistics, images | A long sale where guides bring real leads |
| Other buyers | wholesale, bulk, supplier, manufacturer, distributor | The business wants trade customers |
| Other sellers | Marketplaces, big chains and directories by name | The business sells that brand |
| Places not served | Towns and countries | None. Fix the location setting first, because that is the usual cause |

By business type

- **Lawyers and medical.** Free advice, pro bono, symptoms, own treatment, school essays. Read each with care, since worried people search in odd words and may be real clients.
- **Software.** Open source, login, api docs, student version.
- **Trades and home services.** Salary, training, tools, parts, the do it yourself family, and commercial when the firm serves homes.
- **Hotels and events.** Jobs, photos, address, parking. Many of these are guests who booked already.
- **Shops.** Repair, manual, second hand, sizes and brands not stocked.

## Cleaning an old negative list
1. **Export every list and every campaign level negative** in one table with where each is attached.
2. **Find lines that block what the business sells now.** Read the list beside the site's menu. Old lists often hold a product added since.
3. **Find conflicts with live keywords.** Any keyword that holds all the words of a broad negative cannot show.
4. **Find lines that are doubled.** A phrase that already sits inside a one word broad negative does nothing. Removing it changes nothing and makes the list readable.
5. **Find single words that look harmless.** Check cheap, best, small, review and near me by hand before keeping any of them.
6. **Test the doubtful ones by letting them in.** Move one at a time to a campaign with a small budget and read it after it has spent two or three targets. The search terms report cannot show what a blocked word would have done.
7. **Log what was removed and when.** Put it back if the junk returns.

## Quirks of the report
- **The match type column shows how the search was matched,** which can differ from the keyword's own type.
- **Added and Excluded** in the status column tell you whether the term is already a keyword or already blocked. None means neither.
- **Rows repeat** when one search reached two ad groups. The mining script reads each row as it is, so sum by term first when repeated rows matter.
- **Decimals in conversions** come from credit shared between clicks. A third of a sale still protects a word group here, on purpose.
- **Late sales.** The same export run two weeks later shows more conversions for the same days.
- **A blocked word vanishes from the report.** So a list can only be judged against dates before it was added.
- **A cut file looks whole.** Check that the last row is the total and not a random search.
- **Shopping and search look alike in one file.** Keep the campaign column so they can be read apart.
- **Small words such as for** can appear among the word groups that never converted. They mean nothing by themselves.
