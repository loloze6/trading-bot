# Topic 59: the portfolio's analysis by period, box and category, and the next run's direction

Status: built 2026-11-30 (option A and the eight decisions below; `../orchestration/portfolio_analysis/card.md`, four
definitions in `../common/` in force; `../runs/B24_BUILD_RUN.md`); awaiting the designer's proof  
Where: the portfolio (`orchestration/combine`), the search's target (`common/target_box.md`), the category
(`common/idea_category.md`)  
Opened: 2026-11-30, by the operator, after B21 ("go for the card")

## Question
**Where, when and from what kind of idea does the portfolio earn, where does it not, and which one target should the
next run search?** The operator (2026-11-30): "Categorization of the ideas proven and/or profitable: yes. Using that as
a new metric (crossed with our regime box): yes. ... Instead of having a fixed set of years ... a profitability check
(normally done), but also a detailed analysis step of portfolio results including time period analysis ... With these
three (box / category / period) we could cross check and give a direction for further research workflow runs."

## Seen (the current state, read from the files on 2026-11-30)
| What | Where it is today | What is missing |
|---|---|---|
| The portfolio's result | `combine/portfolios/<v>/measures.json`: whole period only (v6: Sharpe 1.914, yearly +21.0 %, worst fall 9.7 %; holding 1.058, +70.1 %) | any sub-period |
| By time | `combine/helper/addition.py` (A8), per **calendar year**, for a run's addition only (`additions/night11.md`: 2022 +6.7 %, Sharpe 0.73; 2025 -1.7 %; 2026 +0.8 %; the other years +17.8 to +54.0 %) | windows; a rule naming the weak ones |
| By box | `boxes.csv` per version: each strategy's presence, times the market and mean return per box (where it **trades**) | what each box **adds to the portfolio** (its contribution) |
| The weak years | named by hand (topic 57: 2022, 2025, 2026); diagnosed once by a script (`topics/57_review/weak_years/diagnosis.py`, `runs/WEAK_YEARS_RUN.md`): contributions by profile that add up to the year (2022: +6.9 points, of which falling agitated +8.1) | the rule; the new regime (it used the old 60-day profile); repeated per version |
| The category | `topics/57_review/b21/census.py` and `ideas.csv` (1,474 ideas); `idea_category.md`: "no step uses it yet" | in any result, record or portfolio file |
| A run's direction | `target_box.py auto`: the market's share of a box's days, **all windows**, / (1 + strategies naming it exactly) | the portfolio's result (where it does not earn); the kind of idea |
| What the category says (B21) | source of return and horizon go with results (trend 20 % of starting ideas with a book paying on the 25 coins, reversal 3 %; weeks 22 %, within a day 3 %); information and method do not | which categories the portfolio's 11 strategies belong to, and which hold its weak windows |

## Findings
1. Three readings exist (by year, by box, by category) but are made apart, on different units (calendar years, a
   strategy's presence, ideas) and two of them by hand: they cannot be crossed.
2. The workflow's own unit of time is the window (32, numbered); a calendar year is three of them.
3. The diagnosis's contribution (weight x return, coin-day by coin-day, divided by the day's coins) is standard
   performance attribution and already adds up; it needs a definition, not an invention.
4. The run's target reads the market only. Pointing it at the portfolio's weak windows changes one input of the same
   rule; no second mechanism is needed.

