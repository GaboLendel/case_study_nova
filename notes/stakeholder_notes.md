# Notes for the presentation: assumptions and points to discuss

**How to use this file:** start with **Must cover** (one page). The full notes follow, grouped by who they're for. Note numbers never change, so references between notes and from the system design and roadmap still work.

**Phase numbering (same as the roadmap memo):** 0 set-up · 1 forecast for Sales · 2 Programming support · 3 scheduling what-if.

---

## Must cover in the meeting

**Messages to land:**

| Message | For | Note |
|---|---|---|
| ML clearly beats the 3-month benchmark (−24%), but it's not a crystal ball, and it hasn't been compared with your forecast experts yet | Everyone | 11 |
| Sell a little above the forecast: undersold audience −60%, total cost −38% at 3:1 | CFO, Sales | 21 |
| What we air is the biggest lever (~3.7 pts); a strong rival costs ~1.5 pts, and we can see it coming | Programming | 22, 23 |
| Today the model answers the Sales decision; schedule advice comes in phase 3, after tests | Programming | 18 |

**Asks, in priority order:**

| # | Ask | Who | Note |
|---|---|---|---|
| 1 | Support for a business-process review and data access, with named data owners | All directors | 14 |
| 2 | How are audience forecasts made today, by whom, and do past expert forecasts exist? | Sales | 10, 31 |
| 3 | How much worse is underselling than overselling (2×, 3×, 5×), and is there airtime for many more make-goods? | CFO, Sales | 2, 13 |
| 4 | Viewer numbers and price per rating point, to express everything in money | CFO | 1 |
| 5 | When are ads sold and the schedule and ad-break plan fixed? Is one week the right horizon? | Sales, Programming | 25, 29 |
| 6 | Agreement to blind shadow mode and the A/B test, and who signs off the result | Sales, CFO | 27 |
| 7 | Named owners: the system, the two flag types, and the split of roles between forecasters and Programming | All directors | 24, 30, 31 |

---

## For everyone: the key message and the big ask

### 11. Key message: ML clearly beats the 3-month benchmark, but it's not a crystal ball *(critical)*

- **Claim:** there is clear evidence that an ML model forecasts Nova's share a week ahead **better than the 3-month average**: typical miss 3.8 vs 5.0 pts (−24%), better in 13 of 13 months and 50 of 55 weeks, and in every channel, daypart and weekday.
- **Keep it honest:**
  - It's still ~17% off in a typical slot, and about 1 in 3 slots misses by more than 20%. Big one-off events are still missed (note 7).
  - It's proven on past data only (a backtest), not yet live.
  - It beats the formula, not necessarily the forecast experts (note 10).
- **Suggested line:** "The model is consistently and clearly better than the 3-month average. Whether it beats how your forecast experts actually forecast, we'll prove in a short live trial alongside them."

### 14. The ask: support for a business-process review and data access *(critical)*

- **Point:** this proof of concept uses very limited data: audience share, the 3-month average and basic programme descriptors. Real decisions use far more (expert knowledge, booking data, event calendars, promotion plans, audience panel data). Adding that information is the most likely route to a clearly more accurate final model. Expected, but still to be proven.
- **Ask stakeholders for two kinds of support:**
  1. **Process review:** time with the colleagues who make these decisions today (Sales, Programming, research). We need to map what they decide, when, using which data and tools, and where the forecast is used.
  2. **Data access:** access to the data behind those decisions (bookings and make-goods, ATO–Nielsen audience and TV-usage data, expert forecasts, events and promotion calendars), with named data owners.
- **Why it matters for them:** the better our view of their process and data, the more the final model can do, and the fairer the comparison with today's way of working (notes 1, 10, 12).
- **How to say it:** say "very likely more accurate, to be proven", never "will be more accurate". A promise gets held against you; an expectation becomes the reason to grant the access.
- **Suggested line:** "This proof of concept uses only a fraction of the information your teams use today. With your process knowledge and data, we expect the final model to be clearly more accurate, and we'll prove it step by step."

