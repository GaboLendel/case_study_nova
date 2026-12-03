# Executive presentation: initial draft

**Audience:** CFO, Director of Programming and Director of Sales (as named in the brief). None has an ML background.
**Length:** 20 minutes, 12 main slides plus backlog slides for questions.
**Rule for numbers in the main part:** only numbers that can't be attacked: the backtest win rate (12 of 12 months of 2023), "about a quarter closer to the actual share", and one clearly labelled money illustration. Everything detailed goes to the backlog.

**Forecast experts** = whoever makes the audience forecast today; their team (Sales, Programming or a research team) is confirmed in the process workshops.

Key messages (KM) refer to [key_messages.md](key_messages.md): 1–9 main, 10–15 optional.

---

## Main part

### Slide 1. Title (0:30)

**A better audience forecast**
Sell advertising more accurately, miss fewer opportunities, and give Programming one shared view of the audience to plan with. The process, the plan and what we need from you.
Proposal for discussion · Gabriel Lendel · December 2026

*Speaker note:* one sentence on why we're here: we want your view on the process, your approval of phases 0–1 and your teams' support.

---

### Slide 2. What we ask from you today (1:00)

- **Understand** the process we propose, and tell us where it doesn't match how your teams work.
- **Approve** phases 0–1: a forecast for Sales, proven before anyone sells on it.
- **Commit** support: named owners in Sales and Programming, forecast experts' time, data access from IT.

*Speaker note:* set expectations: decisions are on the last slide; detail is in the backlog if you want it.

---

### Slide 3. The opportunity: data already does better (KM 1, 3) (2:00)

**Headline:** Data already beats the 3-month average.

- **Big number: 12 of 12** months of 2023 better, one week ahead: summer, the autumn season start and Christmas included.
- **We already built it:** a data-driven proof-of-concept (ML) model, trained on Nova's history and tested one week ahead on months it never saw.
- The model lands **about a quarter closer** to the actual share than the 3-month average does.*
- **It knows the week.** In Nova's best hours, 18:00–20:00, weekdays draw ~31% and weekends ~21%, but the 3-month average expects ~28% for both. Here the miss is **41% smaller**.
- Not yet compared with your experts: that comes first (slide 7).

*\* Average gap between forecast and actual share, all Nova slots, one week ahead: model 3.8 share points, 3-month average 5.0 (−24%). Backtest of our proof-of-concept model, Jan 2023 – Jan 2024, on months it never saw.*

*Speaker note:* never call the 3-month average "what you do today". Open by saying this is the first time we show the proof-of-concept model: everything on this slide comes from testing it honestly, one week ahead, on months it never saw. Why 12 of 12 matters: the test covers all of 2023, and the model wins in every month (and in the first two weeks of 2024, where the data ends), so the gain is not a seasonal fluke. Don't claim it is immune to seasonality: we tested one year, and accuracy still varies by month. Weekday point (EDA §1.7, model §6): the 3-month average gives Saturday the audience of Monday; weekday early evenings are under-forecast by ~3 pts, weekend early evenings over-forecast by up to ~8 pts. The model's gain is largest there (−41% in 18:00–20:00; weekends −28%, weekdays −22%). Ask: **"How are audience forecasts made today, and by whom?"** (built-in question 1)

---

### Slide 4. Why it matters in money (KM 2, 10) (2:00)

**Headline:** A better forecast cuts losses whichever mistake costs more, and you set the dial.

- Two ways to lose money on every slot: **oversold** (promised audience not delivered → make-goods) and **missed opportunity** (audience delivered but not sold).
- A better forecast reduces both. Selling a little above the forecast reduces the expensive one.
- **Illustration:** for every 100 CZK the 3-month average loses to forecast errors, the model loses about 60.
- Note under the illustration: *Backtest of our proof-of-concept model on Nova slots, Jan 2023 – Jan 2024: selling at the model's 3:1 level vs selling on the 3-month average as is. The 3:1 cost ratio is an assumption; the model is cheaper at every ratio we tried. The A/B test (slide 7) measures it in real koruna.*

*Speaker note:* how 100 → 60 is built (03_business §2): cost per slot = 3 × undersold + 1 × oversold, in share points. 3-month average: 3 × 2.55 + 2.47 = 10.1; model at its 75% level: 3 × 0.96 + 3.37 = 6.3; that is −38%. Padding the average alone gives −19%; the model at the middle alone −23%. So about half of this gain needs no ML: it's a management decision about how far above the forecast to sell. CFO owns the dial. Name the trade-off before Sales does: at 3:1, make-goods are owed in ~7 slots in 10 instead of 5 (volume 2.5 → 3.4 pts per slot), while unsold audience falls ~60%. If make-goods turn out to be the more expensive mistake, the dial works the other way: sell a little below the forecast. Callout on the slide: *Your decision: how far above the forecast we sell. Selling higher means more make-goods (about 7 slots in 10 instead of 5) but much less unsold audience.* Ask: **"How much worse is underselling than a make-good for us: 2×, 3×, 5×?"**

