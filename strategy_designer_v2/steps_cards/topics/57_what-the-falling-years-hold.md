# Topic 57: what the falling years hold, and whether a run's test can see it

Status: open  
Where: the search (next steps B15 to B19, night 11)  
Opened: 2026-11-28, by the designer and the operator, from night 10's result (39 ideas tested, 1 confirmed, 0 profitable)

## Question
**The portfolio earns in rising years and nothing in falling ones (2022, 2025, 2026). Is that because the test cannot
see real effects, because we look in the wrong place, or because a falling market does not behave as we assumed?**

## The words used here (each defined once; none is used by a rule of the workflow yet)
| Word | What it is |
|---|---|
| A real effect | a strategy step 5 confirms on its common record (the 25 portfolio coins) |
| A draw of n coins | n coins drawn by the research draw's rule (`common/coins.md`), the seed a name |
| A family | a strategy's main box read as trend and side: rising long; falling long; falling or choppy short (`57_review/b17/families.json`) |
| A coin's swing | the standard deviation of its daily returns over the last 365 days, known at the day's close |
| The calmer half, the wilder half | among the coins present, those under and over the median swing |
| Turned prices (the mirror) | every price p replaced by K / p: a rise becomes a fall, a high a low, a long position a short; volumes kept |

## Seen (all 2026-11-28; each in its run file, with its purpose written before)
| Measure | Question | Result | File |
|---|---|---|---|
| B15 | Does a test on 8 drawn coins confirm a real effect? | 29 real effects, 40 draws each: 75 % of draws at 8 coins, 90 % at 12, 98 % at 16 (weaker effects, t 2 to 4: 62, 82, 96 %). The test is not blind | `runs/B15_RUN.md` |
| B15, after | Why did earlier nights confirm 1 idea in 3? | Their best finds in falling and choppy markets stand at t about 2 on 25 coins (night 9's 11: 5 confirmed, 0 pay): the old test confirmed on the 6 coins the analysts had explored | `runs/B15_RUN.md` |
| B16 | Does "stronger coins against weaker ones" earn? | No (t -0.24 over 467 weeks). Made by the designer's own script outside the bot's backtest: weak evidence | `runs/B16_RUN.md` |
| B17 | Does a criterion known in advance tell on which coins a family earns? | Rising long: the coin does not matter. Shorts: more earned on the calmer half (16.9 against 2.2 bps a day, t -3.12), from the saved records | `runs/B17_RUN.md` |
| B18 | Do the 13 short candidates confirm and pay on the calmer half (the bot's backtest)? | No: 3 of 13 confirmed, 0 pay (wilder half 2 and 1; all coins 6 and 0) | `runs/B18_RUN.md` |
| B19 | Is a falling market a rising one turned over for our strategies? | No: 1 of 12 confirmed on turned prices. "The trend continues": 0 of 8, two reversed. "A sharp move against the trend comes back": 1 confirmed, 1 strong, of 4 | `runs/B19_RUN.md` |

## Why it matters
Without it the search keeps paying for ideas in falling markets without knowing whether the test, the place or the
kind of idea is at fault.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-11-28 | A research run draws 12 coins (8 before) | the operator ("Ok for 12"), on B15 | weaker real effects confirm on 82 % of draws of 12 against 62 % of 8, for 1.5 times the engine time | 16 coins: 96 %, little more for twice the time |
| 2026-11-28 | BAT and MANA enter the universe by rule; applied the next time the common records are rerun anyway | the operator (agreed with the step back) | 2 thin coins do not justify rerunning 131 records whole (25 to 30 engine hours) | rerun now |
| 2026-11-28 | No recommendation is drawn from a measure made outside the bot's backtest | the operator, on B16 | such a measure cannot become a strategy and is weaker evidence | the designer's "stop searching the falling years" (withdrawn) |
| 2026-11-28 | Criteria are picked by a reason written before the measure, never in the dark | the operator, on B17 | a criterion without a reason is a guess | |
| 2026-11-28 | No rule "a short strategy trades the calmer coins" | the designer, on B18 | the judges see no difference; nothing pays there | |
| 2026-11-29 | Night 11: three runs, 50 USD, on what the mirror test points to in a fall (a sharp rise is given back, twice; a new low rebounds) | the operator ("Go", "Go") | B19's table; cheap; each tests a behaviour a measure supports | a night of four mirror runs (the rule written before asked 3 confirmed of 12; 1 was) |

## The objective taken word by word (2026-11-29; the operator: "dead end = step back")
The objective: **a research workflow that finds a promising strategy, in falling markets, on drawn coins, that improves
the portfolio's profitability.** Each part is an aspect that could be at fault. Measured so far, and not:
| Aspect (the objective's words) | Measured | Not investigated |
|---|---|---|
| "drawn coins": how many | B15: 8 coins confirm 3 real effects of 4; now 12 | |
| "drawn coins": which | B17, B18: calm against wild coins changes nothing for shorts | the draw leaves out the young coins; BTC and the old coins weigh most in the windows |
| "promising": the judges and the entry to the portfolio | A2, A17: letting in near misses, or a stricter entry, lowers the portfolio | step 6's bars themselves (one bar for every market; a falling-market strategy is asked to beat holding and a Calmar set for rising markets) |
| "falling markets": the definition of the regime | nothing | **the market profile is a coin's return over 60 days: a fall is named late, perhaps when it is over** (topic 54, open). Where exactly, inside 2022, 2025 and 2026, the portfolio earns nothing: in which profiles, long or short, on which coins |
| "a strategy": what the bot can express | nothing | positions follow a forecast scaled by the coin's swing, held for the idea's horizon; almost every idea is on daily bars, and falls are fast; no stop, no exit of its own |
| "research workflow": the brief | night 11: three themes from the mirror | how the brief frames a falling-market theme; briefs written from a box alone |
| "research workflow": the idea generation | night 11: confirms rising-market ideas readily | **the analysts read only the years before 2022; the falling years to repair are 2022, 2025, 2026: they never see them.** Before 2022 only 9 coins of 3 categories exist |
| "research workflow": the test plan | 2 "mismatch" in night 11 | whether step 3 writes short ideas as faithfully as long ones ("adapted" lines in the plans) |
| "research workflow": the search | budgets of 10 to 20 USD a run | depth against breadth: a run tests about 10 ideas of one theme; `select_next`'s ranking on falling themes |
| "improves the portfolio": how it is built | A8's table each night | the weights (1 / the strategies in a box), the "unrelated" rule at 0.5, and what the portfolio would need to gain in a falling year: a number never written |

**More aspects, noted 2026-11-29 (the operator's two, then the designer's):**
| Aspect | What it asks | A first measure, without a model call |
|---|---|---|
| The idea's category (the operator) | Are the ideas mostly of one kind? A category needs a business definition, with the notions it rests on: **what an idea watches** (the close, the bar's shape, volume, the number of trades, the calendar, another coin, funding, the order book), **its mechanism** (a move continues, reverses, breaks out, runs out), **its complexity** (one measure; a measure under a condition; several combined; learned) | a census by code: which columns each of the bot's measures reads; then the tested ideas by what they watch, with their share confirmed |
| The logical path of an idea (the operator) | Is an idea shot in the dark, or does it come down a line: a high-level thesis (who moves prices and why), a mid-level thesis (a mechanism in one kind of market), the idea (a tradable statement)? Today a brief holds a theory and what would show it wrong, and step 2 writes ideas from it; but a discovery's brief is a pattern first and a reason written afterwards, and no map of high-level theses exists | the briefs by source (the operator's theme, a box alone, a pattern found in a record) with the yield of each; the theses already covered and those never tried |
| The time scale (the designer) | Does the idea's pace fit the thing it describes? Nearly every idea is on daily bars held for days; falls are fast | tested ideas by bar size and horizon, with the share confirmed |
| One coin or the market (the designer) | An idea reads its own coin's bars only; in a falling market the coins move together and the cause is the market's | the weak years' diagnosis (`runs/WEAK_YEARS_RUN.md`): the market's state decides more than the coin's profile |
| What success means in each market (the designer) | One set of bars for every strategy: a short in a falling market is asked the same Calmar and to beat holding over all its days | step 6's measures of the falling-market candidates, bar by bar |
| The memory of the search (the designer) | Does a new brief know what was tried and why it failed? The index stops a repeat of the words, not of the reason | the ideas of nights 8 to 11 grouped by mechanism: how many are the same bet |

## Status and next
Open, waiting for the operator. Night 11 (`runs/NIGHT11_RUN.md`, 2026-11-29): 38 ideas on the three behaviours the
mirror pointed to, none confirmed on a falling-market theme; the low rebound leans the right way on 8 ideas of 8
without reaching the bar. The point left open is answered: the new way of producing ideas does confirm effects where
they exist (4 rising-market ideas confirmed beside the theme, 2 candidates). The designer's "stop the falling-market search" is withdrawn (the operator, 2026-11-29: a dead end means step
back): the table above lists the aspects not yet investigated; the diagnosis of the weak years is made (`runs/WEAK_YEARS_RUN.md`): the
coin's profile does not decide, the market's state does; next proposed: whether that state is known in advance.

## Links
`runs/B15_RUN.md` to `B19_RUN.md`, `runs/NIGHT10_RUN.md`, `runs/NIGHT11_RUN.md`; working files `57_review/b15/` to
`57_review/b19/` (to move under `57_review/`: the clean-up list of 2026-11-29); `common/data_use.md` 1.2;
`common/coins.md` (the universe's rule).