### 18. Be explicit: the proof of concept answers the Sales decision, not yet the Programming one *(high priority)*

- **Point:** the brief names two decisions. The model supports **ad sales** now. It does **not** recommend schedule changes against competitors: it has no competitor inputs, and it learned past patterns, not cause and effect.
- **What Programming gets now is analysis and information, not a tool:** a strong ch4 slot costs ~1.5 pts and is visible a week ahead; title choice matters most (~3.7 pts); the title scorecard; ad-break placement (`03_business.ipynb` §5–6); and, from phase 2, check-schedule flags (note 30).
- **What a real scheduling tool needs (phase 3):** announced-schedule data (note 17), a what-if forecasting layer, and planned schedule tests to validate it (note 16).
- **Suggested line:** "Today the model tells you what audience to expect from the schedule you plan. It doesn't yet tell you how to change your schedule against ch4. That comes later, and it needs your schedule data and a few planned tests."

### 31. Who forecasts the share today, and who programmes the schedule? *(high priority)*

- **Assumption to check:** the design treats the people who forecast share for Sales ("forecast experts") and the people who decide what airs (Programming) as **two separate groups**. I'm not sure that's true at Nova: it may be the same people, or a shared team.
- **Why it matters:** it decides who gets which flag (note 30), who gives the blind forecasts in shadow mode (note 27), and how late schedule changes reach Sales (note 26). If one team does both, it could put its own schedule choices into its forecasts, so the blind comparison has to be set up with that in mind.
- **Ask:**
  - Who makes the audience forecast that Sales sells on today: Sales, Programming, or a separate research/planning team?
  - Who decides the schedule, and how do the two groups work together today?

### 30. Two flag types: agree names, owners and thresholds *(high priority)*

- **Point:** the system raises two different flags, and they must not be mixed:
  - **Review-forecast flag → forecast experts:** "the model may be weak here" (special event, new title, wide uncertainty range). Action: check and adjust the number before D−7, and log why.
  - **Check-schedule flag → Programming:** "this slot faces a strong rival title" (top 20% track record). Action: consider keeping or swapping the title. For information only: the forecast already includes the rival's effect, so forecast experts must not adjust for it (that would double-count and push Sales into underselling).
- **Ask:**
  - Who owns each flag (named forecast-expert team, named Programming contact)?
  - Are the starting thresholds acceptable (rival title in its top 20%; which event types count as special)?
  - How many flagged slots per week can each team realistically handle?

---

## For the CFO

### 1. We need real audience numbers (viewers), not just share *(critical)*

- **Assumption:** to size lost opportunity properly, we need absolute audience numbers (viewers, i.e. rating points) per timeslot, or at least a good estimate of them.
- **Why:** the data has only *share*, meaning Nova's slice of whoever is watching TV. The same 3-point miss is worth far more viewers at 20:30 on a November Sunday than at 16:00 on a July Tuesday. Ad sales are priced on viewers (GRPs), not share.
- **Lost opportunity ≈ undersold rating points × price per point × chance it would have sold.** Unsold audience only costs money when advertisers want it, e.g. in Q4 or around big events.
- **Ask stakeholders:**
  - Can we get ATO–Nielsen TV-usage and rating data per slot? Nova already buys it.
  - What is the price per rating point by daypart and season?
- **Until then:** money impact uses an assumed TV-usage profile, clearly labelled as illustrative.

### 2. Underselling is worse than overselling: by how much? *(critical)*

- **Assumption:** an oversold slot can be fixed with a make-good at another time, but undersold audience is lost forever. So we should sell somewhat *above* the middle forecast. Our worked example uses 3:1.
- **Robust to the answer:** the model wins at any ratio (−24% at 1:1, −38% at 3:1, −50% at 5:1); only the size of the gain changes.
- **Ask stakeholders:** how much worse is it, roughly 2×, 3× or 5×? The A/B test (note 27) will also measure it directly.

### 13. Selling above the middle means many more make-goods *(high priority)*

