# Key messages for the executive presentation (draft for review)

**Audience:** top management (CFO, CIO, COO; to confirm against the brief, which names CFO, Director of Programming and Director of Sales).

**What we want from the meeting:**
- They understand the whole business process we propose, and tell us where it doesn't match reality (risks, blind spots).
- They trust a data-driven approach, based on a few high-level numbers.
- They see a team with expertise and a confident plan.
- They approve the high-level process changes.
- They commit Sales, Programming and IT support: named owners, forecast experts' time, data access by a date.
- They see we start quickly with low-hanging fruit, inside a clear long-term vision.

---

## The messages

| # | Original note (lightly edited) | Message | Proof point | Supports which ask |
|---|---|---|---|---|
| 1 | If the current process relies on no data, or only on a 3-month moving average, there is already evidence that a data-driven approach will improve the share forecast, so we sell more accurately and don't miss opportunities. | **If today's forecast relies on little data, or only on the 3-month average, there is already evidence that a data-driven approach sells more accurately and misses fewer opportunities.** We'll prove it against your forecast experts within weeks. | Model beats the 3-month benchmark: typical miss −24%, better in 13 of 13 months | Blind comparison with Sales |
| 2 | Show that a data-driven approach increases accuracy, and therefore money, with a simple high-level example based on the POC model. It doesn't need to be 100% accurate or based on the current model; a high-level indication is good enough. | **Better accuracy means real money.** For every 100 CZK lost today to missed audience, we would lose about 40; total selling cost (missed audience plus make-goods) falls by about a third. | Backtest at 3:1: undersold audience −60%, total cost −38%. No koruna figure until we have prices and viewer numbers | Viewer numbers and prices |
| 3 | The simple POC model already shows good results. A fine-tuned model will bring even more. | **A simple proof of concept already gives good results. With a refined process and more of the data your teams already use, we expect it to get even better.** | Limited data used so far; the biggest misses are one-off events the data can't see | Process review and data access |
| 4 | We can start quickly: go live with the first model and process changes within weeks. Set up tracking, monitoring and validation, so we have evidence of how good the process is from the start. | **We can start within weeks, once we have data access, and measure from day one.** | Every forecast, expert adjustment and result is stored (forecast ledger) | Data access: daily audience feed, ad-break plan |
| 5 | We can run validation and accuracy checks with stakeholders regularly, translating model accuracy into real money. | **We check accuracy with you regularly and translate it into money.** | Monthly review: accuracy, make-goods, missed audience | Named owners in Sales and Programming |
| 6 | We will fine-tune the model and the process over time, based on data evidence. | **We improve the model and the process step by step, only on evidence.** A new model goes live only if it beats the current one. | Gated monthly retrain, fallback to the benchmark | — |
| 7 | We can do many things in parallel: improve the phase 1 model, set up tracking and validation, start work on later-phase items, and so speed up the whole programme. | **We move fast by working in parallel where it costs the business no extra time.** | Parallel tracks: collect announced competitor schedules; find past forced schedule changes; build the money view | — |
| 8 | We will move on to Programming process changes after a successful phase 1. | **Programming changes come after a successful phase 1, but Programming gets useful insight now.** | Title choice is the biggest lever (~3.7 pts); title scorecard and ad-break placement available today | Programming owner; title names |
| 9 | The long-term vision covers not only a better audience share forecast for the final schedule, but also a module that reacts to competitors' schedules and the changes they make to them. | **Long-term vision: help Programming choose the best option for our own schedule ("title A or B in this slot?"). Competitors' schedules and their changes are one input to that choice, because what we air moves our share more than what they air.** | Our own title choice ~3.7 pts vs a strong rival ~1.5 pts; matching rivals title by title showed no extra gain; schedule advice needs planned tests first | Planned schedule tests (later) |

## Optional additions (to decide)

| # | Message | Why it matters for this audience | Proof point |
|---|---|---|---|
| 10 | **Underselling costs more than overselling, so we deliberately sell a little above the forecast, and you choose how far.** | It's a management decision for the CFO, and the best low-hanging fruit: about half the saving needs no ML | At 3:1: about −19% cost from selling above the forecast alone, about −38% together with the model; the gain holds at every ratio (1:1 to 5:1) |
| 11 | **Low risk: nobody sells on the model until it's proven, and we can always fall back.** | Answers "what if it's wrong?" before anyone asks; a small, controlled downside speeds up approval | Blind shadow mode → A/B test on part of the inventory → go-live; automatic fallback to the 3-month benchmark if accuracy drops |
| 12 | **Experts stay in charge of the exceptional nights; the model takes over the routine.** | For the COO: frames the change as freeing expert time, not replacing experts | Biggest misses are one-off events; experts review only review-flagged slots; every adjustment is logged so we see where they add most |
| 13 | **Built on standard Azure, scaling to the full data without a redesign.** | For the CIO: no exotic technology; only the forecast core is built in-house | Data Factory, Data Lake, Databricks, Azure SQL, Power BI; a bigger feed means more compute, not a redesign. Could fold into message 4 |
| 14 | **One forecast for Sales and Programming: one version of the truth.** | For the COO: the teams stop working from different numbers; phase 3 builds on the same forecast | Same forecast feeds the selling level and the check-schedule flags. Could fold into message 8 |
| 15 | **What it can't do yet, and how we'll get there.** | Naming our own limits builds credibility; best as one slide, not a headline | No schedule-move advice before planned tests; big one-off events still need experts. Could fold into message 9 |

## Points to handle with care

- **The current process is unknown:** never call the 3-month average "what you do today".
- **Forecast experts' role changes:** they review only flagged slots. Frame it as freeing expert time for the exceptional nights, not as replacing them.
- **Show the risks ourselves:** data access, adoption, and a possibly smaller gain against forecast experts than against the benchmark.
- **Built-in questions for their opinion (2–3 in the deck):** e.g. after the process: "Where does this not match how your teams work today?"
