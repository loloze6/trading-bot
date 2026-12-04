# Does a candidate of another kind of idea help the portfolio more? (2026-12-04; purpose written before the measure)

Asked by the designer's session (operator's go, 2026-12-04: measure only; topic 61, "our ideas are almost all alike").
Finished records only: the 114 candidates outside v9 (`night_loop_aim/q2c_candidates.csv`), each added alone to v9 at
its rule-5 weight, at the 17 rolling cuts 12-28 of `MEASURE_BOX_THEN_FIT_RUN.md` (same construction, unchanged). Each
candidate's kind from its config (`common/idea_category.md`, `idea_category.py`). No backtest, no model call, nothing
in `trading-bot/`, no portfolio version, the final coins never read, the sealed holdout never opened. Script and
outputs: `measure_idea_kind_help/`, pinned venv `/home/user/venv`, branch `measure-idea-kind-help`.

## Purpose
The box-then-fit test ended on the idea generation: 77 of the 114 candidates are "price, trend" ideas, 104 read price
alone, and no ranking of them finds candidates that help v9. The aim of topic 61 is to bring the variation of kinds
into the workflow, **but only if variation helps**: we saw it is missing, not that it would help. Core question: **does
a candidate of a kind the portfolio does not hold help v9 more than one of a kind it holds?**

## Business definitions (plain words)
- **Help after a cut**: v9's Sharpe with the candidate added, minus v9's Sharpe, on the windows after the cut (as the
  box-then-fit test). Mean over the 17 cuts and the candidates of a group; **share helping**: share of
  (candidate, cut) pairs above 0.
- **Kind**: information + source of return (`idea_category.md`, questions 1 and 2).
- **Distance in kind from the portfolio**: the share of v9's own strategies that have the candidate's kind (0 = a kind
  v9 does not hold; "rare" = under 20 %).
