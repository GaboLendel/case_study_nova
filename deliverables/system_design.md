# Nova audience forecast: system design

Nov 29, 2026 · @lendelg

*Local copy. The main version, with the drawn diagrams, is the online doc: https://claude.ai/artifact/PVC4Rz1K8VVKMWJnkhtDFW*

A daily batch system forecasts TV Nova's 15–54 audience share for every ad break one to two weeks ahead. The data we were given is a sample; the system is built to take the full feed (all channels, target groups and years of history) by adding compute, not by redesign. It gives Sales a selling level per slot and gives Programming **check-schedule flags** and a title scorecard. Forecast experts (whoever makes the audience forecast today; their team is still to be confirmed) review only slots with a **review-forecast flag**, and every forecast is checked against the share actually achieved.

## Business process

### Phase 1: start with the forecast for Sales

*(Text version of the phase 1 diagram.)*

```
Data we receive ──> DAILY FORECAST ──> Freeze at D−7 ──> Sales sells
(PAST: actual share;  (selling level,     (experts adjust      (at the selling
 FUTURE: schedules,    review flags raised) review-flagged slots)  level, set for 3:1)
                            ▲                                        │
                 retrain monthly, only if better                     ▼
Blind expert view ──> Forecast ledger ◄────── every result ────── Score at D+1
(during the proof)    (every version kept)                       (vs actual share and benchmark)

How we start:  1. Blind shadow mode (about 4 weeks, vs experts) ──> 2. Short A/B test (oversold + missed audience, A vs B) ──> 3. Go-live, regular slots first
```

Phase 1 changes only how the audience is forecast for selling, so it can start quickly. Programming keeps planning as today; the system adds one daily forecast with a selling level; forecast experts adjust only slots with a review-forecast flag; Sales sells on the number frozen at D−7. Every result is scored and stored, and the first weeks double as the proof: blind shadow mode, then a short A/B test, then go-live.

### Long-term vision: the full process (phases 2–3)

*(Text version of the swimlane diagram.)*

| Team | Up to D−7: plan | D−7: freeze, sell | D airs, D+1 score | Monthly review |
| --- | --- | --- | --- | --- |
| **Programming** | Set the plan: titles, ad breaks, for each day D. **Check schedule:** on a check-schedule flag (strong rival slot), keep or swap a title (re-plan loops back into the plan) | | | Title and slot lessons |
| **Forecast system** | Daily forecast: selling level, both flags raised (review forecast, check schedule) | **Freeze at D−7:** the number Sales sells on | Score at D+1: vs actual share and the benchmark | Retrain monthly, only if better |
| **Forecast experts** | **Review forecast:** only review-flagged slots; log each change (feeds the freeze) | | | Keep reviews only where they help |
| **Sales** | | Sales sells: at selling level (set for 3:1) | Settle: under-delivery → make-goods | Confirm the cost dial (3:1 today) |

Programming sets the plan; the system forecasts every morning and raises two kinds of flag. A **review-forecast flag** tells forecast experts the model may be weak for a slot (special event, new title, wide uncertainty range); they check the number, adjust it if needed and log why. A **check-schedule flag** tells Programming a slot faces a strong rival title; it is for information and never a reason to adjust the forecast, which already includes most of the rival's effect. At D−7 the forecast is frozen and Sales sells on it. After the slot airs, results are scored, under-delivery is settled with make-goods, and a monthly review decides what changes.

**When a competitor publishes its schedule,** the system raises a check-schedule flag on strong rival slots (visible a week ahead, ~1.5 pts) and Programming decides whether to swap in a stronger title; a re-plan simply flows into the next morning's forecast. In phase 2 that decision rests on judgement and the title scorecard; phase 3 adds what-if forecasts.

## Technical architecture

*(Text version of the diagram.)*

