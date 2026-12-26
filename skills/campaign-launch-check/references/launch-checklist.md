# Launch checklist

Mark each check Pass, Fail, Not checked or Does not apply, and write what was seen next to it. Lines marked **critical** decide the verdict. Each line says where to look, what fails it and the fix.

Screens and default settings change. This list reflects the platforms as of December 2026. When a setting has moved or been renamed, mark the check by the job it does.

## Every campaign

- [ ] **S1 A real test conversion was seen in the ad platform and in the business's own records. Critical.** Ask for the date and the order or lead number. **Fails** on a green light in a tag tool alone. **Fix** by sending one through `conversion-tracking-setup`.
- [ ] **S2 The campaign optimises for a real outcome. Critical.** A purchase or a submitted lead. **Fails** on a page view, a click or time on site. **Fix** the goal in the campaign and not only in the account.
- [ ] **S3 The budget matches the plan. Critical.** Multiply the daily figure by 30.4 and compare with the month. **Fails** on a slipped decimal, a monthly figure typed as daily, or a lifetime budget with a far end date. **Fix** the figure and read it aloud.
- [ ] **S4 The bid strategy matches the plan.** **Fails** on a tight target in a campaign with no history. **Fix** by starting without one.
- [ ] **S5 Location and language match where the business can serve. Critical.** Read the list of places, the radius and the excluded places. **Fails** on a town of the same name elsewhere or a missing exclusion. **Fix** on the map view.
- [ ] **S6 Every final URL opens and repeats the promise of its ad. Critical.** Copy each from the build. **Fails** on an error, a staging address, a login or a chain of redirects. **Fix** the address or the page.
- [ ] **S7 The form or checkout completes on a phone. Critical.** Take it to the last step the owner agrees to. **Fails** when the message arrives nowhere. **Fix** with whoever runs the site.
- [ ] **S8 Tracking parameters are on the links and survive.** Click a preview, then read the address bar on the last page. **Fails** when they vanish in a redirect. **Fix** the redirect.
- [ ] **S9 Every claim, price and offer is true today and matches the page. Critical.** Tick each number in the ads against the page. **Fails** on one mismatch. **Fix** whichever is wrong, after asking.
- [ ] **S10 Special categories and restricted products were declared. Critical.** Housing, jobs, financial products and services, politics and social issues, health, alcohol, gambling and money are the subjects to ask about. **Fails** when the subject applies and nothing was declared. **Fix** by reading the platform's own policy page for it. See `ad-policy-disapprovals`.
- [ ] **S11 Names follow the account's pattern.** **Fails** on Copy of, or New campaign 3. **Fix** before launch, since reports hold on to names.
- [ ] **S12 Start and end dates are set on purpose.** **Fails** on a sale with no end date, or an end date copied from last year. **Fix** both, and check the account's time zone.
- [ ] **S13 Billing is active and no policy notice is open.** **Fails** on a declined card, a spending limit about to be reached or a restricted account. **Fix** is the owner's.
- [ ] **S14 The business is ready.** Stock, staff, opening hours, who answers leads and how fast. **Fails** when nobody knows the campaign starts. **Fix** by telling them the date and what will arrive.
- [ ] **S15 Nothing else will fight it.** Look for a live campaign with the same keywords or audience. **Fails** when both reach the same people with no reason. **Fix** by naming the owner of each search or audience.
- [ ] **S16 The old state is saved.** Settings exported, old campaigns paused and not removed. **Fix** by exporting now.
- [ ] **S17 Automatic rules and scripts were read.** **Fails** when a rule pauses anything over a certain cost without a sale. **Fix** by leaving the new campaign out of it for its first weeks.

## Google Ads