- **Correlation with v9**: of the candidate's daily return with v9's, on windows 1..t (median over candidates and cuts).
- **Luck figure**: shuffle the kind label across the 114 candidates 2,000 times; the share of shuffles whose group
  difference in mean help is at least the real one. Also read **within the box** (each candidate's help minus its
  box's mean at that cut), since the falling calm boxes carry most of the harm and kinds are not spread evenly over
  boxes.
- **Big enough to conclude**: the smallest difference the sample can detect (80 % of the time, at 5 %) is 2.8 times the
  shuffle's spread; a real difference smaller than that would be missed.
- **Why this cannot leak**: the correlation at cut t reads windows 1..t only; the help reads windows after t only;
  kinds come from configs; nothing written here is read by a step, a rule or a run.

## Groups compared
| Group | Against |
|---|---|
| not "price, trend" (37) | "price, trend" (77) |
| reads more than price (10) | price alone (104) |
| kind absent from v9 | kind present in v9 |
| kind rare in v9 (under 20 % of its strategies) | kind common in v9 |

## Expected outcomes
| # | Outcome | Meaning | Next |
|---|---|---|---|
| K1 | Other kinds help more (mean help and share helping), lower correlation, luck under 5 %, also within the box | variation helps: worth bringing into the workflow | propose where it enters as one rule |
| K2 | Other kinds help less or the same, the sample big enough to see a useful difference | variation as tried so far does not help | topic 61 stays a coverage note; step back to another aspect |
| K3 | A difference in the right direction but within luck, or the sample too small to see it | the 114 cannot answer | design the smallest experiment that can |
Expectation: **K3**. 37 and above all 10 candidates, mostly variants of the same few runs, are few; the last run
already found the kind explained nothing beyond luck on one split (adjusted R² 0.01, luck 31 %).

## Results (read after the measure; `measure_idea_kind_help/`: `measure.py`, `per_candidate_cut.csv`, `results.json`, `log.txt`)
**Check first:** the same 114 candidates, kinds and construction as the last two runs; "price, trend" 77, other 37,
price alone 104, more than price 10 (as `MEASURE_HELP_BOX_KIND_FIT_RUN.md`). **What v9 itself holds** (15 strategies):
price, trend 5; **with calendar 7** (weekend, Monday, Thursday ideas: trend or reversal + seasonality); price,
reversal 1; price + volume, reversal 1; others 1. So v9 is already more varied than the candidates: 7 of 15 of its
strategies read the calendar, against 4 of the 114 candidates.

### Help after the cut, 17 cuts (help = change in v9's Sharpe; luck = shuffles of the label doing as well, of 2,000)
| Group (n) against the rest | Mean help | Rest | Share helping | Rest | Correlation with v9 | Rest | Cuts above the rest | Difference, luck | Within the box: difference, luck | Smallest difference the sample can see |
|---|---|---|---|---|---|---|---|---|---|---|
| not "price, trend" (37) | **-0.060** | -0.036 | 30 % | 30 % | **0.49** | 0.71 | 5 of 17 | -0.024, 94 % | -0.026, 97 % | 0.043 |
| more than price (10) | -0.043 | -0.044 | 34 % | 29 % | 0.55 | 0.69 | 11 of 17 | +0.000, 51 % | -0.002, 56 % | 0.073 |
| kind absent from v9 (4) | -0.027 | -0.044 | 31 % | 30 % | 0.75 | 0.67 | 14 of 17 | +0.018, 36 % | +0.016, 33 % | 0.110 |
| kind rare in v9, under 20 % (34) | **-0.065** | -0.035 | 29 % | 30 % | 0.49 | 0.70 | 2 of 17 | -0.030, 96 % | -0.031, 98 % | 0.045 |
Distance in kind as a number (the kind's share in v9 against the mean help, rank correlation): rho +0.02, luck 82 %.

| Kind | n | Share in v9 | Mean help | Share helping |
|---|---|---|---|---|
| price, trend | 77 | 33 % | -0.036 | 30 % |
| price, reversal | 19 | 7 % | **-0.072** | 23 % |
| price, none named by the config | 8 | 7 % | -0.052 | 42 % |
| price + calendar, trend + seasonality | 3 | 20 % | -0.007 | 41 % |
| price + volume, none named | 3 | 0 % | -0.039 | 26 % |
| price + volume, reversal | 2 | 7 % | -0.156 | 0 % |
| price + volume + calendar, trend + seasonality / price + volume, trend + reversal | 1 / 1 | 7 % / 0 % | +0.006 / +0.010 | 88 % / 47 % |

**What it shows:**
- **The other kinds the search tried do not help more; they help less.** The 37 not "price, trend" lower v9's Sharpe by
  0.060 on average against 0.036, at 12 of 17 cuts, also within the box; the "rare in v9" group the same. The gap comes
  from the 19 "price, reversal" ideas (-0.072). They are less correlated with v9 (0.49 against 0.71) and still do not
  help: low correlation without quality (the last run's finding again).
- **Big enough for this group:** the sample would see a difference of 0.043; the real one is -0.024, in the wrong
  direction. A gain of the size that matters (+0.03, the whole gain of the best ranking over random) is ruled out for
  the kinds tried so far (one-sided upper bound about +0.001).
- **Not big enough for the kinds that are really different:** the 10 that read more than price (each from a different
  run) are level with the rest (+0.000), with a share helping a little higher (34 % against 29 %) and better at 11 of
  17 cuts; the 4 whose kind v9 lacks are better at 14 of 17 cuts (+0.018). Both are within luck, and the smallest
  difference these samples can see (0.073 and 0.110) is larger than any gain seen in these runs: **the 114 cannot
  answer for them.** Kinds that read derivatives, the order book, on-chain or sentiment were never tried at all.
- Caveat: candidates of one run are variants of one idea (28 runs, median 2 candidates each, one run gives 33); the
  shuffle treats them as independent, so every luck figure above is, if anything, too favourable.

## Reading: which expected outcome
**K2 for the kinds the search has produced; K3 for the kinds that would bring real variation.** Price-reversal and
"no direction" price ideas, the variation the runs already make, help v9 less than price-trend ones, beyond doubt in
size. Ideas reading volume or the calendar, or of a kind v9 lacks, lean the right way at most cuts but are 10 and 4:
too few to conclude. One fact outside this measure points the same way: 7 of v9's 15 strategies read the calendar, and
they came from runs whose brief named a calendar theme (`retest_weekend_run`, `retest_monday_run`,
`night6_yearlow_run`'s weekly ideas).

## Why the runs write mostly price-trend ideas (three places)
The data the writers are told about, the components they can use and the theme they are given all point to price
moves. (1) The brief's prompt (`01_brief/helper/system_prompt.md`, line 3): the theory "will be researched by testing
it on historical price and volume bars (open, high, low, close, volume) ... So it must be about behaviour that can show
in prices and volumes"; the ideas' prompt says the same (`02_ideation/helper/system_prompt.md`, line 6: "researched on
historical price and volume bars"). (2) The research loop's theme names only the target box, a trend and an agitation
(`orchestration/research_loop/helper/conductor.py`, line 210: `--theme "The run's target box: {box}."`): a run aimed at
"rising agitated long" is asked, in effect, for an idea about rising prices. (3) The components catalogue
(`common/idea_category_components.csv`): 125 of 156 components read price alone and 102 earn "by sign" (a move that
goes on); counted by use in strategy configs, price about 1,480 uses, volume 81, calendar, derivatives, sentiment and
the order book 0 (one component each exists for the last three, unused). Nothing asks for another kind; when a brief
did (weekend, Monday), the run wrote it, and those ideas reached v9.

## The smallest experiment that can answer (not run; the operator's go needed)
| | |
|---|---|
| Design | 16 runs of the research loop on the **same box** (today's direction box, rising agitated long, so box is not a confound) and the same data use: 8 as today (theme = the box), 8 whose theme adds "an idea of a kind the portfolio does not hold", naming the kinds v9 lacks among those the bars can show (from `idea_category.md`, computed from `portfolio.json` by one rule; for v9 today: volume as the main information, sources flow and liquidity or none (volatility); calendar is not among them, v9 holds 7) |
| Judged by | each arm's candidates (outside v9) added alone to v9 at rule-5 weight, help after the cut at cuts 12-28, as here; mean help, share helping, luck by shuffling the arm label **by run** (runs, not variants, are the unit) |
| Size | 32 % of loop runs give a candidate (`RESEARCH_LOOP_BUILD_RUN.md`), 2 to 4 each: about 8 candidates per arm; it sees a difference of about 0.08 Sharpe, a large effect only (the 10 "more than price" here saw 0.073). Twice the runs (32, about 960 USD) bring it near 0.05 |
| Cost | 16 x 30 USD = **about 480 USD** of model calls (two nights at the daily budget of 250 USD); no code change beyond the theme text for 8 runs |
| What decides | **yes** if the "other kind" arm's mean help is above today's arm by 0.03 or more, at most cuts, luck by run under 5 %; **no** if it is level or below; anything between = still open (a second batch of 16) |

## Where variation would enter, as one standard rule (a proposal only, if the experiment says yes)
| Place | What it changes | Gain | Effort | Risk |
|---|---|---|---|---|
| **The brief's theme** (recommended) | `conductor.py` (and `run_brief`) add to the theme the kinds the current portfolio does not hold, read by `idea_category.py` from `portfolio.json` and limited to what the bars can show | unmeasured until the experiment; the calendar ideas show a themed brief is followed and can reach the portfolio | small: one function, one line of theme | the writers may produce unusual but weak ideas (the reversal ideas here: less correlated, more harmful); a prompt change hard to prove except by runs |
| `select_next`'s score | a term for an idea's distance in kind | none: here distance in kind gives no help (rho +0.02) | medium | orders toward the wrong ideas (rare kinds helped less) |
| The target | the direction targets a kind as well as a box | unmeasured | large (a second unit beside the box) | two targets per run, fewer runs per target |

## Recommendation
**Do not bring variation into the workflow on this evidence.** The variation the runs already produce (price reversal,
no direction) helps v9 less, clearly; the variation that might help (volume, calendar, kinds v9 lacks) is 10
candidates, too few. If the operator wants the question answered, run the 16-run experiment above (about 480 USD) on
one box; only a "yes" there would justify the one rule in the brief's theme. Untested: kinds needing data the bot does
not read (derivatives, order book, on-chain, sentiment: no components used, and the brief's prompt rules them out),
other portfolios than v9.