```
SOURCES                         DAILY PIPELINE (automatic, each morning)               USERS
TV ratings (15–54, all 4    ─┐                                                    ┌─> Sales (selling level per slot)
  channels, every break)     │                                                    │
FUTURE Programme schedules   ├─> Data checks ─> Inputs as known at D−7 ─> Forecast ┼─> Programming (check-schedule flags)
FUTURE Ad-break plan (Nova) │                                             model  │
PAST/FUTURE Titles, events ─┘                                                    └─> Expert review (review-forecast flags) ─> Sales
                                      ▲                                                          │
                                      └──── Monitoring (actuals vs forecasts) ── gates monthly retrain ◄┘
```

Sources marked **PAST** are what actually happened (the share each ad break achieved, title history); sources marked **FUTURE** are plans for the days being forecast (schedules, the ad-break plan, event dates). Everything in the middle runs automatically each morning. People act only on the right: Programming on check-schedule flags, forecast experts only on review-forecast flags, and their adjustments flow to Sales. The actual share flows back into monitoring, which gates the monthly retrain.

## Daily run

One scheduled job runs each morning after the overnight audience share arrives. Our sample is small (four channels, about 18,000 ad breaks), but the real feed covers every channel, target group and year of history, so the job runs on Databricks (Spark): a bigger feed means more compute, not a redesign.

1. **Load and check data.** *Past:* yesterday's actual audience share (the official 15–54 share per ad break for all channels, measured by Nielsen for ATO, the Czech TV industry body), which also extends the history the model learns from, and title details. *Future:* the schedules Nova and its competitors plan to air, Nova's ad-break plan and the events calendar. Stop and alert if anything is missing.
2. **Build inputs as known a week ahead:** every input is taken as it stood at least 7 days before the slot (the 7-day rule), so the forecast never uses information that would not exist at selling time.
3. **Forecast the next 7–14 days, per slot:** a middle forecast; a **selling level** set a little above the most likely audience, so that at the 3:1 cost ratio the slot falls short of it about 3 times in 4 (a make-good is owed) and beats it about 1 time in 4; an uncertainty range; two kinds of flag (a **review-forecast flag** for forecast experts: special event, new title, wide uncertainty range; a **check-schedule flag** for Programming: strong rival slot); and **the two or three main reasons behind the number** in plain words (e.g. "late in the programme: +2.6 pts; title usually beats its slot"), so forecast experts can check a forecast instead of taking it on faith.
4. **Publish, review, score:** forecasts go to Sales' planning system and Programming's dashboard, frozen at D−7; forecast experts' changes are logged; yesterday is scored against the actual share and the benchmark.