- [ ] **G1 The campaign goal uses only the conversion actions meant for bidding. Critical.** Open the goals inside the campaign. **Fails** when a soft action is primary. **Fix** with a campaign specific goal or by making the soft one secondary.
- [ ] **G2 Location targeting is set to presence, unless interest in the place is wanted. Critical.** It sits under location options. **Fix** by choosing people in or regularly in the places.
- [ ] **G3 Search partners were chosen on purpose.** **Fix** by clearing the box for a small launch.
- [ ] **G4 The Display Network is off on a search campaign.** **Fix** by clearing the box in networks.
- [ ] **G5 Match types follow the plan.** **Fails** when broad match or AI Max was switched on for the whole campaign without a decision, or runs without conversion based bidding. **Fix** the setting, then read a few keywords to be sure.
- [ ] **G6 The negative lists are attached.** **Fails** when a list exists and the campaign is not on it. **Fix** by attaching it, and test that it blocks none of the keywords.
- [ ] **G7 Each ad group has an approved responsive search ad.** **Fails** on under review, on a text over the limit, or on a pin that leaves no choice. **Fix** through `responsive-search-ads`.
- [ ] **G8 Assets are attached and point at real pages.** **Fails** on last year's sitelinks inherited from the account. **Fix** at campaign level.
- [ ] **G9 Auto applied recommendations are off, or each one left on was chosen.** It is an account setting. **Fix** by reading the list with the owner.
- [ ] **G10 For Performance Max, brand handling, final URL expansion and the feed were reviewed.** **Fix** through `performance-max-campaigns`.
- [ ] **G11 The schedule and the time zone fit when leads can be answered.** **Fails** on call ads at night. **Fix** the schedule.
- [ ] **G12 Audiences sit on observation** in a search campaign. **Fails** on targeting chosen by accident. **Fix** the setting.
- [ ] **G13 Final URL suffix and tracking template were read** at account, campaign and ad group level. **Fails** on two that both add tags, or one with an old campaign's name. **Fix** by keeping one.

## Meta Ads

- [ ] **M1 The objective is sales or leads for a business that wants sales or leads. Critical.** **Fails** on traffic or engagement. **Fix** by building a new campaign, since a live objective is not swapped.
- [ ] **M2 The optimisation event is the one in the plan and is receiving events from the Pixel and the Conversions API. Critical.** Read the event's recent activity. **Fails** on an event with none, or on the wrong Pixel. **Fix** through `conversion-tracking-setup`.
- [ ] **M3 The attribution setting is written down.** **Fix** by noting it in the plan, because results are not comparable without it.
- [ ] **M4 The budget sits at the level the plan says.** **Fails** when a campaign budget was switched on and the ad sets were meant to have their own. **Fix** before launch.
- [ ] **M5 The audience is limited only by what the business cannot serve.** Existing customers are excluded or capped where the campaign type allows. **Fails** on five stacked interests. **Fix** by removing them, or by a written reason.
- [ ] **M6 Placements were chosen on purpose, and vertical creative exists** for Reels and Stories. **Fails** on a square picture with bars. **Fix** with a vertical version.
- [ ] **M7 Each ad was previewed in feed and in a vertical placement.** **Fails** on text cut off or under the buttons. **Fix** the crop.
- [ ] **M8 Options that change the creative or the text by themselves were reviewed one by one.** **Fails** on a generated background or music nobody has seen. **Fix** by switching off what was not approved.
- [ ] **M9 The ad's link, button and display link go where intended. Critical.** Open each version of the ad. **Fix** the odd one.
- [ ] **M10 The domain is verified and the ad copy passes a look for policy points.** **Fix** the wording through `meta-ad-copy`.
- [ ] **M11 The right Page and Instagram account are shown.** **Fails** on a personal or a sister brand's page. **Fix** in the ad's identity.
- [ ] **M12 Lead form campaigns deliver the lead.** Send a test lead and find it where sales will see it. **Fails** when it sits in a file nobody opens. **Fix** the connection before spending.
- [ ] **M13 Somebody will read the comments.** **Fix** by naming the person.

## Microsoft Ads

- [ ] **B1 An import was read line by line.** Budgets, targets, locations, schedule and tracking. **Fails** when it was launched as it arrived. **Fix** through `microsoft-ads`.
- [ ] **B2 The platform's own conversion tag has recorded a test. Critical.** Google's tag does not count here.
- [ ] **B3 The import schedule is off or understood.** **Fails** when a later import overwrites changes made here.

## LinkedIn Ads

- [ ] **L1 The audience size and its make up were read** in the forecast. **Fails** on a job title list that lets in vendors and students. **Fix** the exclusions.
- [ ] **L2 Audience expansion and the partner network were chosen on purpose.**
- [ ] **L3 The lead form's fields and hand over were tested. Critical** when a form is the goal.

## YouTube and TikTok

- [ ] **V1 The video says what it is for with the sound off** and names the brand early.
- [ ] **V2 Placement and content exclusions fit the brand.**
- [ ] **V3 Rights are held** for the music, faces and clips. **Fails** on a song taken from the app for a business ad. **Fix** with cleared music.
- [ ] **V4 The conversion event was tested on this platform. Critical.**