- **Point:** at the 3:1 selling level (the slot falls a bit short of it about 3 times in 4), undersold audience drops by ~60% and total cost by ~38% (vs the 3-month average). But make-goods are then owed in ~7 of 10 slots instead of ~5.
- **Ask Sales / CFO:**
  - Is there enough spare airtime to deliver that many make-goods, especially in sold-out months (Q4)?
  - Are make-goods really cheap? They use up airtime that could be sold.
  - Do advertisers accept frequent make-goods, or does it cost goodwill?

### 28. Roadmap assumptions to confirm (timing, team, vendors) *(medium priority)*

- **Point:** the roadmap memo assumes 1 month of set-up (including mapping today's process), then about 4 weeks of blind shadow mode for a first indication and a short A/B test for the money proof, and a core team of an ML tech lead, one data scientist, one data/ML engineer and one data analyst.
- **Ask:**
  - Which skills already exist in Nova's Azure/data team, and what has to be hired?
  - How many forecast experts can give blind forecasts during shadow mode, and for how long?
  - Does Nova already use or license an audience-forecasting tool we should compare against?

---

## For the Director of Sales

### 21. Key message for Sales: sell a little above the forecast *(high priority)*

- **Claim (backtest, 3:1 assumption):** selling on the model's 3:1 selling level instead of the 3-month average cuts undersold audience by **~60%** (2.5 → ~1.0 pts per slot) and total cost by **~38%**. It's **−23%** even against a padded average.
- **Two gains that add up:** a better forecast (~−23%) and selling above the middle (~−19%). The second needs no ML at all, so Sales could start with it immediately.
- **Robust to the assumption:** the model wins at every ratio (note 2). The exact ratio changes the size of the gain, not the decision.
- **Be ready for these questions:**
  - *"So we'll owe make-goods all the time?"* Yes, in ~7 of 10 slots instead of ~5. That's the deliberate trade, and only sensible if make-goods are cheap enough (note 13).
  - *"Can we trust the selling level?"* Mostly. It is meant to be missed slightly about 3 times in 4; in the backtest that happened in 7 of 10 slots. A routine monthly correction fixes that and would make the result slightly better.
  - *"What's it worth in koruna?"* Not yet: no viewer numbers or prices in the data (note 1). The method is ready for them.
  - *"Is that better than what we do today?"* Against the 3-month benchmark, yes. Against your forecast experts, it's still to be proven in blind shadow mode (notes 10, 27).
- **Suggested line:** "Because unsold audience is lost for good, we shouldn't sell on the middle forecast. Selling a little above it, on a better forecast, cuts lost audience by more than half. The price is more make-goods, and you choose how far to go."

### 10. We don't know how good the experts' own forecasts are *(critical)*

- **Point:** the data has no forecasts made by Sales or Programming experts, only the automatic 3-month average. We have beaten the formula, but not necessarily the people. Experts probably already adjust for weekdays, big events and strong titles.
- **We don't even know the current process.** Neither the data nor the brief says that forecast experts use the 3-month average. It is the benchmark the brief set, not proven current practice. Never call it "what we use today".
- **Why critical:** without it we can't audit the current process, so we can't state the real business case: how much better than *today*, in money.
- **Two audits, both needed:**
  1. *Forecast accuracy:* the experts' forecasts vs. actual audience.
  2. *Business outcome:* booked vs. delivered audience, make-goods issued, and unsold inventory. This measures the cost directly and also tells us the real undersell:oversell ratio (note 2).
- **Ask:**
  - How are audience forecasts made today: what method, what data and tools, and who decides (note 31)?
  - Is the 3-month average used at all, or adjusted? By how much?
  - Can we get historical expert forecasts, or booked vs. delivered audience and the make-good history?
- **Not a blocker:** if past expert forecasts exist, we compare against them straight away. If not, blind shadow mode (about 4 weeks, note 27) creates the evidence.

### 27. Final proof: blind comparison, then an A/B test with real money *(critical)*

- **Point:** to prove the model, the experts must write down their own number for each slot **without seeing the model's**. Then:
  1. **Blind shadow mode** (about 4 weeks) compares both on *every* slot: a paired comparison that is quick and costs nothing.
  2. **An A/B test** follows: group A (some campaigns or days) is sold on the model, group B on expert judgement. For each group we calculate oversold audience (make-goods), missed audience opportunity and revenue.
- **Ask:**
  - Do experts produce an explicit number per slot today? If not, can they do so during the test?
  - Will Sales agree to sell part of the inventory on the model during the test? Which split unit works with how campaigns are booked (campaign, day or week)?
  - Who signs off the result, and what result counts as "proven"?

### 29. Planning and selling lead times: is D−7 right? *(high priority)*

- **Point:** the brief only says "one week ahead", so the design freezes the forecast at D−7. We don't know when Nova's schedule is actually fixed, or how far ahead ads are sold (campaigns are often booked weeks or months ahead, then adjusted).
- **Ask:**
  - When are campaigns booked, and when is the audience promise to the advertiser final?
  - How far ahead is Nova's own schedule fixed, and how often does it change in the last week?
  - Is one week the right forecast horizon, or does Sales also need a longer-range forecast (e.g. 4–8 weeks, less precise)?

### 9. What counts as "oversold" or "undersold"? *(medium priority)*

- **Assumption:** we count a slot as over- or under-sold when the forecast misses actual share by more than 15%. On the baseline, that is ~3 in 10 Nova slots each way.
- **Ask Sales:** what tolerance do campaign guarantees actually use, and when does a make-good get triggered?

### 26. Schedule changes after the D−7 freeze *(low priority)*

- **Status:** a late-change alert is **not** in the design for now. Only bring it back if stakeholders say late changes are common.
- **Point:** if Programming changes the schedule *after* Sales has sold on the frozen D−7 forecast, the audience promised to advertisers may no longer hold.
- **Ask:**
  - How late does Programming change the schedule today, how often, and how late can it still change (rights, promotion, ad bookings)?
  - Is there already a rule for informing Sales or advertisers about late changes?
- **Option, only if late changes are common:** a change after the freeze triggers an automatic re-forecast, and Sales is alerted when the expected audience drops below what was sold.

---

## For the Director of Programming

### 22. Key message for Programming: what we air is the biggest lever *(high priority)*

- **Claim:** Nova's recurring titles differ a lot: about **−3 to +4 pts** against their slot's usual share (a ~7-pt spread on a ~23% share). The difference is a **stable trait** (r ≈ 0.84 between a title's odd and even airings), not luck. Title choice (~3.7 pts) matters far more than what ch4 airs (~1.5 pts in strong ch4 slots). This gives the whole case its business value and urgency.
- **Keep it honest:**
  - It's descriptive: part of a title's result may come from timing, season or promotion. The realisable gain from better choices is a *potential*, to be proven in phase 3 (note 20).
  - Choices are constrained (repertoire, rights, series continuity), so the realistic gain is smaller than the full range.
  - Programming already knows its hits. The new value is measuring **every** title consistently, including the less obvious middle.
- **Also offer now:** ad-break guidance. Audience builds through a programme (prime time: start ~−2 pts, end ~+2.6 pts vs the slot's usual share).
- **Suggested line:** "What we air is the biggest lever on our share, and we can measure it reliably. How much of it we can capture with better choices is what a later phase will prove."
- **Related asks:** programme names for the scorecard, and planned schedule tests (note 16).

### 23. Key message on competitors: see it coming, don't chase it *(high priority)*

- **Claim:** a strong ch4 slot costs Nova **~1.5 pts**, whatever Nova airs, and it's **visible a week ahead** from the ch4 title's track record or blockbuster status. The forecast **already absorbs most of it**, so Sales needs no manual adjustment for ch4's regular strength.
- **No extra gain from matching ch4 title by title:** a strong Nova title drops about as much as a weak one on strong ch4 nights (no evidence of a counter-programming effect). The winning move is Nova's strongest title, which is worth ~3.7 pts on any night (note 22).
- **Playbook to offer:**
  1. Raise a **check-schedule flag** for Programming on strong ch4 slots, automatically when ch4's schedule is known. It is for information only: forecast experts must not lower the forecast for it, because the forecast already includes it.
  2. Trust the forecast for ch4's regulars.
  3. Raise a **review-forecast flag** on one-off ch4 specials and blockbusters, so experts review them and log every adjustment (note 15).
  4. Put Nova's strongest titles where the audience is biggest, rather than matching ch4 title by title.
- **Honesty moment worth telling:** our first, simpler analysis (EDA) suggested counter-programming halves the loss. A more rigorous test didn't confirm it, so we dropped the claim. It shows the team checks its own findings.
- **Limits:** ch4 only; based on what aired, not what was announced (note 17); moving a specific film needs phase 3 (notes 18, 20).
- **Suggested line:** "We can see a strong competitor night coming a week ahead, and our forecast already prices it in. Chasing ch4 title by title doesn't pay; putting our strongest titles in our biggest slots does."

### 6. Competitor programming helps scheduling, not forecasting *(medium priority)*

- **Point:** adding competitors' programmes didn't improve the forecast, so the model leaves them out; rival information is used only for the check-schedule flag (note 30). Their effect is real but small: a strong ch4 slot costs Nova ~1.5 pts whatever Nova airs, and the forecast already absorbs most of it. We found **no evidence** that counter-programming (matching ch4 title by title) earns anything extra; Nova's own title choice matters more (~3.7 pts). See `03_business.ipynb` §6.
- **Discuss with Programming:** measuring the effect of schedule choices needs planned schedule tests, not just historical data (note 16).

### 17. Competitor schedules: how and when are they disclosed? *(high priority)*

- **Point:** our data shows only what competitors actually *aired*, not what they *announced* or when. To react to a competitor's schedule, we need to know what is known, and how reliably, at the moment we decide. (Questions about *our own* schedule timing are in notes 26 and 29.)
- **Ask:**
  - How are channel schedules distributed and disclosed (EPG feeds, press listings, agencies such as ATO–Nielsen or the TV guides)?
  - How far in advance do competitors disclose their schedule, and how final is it 7 days ahead?
  - How often does what actually airs differ from the first announcement? Do competitors change late on purpose to counter us?
  - Do historical *announced* schedules exist (snapshots with dates), so we can compare announced vs aired? If not, start collecting them now.

### 16. Programming: title names and willingness to run planned schedule tests *(medium priority)*

- **Point:** what Nova airs matters far more than what competitors air. Recurring titles range from about −3 to +4 pts against their slot, and the ranking is stable (r ≈ 0.84). Proving the effect of a schedule choice takes time: a 1-pt effect would need more than a year of evenings per option; a 3-pt effect ~40–55 evenings.
- **Ask Programming:**
  - Can we get programme names and IDs? The data only has codes, so the title scorecard is anonymous for now.
  - Would you run planned schedule tests for big decisions (e.g. title A vs B in a slot, alternating on comparable evenings)?
  - Which upcoming scheduling decisions matter most, so tests target them first?

### 19. Is a rescheduling tool worth building? Size the decision first *(medium priority)*

- **Point:** a strong ch4 slot costs Nova ~1.5 pts, in about 1 of 7 Nova slots. Rescheduling can recover only part of that. Nova's own title choice is worth more (~3.7 pts), so a what-if tool for *our own* schedule options likely pays off before a competitor-response tool.
- **Proposal:** no separate model. One shared audience forecast, plus a decision layer on top (what-if, then optimisation), in phase 3.
- **Ask Programming:**
  - How often do you actually reschedule after a competitor announcement, and how late?
  - Which constraints limit moves (rights windows, promotion already running, ads already sold)?
  - Would you use a tool that ranks your schedule options by expected audience?

### 20. Phase 3: a rescheduling tool. Why not now, what we need, and the plan *(high priority)*

- **Why not now: history can't prove what a schedule move would gain.** Schedulers put their best films in the best slots on purpose. So when 21:00 does better than 23:00, history can't tell whether *the slot* or *the films chosen for it* made the difference. A tool built on history alone would likely overpromise gains from moves.
  - **One-liner for the deck:** "History tells us where our best films ended up, not what they'd have done elsewhere. To recommend schedule moves, we need a few planned tests."
- **Sensitive topic, handle with care:** never suggest "deliberately airing worse films in prime time". Frame it as **low-risk planned comparisons**:
  - swap the order of two titles of *similar* expected strength (no expected loss);
  - test in shoulder slots, weaker days or the summer low season, not on the most valuable nights;
  - keep tests small and time-limited; the model as yardstick makes them ~25% cheaper (§5.3 of `03_business`);
  - Programming chooses and approves every test; any audience cost is estimated upfront and stays small.
- **Use "natural experiments" first: ask about past evenings where a weaker title aired in a strong slot for reasons unrelated to its expected audience.** Examples: nothing better in the repertoire at the time, rights expiring or arriving late, a cancelled or pulled programme, a sport overrun, breaking news. These act like unplanned tests and cost nothing.
  - **Ask:** can forecast experts identify such evenings, and is there a log of schedule changes *with reasons*?
  - **Caveat:** it only works if the reason was truly unrelated to the expected audience. "We put a weak film there because it was a weak night anyway" doesn't count. There may also be only a few such cases, so they complement planned tests rather than replace them.
- **Ask for the data phase 3 needs:**
  - Announced competitor schedules with dates (note 17).
  - Nova's own schedule history: planned vs aired, and late changes.
  - Scheduling constraints: rights windows, running promotions, ads already sold, series continuity.
  - Viewer numbers and prices to express gains in money (note 1).
- **Ask for people and process:**
  - A Programming owner for the tool.
  - Agreement to run planned schedule tests for big decisions: ~40–55 evenings per option (note 16).
  - Answers on how often rescheduling happens and what limits it (note 19).
- **My plan:**
  1. **What-if forecast for Nova's own options** ("title A or B in this slot?"), using the same shared audience forecast. This is the biggest lever (~3.7 pts).
  2. **Evidence on true effects**, in this order: first *natural experiments* from past forced schedule changes (free), then small, low-risk *planned comparisons* approved by Programming. That way the tool's recommendations rest on proof, not on past scheduler choices.
  3. **Test whether a single competitor-strength signal** (instead of raw competitor columns) adds accuracy to the shared forecast, validated on announced schedules. Until it does, rival information stays in the check-schedule flag only.
  4. **Shadow mode:** the tool recommends, forecast experts decide, and we compare outcomes before anyone relies on it.
  5. **Optimisation** (suggested schedules) only after steps 1–4 prove reliable.
- **Timing and effort:** the roadmap places this in months 10–18, paced mainly by tests and data collection; ~1 data scientist + 1 data engineer, with part-time Programming input.

---

## For forecast experts (special events)

### 15. Who does what: the model handles regular patterns, experts handle special occasions *(high priority)*

- **Assumption (current view):** the model reliably catches *systematic* patterns: weekday, time, season, recurring titles and position in programme. Business expertise matters most for **special occasions**: something exceptional on Nova (e.g. Český slavík, ~50% share in 2026), a major sport event, or something exceptional on a competitor.
- **Evidence:** the biggest misses in the backtest are one-offs. Examples include a Czech comedy at 56% vs ~20% expected, and an unexplained drop to 11% vs ~27%. There's too little history of such events for the model to learn them (notes 7, 12).
- **Proposal:** experts review and adjust the model's forecast **only for slots with a review-forecast flag** (special events, new titles, wide uncertainty). Everything regular runs on the model. That focuses expert time where it adds most value.
- **Log every expert adjustment:** what was changed, by whom, why (a reason code), and what actually happened. Experts can be wrong too. Within a few months this shows where expert input really adds value. The model still trains only on actual results, never on expert-corrected numbers; the **reason codes** ("big match", "rival premiere") can later become model inputs for special events.
- **Suggested line:** "The model takes care of the regular week; your experts focus on the exceptional nights. We record every adjustment, so within a few months we'll know exactly where expert judgement adds the most."
- **Ask:**
  - Does event data or analytics already exist (own specials, sport rights, competitors' big events)? Ideally with a long history.
  - How far ahead are such events known?
  - Who should own the review-forecast flags (note 30)?

### 7. Big events and surprise hits need a human override *(medium priority)*

- **Point:** the largest misses are mostly under-predicted hits, the costly direction for Sales. The model can't know about one-off events.
- **Proposal:** the system raises a **review-forecast flag** on special-event slots (from the events calendar and the schedule), and forecast experts adjust the forecast there.
- **Discuss:** should forecast experts also be able to add a review-forecast flag themselves, e.g. for events missing from the calendar?

---

## For IT and data owners

### 25. Is the ad-break plan fixed a week ahead? *(high priority)*

- **Point:** each row in our data is an **ad break**, not a programme. `f_1` is the break's position inside the programme, and it's the input the model can least do without. So the forecast needs the **ad-break plan** (which breaks, at what times, in which programme) at D−7. That plan likely comes from the sales/traffic system, not from the public TV listings.
- **Ask:**
  - Who owns the break plan, and which system holds it?
  - How final is it 7 days ahead? How often do breaks move, split or get dropped?
  - Is the 15–54 share delivered per break by the ratings provider, or do we derive it?

### 24. System design: dependencies to agree with IT and data owners *(medium priority)*

- **Point:** the system design assumes a **daily** run each morning after the overnight audience share arrives, with the forecast frozen at D−7 for Sales, on Azure (Data Factory, Data Lake, Databricks, Azure SQL, Power BI).
- **Ask:**
  - When does the ATO–Nielsen overnight audience share arrive, and how often is it revised?
  - Where should forecasts land: the ad-sales/booking system, a dashboard, or both?
  - Who is the technical owner day to day? (Business owners: notes 30, 31.)
  - Which existing platform parts can we reuse (data warehouse, scheduler, BI tool)?

### 12. Which extra data would improve the forecast most? *(medium priority)*

- **Point:** more model tuning gives small gains. Bigger gains need information the data doesn't have.
- **Ask:**
  - Is there a calendar of special events (sport, finals, live shows, premieres)?
  - Are on-air promotion and marketing plans available a week ahead?
  - (Schedule timing and late changes: notes 17, 26, 29.)

### 5. When are the programme descriptors filled in? *(low priority)*

- **Point:** for a forecast a week ahead, we may only use what is known a week ahead. Rating/votes-like fields (f_7, f_8) may be snapshots taken later.
- **Checked:** removing f_7/f_8 (or all of f_5–f_8) leaves Nova's result unchanged (−24%, 13/13 months). So the headline doesn't depend on them.
- **Ask:**
  - When are f_5–f_8 refreshed?
  - What do f_9 (a yes/no flag) and f_12 mean?

### 4. Is channel 3 really TV Nova? What are channels 9 and 54? *(low priority)*

- **Assumption:** ch3 = TV Nova, based on its level matching the public ATO–Nielsen prime-time figures (~22–23%). Ch4 is the main competitor.
- **Ask:** please confirm all four channel identities.

### 8. Data gaps *(low priority)*

- **Point:** ch4 and ch9 have missing periods in autumn 2023.
- **Ask:** is this a known data-delivery problem, and can it be backfilled?

### 3. What exactly is the "3-month baseline"? *(low priority)*

- **Assumption:** it is a rolling ~91-day average of actual share per channel and quarter-hour, ignoring the weekday. We rebuilt it almost exactly (correlation 0.99).
- **Point:** it appears to include the same day's result, so it's slightly flattered. Used honestly a week ahead, it misses by 5.2 pts instead of 5.0 (R² 0.27 instead of 0.32). This is minor and doesn't change the conclusion.
- **How we present it:** headline −24% against the column as given (conservative); footnote −27% like-for-like.
- **Ask (only if time allows):** how is it defined officially, and does it include the current day? If confirmed, −27% can become the headline.