Once a month the model is retrained and recalibrated (step 3's selling level is re-tuned so the slot still falls short of it about 3 times in 4).

## Key design choices

| Decision | Choice | Why |
| --- | --- | --- |
| Batch or real-time | Daily batch | Ads are sold and schedules set days ahead |
| What the model predicts | The correction to the 7-day-old 3-month average | Familiar anchor; the model adds weekday, season, title history and position in programme (−24% typical miss in the backtest) |
| Model and inputs | Gradient-boosted trees on calendar, baseline, programme position and title record, all as known at D−7 | Accurate on mixed tables, cheap, explainable per input; no information that won't exist at selling time |
| Output for Sales | Middle forecast **and** a selling level above it | Underselling costs more than make-goods; the level follows the agreed cost ratio: at 3:1 the slot falls a bit short of it about 3 times in 4 |
| Flags | Two types from a rules layer after the forecast, no separate model: **review forecast** → forecast experts (special event from the calendar, new title, wide uncertainty range); **check schedule** → Programming (rival title in its top 20% track record) | Different owners and actions. A strong rival slot is already priced into the forecast, so forecast experts must not adjust for it again; thresholds are set by the business |
| Special events | Review-forecast flag; experts adjust, every change logged | Too rare to learn; the log shows where experts add value |
| One forecast for all | Sales and Programming use the same numbers | One version of the truth; the phase 3 scheduling layer builds on it rather than a second model |
| Platform (Azure) | Data Factory loads data and runs the daily job; Data Lake keeps raw data and D−7 snapshots; Databricks trains and scores, with MLflow as model registry; results land in Azure SQL for the sales system and Power BI; Azure Monitor sends alerts | Standard managed parts; we build only the forecast core, which depends on Nova's own data and decisions |

## What we leave out, and why

- **Real-time scoring:** no decision needs a forecast faster than once a day.
- **Deep learning, for now:** gradient-boosted trees are the standard for table-shaped data and stay fast at far larger volumes; we revisit once the full feed shows patterns they miss.
- **Competitor inputs and film-database votes in the forecast:** tested, no accuracy gain; they add data dependencies and risk using information not known a week ahead.
- **An automatic schedule optimiser:** history can't separate a slot's effect from a title's, so moves are not recommended until phase 3 tests support them.
- **Forecasts for competitor channels or other age groups:** not needed for Nova's selling and scheduling decisions yet.
- **Streaming and real-time infrastructure:** a daily cadence doesn't need it; Spark batch jobs on Databricks cover the full-feed volume.

## Monitoring and safeguards

| Check | Threshold (starting point) | Action |
| --- | --- | --- |
| Daily run fails or data is late | Job not finished by the agreed morning cut-off | Keep the last good forecast, marked stale; alert Sales and the owner |
| Data completeness | Any channel, day or schedule missing (as for ch4 and ch9 in autumn 2023) | Block publishing for affected slots; alert the data owner |
| Accuracy vs the 3-month benchmark | Model loses to it 2 weeks in a row, or over a month | Investigate; fall back to the benchmark plus buffer if not fixed |
| Selling-level calibration | Over a month, the slot falls short of the selling level in fewer than 7 or more than 8 slots out of 10 (target at 3:1: about 3 in 4) | Recalibrate the selling level |
| Input drift | Share of new titles, genres or unusual schedules well above normal | Raise review-forecast flags (low confidence); review before the monthly retrain |
| Expert adjustments | Logged adjustments vs outcomes, reviewed monthly | Keep reviews only for slot types where experts beat the model |
| Retraining gate | New model must beat the old model and the benchmark on the latest unseen months | Otherwise keep the current model |

**Forecast ledger.** For every slot the system stores, with the time it was made and the test arm: the model forecast and selling level; the model plus any expert adjustment, with a reason code; the experts' own blind forecast (during the proof); the 3-month benchmark; and the actual result, make-goods and revenue. Any number Sales sold on can be traced and reproduced, and the ledger shows exactly where experts add value. **The model trains only on actual results**, never on expert-corrected numbers, so it learns audience behaviour rather than expert habits; the experts' reason codes can later become inputs for special events.

## Priorities and rollout

1. **Phase 1, must have before anyone sells on it:** data feeds and checks, D−7 snapshots, the forecast with selling level and reasons, the frozen hand-off to Sales, daily scoring, the stale-forecast fallback and the forecast ledger. Then prove it in two steps. **(a) Blind shadow mode (about 4 weeks):** the backtest already proves the gain over the 3-month benchmark, so this step only compares the model with the experts' own blind numbers, which history doesn't contain, and checks the daily run end to end. It stops as soon as the result is clear: a gain the size of the backtest's shows within about 2–3 weeks, while a gap half that size would take about 8. If past expert forecasts exist, we compare against them right away and keep only a 2-week check of the live run. **(b) A short A/B test:** for a few weeks the inventory is split at random, by campaign or by whole day, into group A sold on the model and group B sold on expert judgement. For each group we calculate the **oversold audience** (promised but not delivered, settled with make-goods), the **missed audience opportunity** (delivered but not sold) and the revenue, so the difference is measured in money. Then **go-live for regular slots.**
2. **Phase 2, Programming support:** check-schedule flags (strong rival slots) and the title scorecard for Programming, the calibration and drift dashboards, and results in money once viewer numbers and prices are available.
3. **Phase 3, scheduling support:** a what-if layer on the same forecast ("title A or B on Thursday 20:15?"), validated with natural experiments and small planned schedule comparisons before it recommends moves.

**Dependencies to agree first:** delivery time of overnight audience data; the ad-break plan and how final it is a week ahead; announced competitor schedules with dates; the meaning of the unlabelled title fields (f_9, f_12); viewer numbers and prices to express results in money; bookings and make-good history (not in today's data; needed to measure make-good cost); experts' blind forecasts and Sales' agreement to the A/B test; a named owner in Sales and in Programming.