---

### Slide 5. Phase 1: what changes, starting with Sales (KM 4, 12) (2:30)

**Headline:** Phase 1 changes only how audience is forecast for selling. Programming keeps planning as today.

```
Data we receive ──> DAILY FORECAST ──> Freeze at D−7 ──> Sales sells
(PAST: actual share;  (selling level,     (experts adjust      (at the selling
 FUTURE: schedules,    review flags raised) review-flagged slots)  level, set for 3:1)
                            ▲                                        │
                 retrain monthly, only if better                     ▼
Blind expert view ──> Forecast ledger ◄────── every result ────── Score at D+1
(during the proof)    (every version kept)                       (vs actual share and benchmark)
```

- One forecast every morning, with a selling level per slot.
- **Experts stay in charge of the exceptional nights; the model takes the routine.** Forecast experts review only slots the system flags (special events, new titles, uncertain slots), and every change is logged.
- Sales sells on the number frozen a week ahead.

*Speaker note:* frame the forecast experts' change as freeing expert time, not replacing them. Ask: **"Where does this not match how your teams work today?"** (built-in question 2)

---

### Slide 6. The full process: where each team plugs in (KM 8, 9, 14) (2:30)

**Headline:** One forecast for Sales and Programming.

Swimlane diagram (the long-term vision from the system design), one row per team, columns: up to D−7 plan · D−7 freeze, sell · D+1 score · monthly review.

```
               Up to D−7: plan                      D−7: freeze, sell   D+1: score        Monthly review
Programming    Set the plan ◄── Check schedule                                             Lessons (titles, slots)
                    │                ▲ check-schedule flag (dashed)
Forecast sys.  Daily forecast (selling level, ──> Freeze at D−7 ──> Score at D+1 ──> Retrain, only if better
               two kinds of flag)                     ▲    │
                    │ review-forecast flag (dashed)   │    │
Fcst. experts  Review flagged slots, log why ─────────┘    │
Sales                                              Sell at selling level   Settle make-goods   Confirm cost dial
```

- **Callout:** Programming is in from phase 0: it helps map how schedules, ad breaks and sales are fixed today, names an owner and gets the title scorecard. Schedule advice comes only after the proof.
- The swimlane table version is in backlog B11.

*Speaker note:* check-schedule flag → Programming keeps or swaps a title; the re-plan flows into the next morning's forecast. Information only, never a reason to adjust the forecast. Review-forecast flag → forecast experts adjust only flagged slots and log why. Both teams work from the same numbers. Why Programming is in from the start: we first need to map today's process with them: when competitors publish schedules and how final they are, how late our own schedule and ad breaks change, when sales are fixed. That decides where the forecast plugs in and whether D−7 is the right freeze.

---

### Slide 7. Low risk: proven before anyone sells on it (KM 11) (2:00)

**Headline:** Nobody sells on the model until it's proven, and we can always fall back.

```
1. Blind shadow mode ──> 2. Short A/B test ──────────────────> 3. Go-live
   ~4 weeks: model vs      part of inventory sold on the model,   regular slots first
   experts' blind numbers  part on expert judgement; oversold,
                           missed audience and revenue per group
```

- Step 1 costs the business nothing: no sale depends on it.
- Step 2 measures the difference **in real money**, on part of the inventory only.
- If accuracy drops at any time, the system falls back to the 3-month average plus a buffer.

*Speaker note:* this is a real go/no-go. If the model doesn't beat the experts, we say so.

---

### Slide 8. Measured from day one, improved on evidence (KM 5, 6) (1:30)

**Headline:** We check accuracy with you every month, in money, and change things only on evidence.

- **Monthly review with Sales and Programming:** accuracy, make-goods, missed audience.
- **A new model goes live only if it beats the current one** on the latest months.
- **The forecast ledger** shows where experts add most, so reviews focus where they help.
- Automatic alerts if data is late or accuracy drops.

---

### Slide 9. Roadmap: a first indication within 4 weeks of shadow mode (KM 7) (2:00)