## The plan
| # | Change | Gain | Effort | Risk |
|---|---|---|---|---|
| 1 | Definitions: `common/period.md`, `contribution.md`, `idea_category_record.md`, `direction.md` | one meaning for each word before any code | done (proposed) | none until adopted |
| 2 | The category recorded: classing and function moved to `common/` unchanged; step 3's code writes `<id>_category.json`; `run_idea` and the common record copy it | every result carries its category, like its box | small (the code exists in `census.py`) | a change to step 3's code (proof: plans byte for byte the same, one file more); new components need a classing row |
| 3 | `orchestration/portfolio_analysis/`: periods, contributions, supply, direction, per version, called by `combine/update.py` | the weak windows found by rule at every version; box, category and period crossed from one table | medium (the diagnosis script is the core) | thin cells read as findings (the reading order guards it); a 2022 window may not be weak (proof 1) |
| 4 | `target_box.py auto` reads the need from the last analysis's weak windows, and names the kinds of idea inside the box | the next run searches where the portfolio does not earn | small | the chosen box can change from today's (proof 4 shows today's box when every window counts); a change to an in-force rule |

## Options
| Option | Gain | Risk |
|---|---|---|
| **A. As planned: one analysis per version; the direction is the target box's rule with its need on the weak windows** | one rule from the portfolio's result to the next run; the three readings crossed from one table; nothing chosen by hand | the box chosen can change; more files per version |
| B. The analysis as information only; the target box unchanged | no rule changes | two ways to point a run (the rule, and the operator's reading of the analysis): the patch the operator asked to avoid |
| C. Keep a fixed set of weak years, read by hand | nothing to build | the operator's "instead of having a fixed set of years"; a new weak stretch unseen |
Recommended: **A**: it is the operator's request, and it changes one input of a rule already in force rather than
adding one.

## Open points (one recommendation each; decided 2026-11-30, see Decisions)
| # | Point | Recommendation | Why |
|---|---|---|---|
| 1 | A weak window: return at or under 0; or under holding; or a fall deeper than a bar | **at or under 0**; holding and the fall shown | the question is where it "does not earn"; against holding nearly every rising window would be weak (holding +70 % a year against +21 %); a fall bar would be a number to choose |
| 2 | The need when no window is weak | **every window** (today's rule) | the portfolio then lacks nothing in particular; the rule stays one formula |
| 3 | The `components` step classes each new component (a row of the classing) as part of its standard checks | **yes** | otherwise new ideas read "unclassed component" and the category decays |
| 4 | The kinds of idea in the prompts (the theme note) | **not yet**: recorded in `target_box.json` and counted in the run's reading; decide after one run | B21: enforcing a kind is not supported; first see whether ideas fall there anyway |
| 5 | Supply counted by the idea's named regime (today's "named exactly") or by where the strategy trades (its presence) | **named exactly** in the score (today's rule); presence shown | the score stays the in-force rule; a strategy trading where its idea does not say is visible, not counted |
| 6 | Compounding: contributions on the sum of daily returns, the gap shown; or a linking method (Carino) | **the sum, gap shown** | simplest; the Sharpe is read on the same sum; linking if a reading shows the gap matters |
| 7 | A calendar-year table kept beside the windows (for a reader) | **yes, as names only**: windows grouped under their year in `analysis.md`; no rule reads a year | the operator's "fall back on the three years mentioned" |
| 8 | `addition.py` (A8) reads windows instead of calendar years | **later**, a separate change, after the analysis is adopted | one change at a time |

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-11-30 | Option A: one analysis per portfolio version; the direction is the target box's rule with its need on the weak windows; build it | the operator (through the designer) | the request itself; one rule from the portfolio's result to the next run | B (two ways to point a run), C (a fixed set of years) |
| 2026-11-30 | 1. A weak window is one where the portfolio does not pay by step 6's logic applied to the window: Sharpe above its bar and Calmar above its bar, the bars read from step 6's rule (0 and 0.75 today); Sharpe minus holding's, the return and the fall shown, not ruled; the checks needing several windows or the trades do not apply | the operator: "same logic than at run but applied for each window? If so, ok" | one logic for "pays" at every level | "return at or under 0" (at 0, return, Sharpe and Calmar share a sign: it added nothing) |
| 2026-11-30 | 2. No weak window: the need on every window (today's rule); always, the windows ranked from the weakest | the operator | the weakest in front of the reader every time, with no rule about how many | |
| 2026-11-30 | 3. Every new component gets its classing row in the components step's standard checks | the operator: "yes" | the category does not decay | |
| 2026-11-30 | 4. The writer is told the direction, through the one theme note and flag; each part optional (box and kinds, box only, kinds only, neither); the category words explained from `idea_category.md`; no idea refused; the reading counts the ideas in the direction | the operator: "Writer can be told and would know what it means. But we keep the way that it also can be told one of them only or none" | the designer's "not yet" changed | recording only |
| 2026-11-30 | 5. Supply counted by the regime the idea names, as today; presence shown | the operator | the in-force rule | |
| 2026-11-30 | 6. Compounding: the simple sum, the gap shown | the operator | simplest | linking (Carino) |
| 2026-11-30 | 7. Years as names only | the operator | | |
| 2026-11-30 | 8. The period is one standard: `addition.py` reads windows too (its year table becomes windows under their year); anything else reading a fixed set of years for a rule is listed, changed if a rule, left if a label | the operator: "The 'period' notion should be standardized" | one unit of time | |

## Status and next
Built 2026-11-30 (`../runs/B24_BUILD_RUN.md`, with the proofs and the first analysis, of v6). Two findings of that
first analysis ask the operator, each a step back, not a conclusion:
1. **No window of 2022 is weak** by the rule (w19, w20, w21 pass Sharpe and Calmar; 2022's sum is +6.9 points). The
   rule finds w18 (2021), w28 and w30 (2025), w32 (2026). The rule was not moved.
2. **The kinds of idea tie on every value** in the recommended box (falling calm, long: no paying strategy names it,
   so every source and horizon scores the same): told to the writer as is, `auto kinds` names everything. The rule was
   not moved; what would make it discriminate is the operator's choice (`../runs/B24_BUILD_RUN.md`, step back).
Next steps B24.

## Links
`../common/period.md`, `../common/contribution.md`, `../common/idea_category_record.md`, `../common/direction.md`;
`../orchestration/portfolio_analysis/card.md`; `../common/target_box.md`, `../common/idea_category.md`,
`../orchestration/combine/card.md`; `../runs/B21_RUN.md`, `../runs/WEAK_YEARS_RUN.md`; topics 57 and 58.
