# Nova audience forecast: roadmap and strategy

Nov 30, 2026

*Local copy. The main version is the online doc: https://claude.ai/artifact/HMhjvHzSALDmk7eQstmF3g*

**Bottom line:** start by mapping today's process with Sales and Programming, then build one thing: a better audience forecast for Sales. A first indication comes after about 4 weeks of blind shadow mode against the experts, and the money proof from a short A/B test, before anything else is built. Programming is involved from phase 0; Programming tools and scheduling advice follow only once the proof is in. The team is small, the platform is standard Azure and built to scale to the full data feed, and the main risks are data access, trust and fitting the real process, not the model.

## Phases

*Timings are indicative and will be confirmed at the end of phase 0.*

| Phase | When | What we deliver | Gate to the next phase |
| --- | --- | --- | --- |
| **0. Set-up** | Month 1 | **Map today's process** with Sales and Programming (two workshops): when competitor schedules are known and how final they are, how late Nova's schedule and ad breaks change, when sales are fixed; daily access to audience share, Nova's ad-break plan and schedules; named owners in Sales and Programming; experts start writing down a blind forecast per slot (or share past ones, if they exist) | The forecast plugs in at the right point (D−7 confirmed or adjusted); data arrives every morning without manual work |
| **1. Forecast for Sales** | Months 2–3 | The daily forecast with a selling level, forecast ledger, monitoring; **blind shadow mode** (about 4 weeks, giving the first indication; sooner if past expert forecasts exist), then a **short A/B test**: group A sold on the model, group B on expert judgement, with oversold audience, missed audience opportunity and revenue calculated for each group | Beats both the experts and the 3-month benchmark in shadow mode; in the A/B test the model group has less oversold and missed audience, or more revenue → go-live for regular slots |
| **2. Programming support** | Months 4–9 | Title scorecard, check-schedule flags (strong rival slots), ad-break guidance; results in money once viewer numbers and prices are shared | Programming uses it in weekly planning; forecast accuracy holds after go-live |
| **3. Scheduling what-if** | Months 10–18 | "Title A or B in this slot?" forecasts, checked first against natural experiments, then small planned schedule tests | What-if forecasts match the test results before the tool recommends moves |

## Team

- **Core team (phases 0–1):** ML tech lead, one data scientist, one data/ML engineer on Azure, and one data analyst (accuracy and money views for Sales and Programming, the numbers for the monthly review).
- **From the business (part-time):** a product owner in Sales, e.g. a sales or yield manager (owns the cost dial and the A/B test); a scheduler in Programming as counterpart (process mapping, title scorecard, acts on check-schedule flags); and two or three forecast experts for the blind forecasts and the review-forecast flags.

## Build vs buy

- **Build the forecast core.** It depends on Nova's own data (ad-break plan, title history, expert knowledge) and it is small: training takes seconds.
- **Buy the plumbing.** Managed Azure services: Data Factory, Data Lake, Databricks with MLflow, Azure SQL, Power BI, Azure Monitor.
- **Vendor forecasting tools:** worth one comparison in phase 1, on the same shadow-mode test. A tool that can't use Nova's ad-break plan or show its accuracy against our benchmark is not an option.

## Top risks

| Risk | Why it matters | What we do |
| --- | --- | --- |
| **We misread today's process** | If schedules, ad breaks or sales are fixed at other times than we assume, the forecast arrives at the wrong moment | Map the process with Sales and Programming in phase 0, before building |
| **Data access** | The ad-break plan, schedules, prices and booking history sit with other teams | Phase 0 gate; named data owners; nothing is built on manual exports |
| **Trust and adoption** | Forecast experts may see the model as replacing them | Experts own the special slots; every forecast shows its main reasons; the blind comparison measures the process, not people |
| **Smaller gain than the backtest** | We don't know how good today's expert forecasts are | That is why proof comes first: shadow mode and the A/B test are a real go/no-go |
| **Late schedule changes** | A change after D−7 breaks what Sales already sold | Ask Sales and Programming how often it happens before building anything for it (stakeholder note 26) |
| **Viewing habits shift** | Streaming and new channels can make history less useful | Daily monitoring, a gated monthly retrain, fallback to the benchmark plus a buffer |
| **Wrong scheduling advice** | History mixes slot effects with title effects | No move recommendations before phase 3 tests; frame tests as low-risk comparisons |

## What we ask leadership to decide now

1. Approve phases 0–1 and the core team.
2. Map today's process together: two workshops in month 1 with Sales and Programming.
3. Name the owners: a product owner in Sales and a scheduler in Programming.
4. Programming: start using the title scorecard now, and agree in principle to a few planned schedule tests in phase 3.
5. Confirm the starting cost dial (3:1: underselling an audience costs about three times as much as a make-good).
6. Open data access: ad-break plan, schedules, prices and booking history.
7. Agree to the A/B test, with part of the inventory sold on the model.