| Phase | When | What we deliver | Gate to the next phase |
| --- | --- | --- | --- |
| **0. Set-up** | Month 1 | Map today's process with Sales and Programming; daily data access; named owners | Forecast plugs in at the right point; data arrives every morning |
| **1. Forecast for Sales** | Months 2–3 | About 4 weeks of blind shadow mode (first indication), then a short A/B test | Beats experts and benchmark; A/B test shows the money → go-live |
| **2. Programming support** | Months 4–9 | Title scorecard, check-schedule flags, ad-break guidance | Programming uses it in weekly planning |
| **3. Scheduling what-if** | Months 10–18 | "Title A or B in this slot?", checked against planned tests | What-if matches test results before it recommends moves |

*Timings are indicative and confirmed at the end of phase 0.*

- **In parallel, at no extra time for the business:** improve the model, track results, collect competitor schedules.
- **Our core team:** ML tech lead, data scientist, data/ML engineer (Azure), data analyst.
- **What we ask from your teams (part-time):** Sales: a product owner, e.g. a sales or yield manager. Programming: a scheduler as counterpart. Forecast experts: two or three, for blind forecasts and flag reviews.

*Speaker note:* the first indication comes after about 4 weeks of blind shadow mode (sooner if past expert forecasts exist); the money proof follows in the A/B test.

---

### Slide 10. How it runs: already designed (KM 4, 13) (1:00)

**Headline:** Standard Azure services; we build only the forecast.

```
SOURCES                         DAILY PIPELINE (automatic, each morning)               USERS
PAST Audience share (15–54, ─┐                                                    ┌─> Sales (selling level per slot)
  all 4 channels, every break)│                                                   │
FUTURE Programme schedules   ├─> Data checks ─> Inputs as known at D−7 ─> Forecast ┼─> Programming (check-schedule flags)
FUTURE Ad-break plan (Nova)  │                                             model  │
PAST/FUTURE Titles, events  ─┘                                                    └─> Expert review (review-forecast flags) ─> Sales
                                      ▲                                                          │
                                      └──── Monitoring (actuals vs forecasts) ── gates monthly retrain ◄┘
```

**Who gets what, and where** (the right-hand column on the slide):
- **Sales:** selling level per slot, in the booking system, frozen at D−7.
- **Programming:** check-schedule flags, on a Power BI dashboard.
- **Forecast experts:** review flags on the same dashboard; their adjustments flow on to Sales.

*\* Agreed with your teams in phase 0: their planning system, a dashboard on top, or Excel as a first quick win.*

*Speaker note:* keep it to about a minute: the point is that the system is already thought through, not the technology. How the numbers reach people: each morning the selling level per slot lands in the ad-sales/booking system Sales already works in, so nobody has to open a new tool to sell; Programming and the forecast experts get a Power BI dashboard with the flags and the main reasons behind each number. Ask: **"Where should the numbers land for your teams: the booking system, a dashboard, or both?"** (confirmed in the phase 0 workshops; stakeholder note 24). Daily batch is enough; the full feed means more compute, not a redesign; every forecast, adjustment and result is stored. If asked: Data Factory, Data Lake, Databricks, Azure SQL, Power BI, Azure Monitor (backlog B5).

---

### Slide 11. Risks, and what it can't do yet (KM 15) (1:30)

| Risk | What we do |
| --- | --- |
| **We misread how schedules and sales are fixed today** | Map the process with Sales and Programming in phase 0, before building |
| **Data access** | Phase 0 gate; named data owners; no manual exports |
| **Trust and adoption** | Experts own the special slots; each forecast shows its main reasons |
| **Smaller gain against experts than against the benchmark** | That's why proof comes first: a real go/no-go |
| **Viewing habits shift** | Daily monitoring, gated retrain, fallback |

**What it can't do yet:** foresee one-off events (experts handle those), or recommend schedule moves (only after tests in phase 3).

*Speaker note:* ask: **"What risks or blind spots do you see that we've missed?"** (built-in question 3)

---

### Slide 12. Decisions and commitments we need today (1:00)

1. **Approve phases 0–1** and the core team.
2. **Map today's process together:** two workshops in month 1 with Sales and Programming on when schedules, ad breaks and sales are fixed.
3. **Agree how your teams receive the numbers:** in your planning system, a dashboard on top of it, or Excel as a quick first step.
4. **Name the owners:** a product owner in Sales and one in Programming.
5. **Programming:** start using the title scorecard now, and agree in principle to a few planned schedule tests in phase 3.
6. **Confirm the starting cost dial** (3:1 as the working assumption).
7. **Open data access:** ad-break plan, schedules, prices and booking history.
8. **Agree to the A/B test**, with part of the inventory sold on the model.

*Speaker note:* each decision maps to a person in the room: CFO for the cost dial and the A/B test; Director of Sales for the Sales owner, forecast experts' time and the A/B test; Director of Programming for the process workshops, the Programming owner, the title scorecard and later schedule tests. The workshops come first because they decide where the forecast plugs in and whether D−7 is the right freeze. Close (on the slide): we start within weeks of data access; a first indication after about 4 weeks of shadow mode; the money proof from the A/B test after that.

---

## Backlog slides (for questions)

### B1. Model results in detail
- Walk-forward backtest, Jan 2023 – Jan 2024, monthly retrain.
- Typical miss 3.8 vs 5.0 share points (−24%); better in 12 of 12 months of 2023 (and the first two weeks of 2024).
- A simple weekday average (no ML) gets about a third of the gain.
- Limits: still ~17% off in a typical slot; one-off events are missed.

### B2. The cost dial (1:1 to 5:1)
- At 3:1: total cost −38% vs the 3-month average, −23% vs a padded average; about half from selling above the forecast alone.
- Undersold audience falls by ~60%; make-goods rise to ~7 slots in 10 instead of 5 (about a third more make-good volume; each make-good about the same size).
- The gain holds at every ratio from 1:1 to 5:1. Koruna figures need prices and viewer numbers.

### B3. What drives Nova's share
- Calendar (weekday, season) matters most; then title track record and position in the programme.
- Our title choice moves share by about −3 to +4 points vs the slot; titles are consistent over time.
- Audience builds through a programme: breaks late in a programme do better.

### B4. Competitors
- A strong rival title costs Nova about 1.5 points, visible a week ahead and mostly already in the forecast.
- No evidence yet that counter-programming adds anything beyond that; schedule advice needs planned tests.
- Competitor inputs didn't improve the forecast, so they are left out of v1.

### B5. Architecture and design choices
- Azure: Data Factory, Data Lake (D−7 snapshots), Databricks with MLflow, Azure SQL, Power BI, Azure Monitor.
- Gradient-boosted trees; inputs as known 7 days ahead.
- Left out: real-time scoring, deep learning for now, an automatic schedule optimiser.

### B6. Two kinds of flag
- **Review-forecast flag** → forecast experts: special event, new title, wide uncertainty.
- **Check-schedule flag** → Programming: strong rival slot. Information only; never a reason to adjust the forecast.

### B7. Monitoring, safeguards and the forecast ledger
- Stale-forecast fallback, data completeness checks, accuracy vs benchmark, selling-level calibration, gated retrain.
- Ledger: model forecast, expert adjustment with reason, blind expert forecast, benchmark, actual, make-goods and revenue.

### B8. Team and build vs buy
- Core team (phases 0–1): ML tech lead, one data scientist, one data/ML engineer on Azure, one data analyst (accuracy and money views, monthly review numbers).
- From the business (part-time): Sales product owner (sales or yield manager); Programming scheduler as counterpart; two or three forecast experts for blind forecasts and flag reviews.
- Build the forecast core (depends on Nova's own data); buy the plumbing (managed Azure).
- One vendor comparison in phase 1 on the same shadow-mode test.

### B9. Dependencies to agree
- Delivery time of overnight audience data; how final the ad-break plan is a week ahead; announced competitor schedules; viewer numbers and prices; booking and make-good history; experts' blind forecasts.

### B10. Full risk table
- Adds late schedule changes (how often? before building anything) and wrong scheduling advice (no moves before phase 3 tests).

### B11. The full process, step by step (table version of slide 6)

| Team | Up to D−7: plan | D−7: freeze, sell | D airs, D+1 score | Monthly review |
| --- | --- | --- | --- | --- |
| **Programming** | Set the plan. **Check schedule:** on a strong rival slot, keep or swap a title | | | Title and slot lessons |
| **Forecast system** | Daily forecast: selling level, both flags raised | **Freeze at D−7** | Score vs actual share | Retrain, only if better |
| **Forecast experts** | **Review forecast:** only flagged slots; log each change | | | Keep reviews where they help |
| **Sales** | | Sells at the selling level | Settle: make-goods | Confirm the cost dial |

- **Vision:** help Programming choose the best option for our own schedule ("title A or B in this slot?"). Competitors' schedules and their changes are one input, because what we air moves our share more than what they air.
- Programming gets useful insight already now: which titles beat their slot, where in a programme to place ad breaks.

---

## Open points

- Confirm message 2's money illustration ("per 100 CZK, about 60").
- Optional messages 10–15: this draft uses 10 on slide 4, 11 on slide 7, 12 on slide 5, 13 on slide 10, 14 on slide 6 and 15 on slide 11.
