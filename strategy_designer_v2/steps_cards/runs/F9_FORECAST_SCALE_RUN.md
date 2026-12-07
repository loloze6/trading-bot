# F9: the forecast scale of 074-01 and 092-01 (run, 2026-12-07)

Next steps F9 (`../topics/NEXT_STEPS.md`), dispatched by the operator on 2026-12-07. An analysis: no shared code changed,
no ledger, the sealed holdout not opened. Scripts and numbers: `f9_forecast_scale/` (`rerun.py`, `measure.py`,
`measure.json`).

## Purpose (written before the measures)
Every v8 strategy puts each component on the forecast scale with `standardise` at target 10 (cap 20), so that its
forecast averages 10 on the bars it speaks (`common/forecast.md`, `common/sizing.md`). Two do not:
074-01.b1.d2 (run-break-fade-steep-slide, 1d) and 092-01.e1.e1.e1 (long-run-pause-continues, 4h). Why, and should they?

## Expected outcomes (written before the measures)
- A. **A defect**: the lower target makes the forecast near 0, or always at the cap; their part of the portfolio's
  risk is far from their weight's. Then: set them to the standard.
- B. **A legitimate design**: the lower target brings the forecast back to about 10 on the bars it speaks, like the 13
  others. Then: the standard's mechanism has a gap, fixed by one rule for every strategy, not for these two.
- C. **A choice the standard does not allow**: a number picked by hand, outside the written rule. Then: the rule must
  say what to do in that case.

## The answer, in a few lines
- **Where it comes from:** step 3's model, on its own, writing the config. The plan says why: 074-01, "standardised
  with target 2.5 instead of 10, because the component is 0 on most bars and would otherwise sit at the cap"; 092-01,
  "the component sits at about 0.5 on average across all bars, so a run of 5 gives about +10". No idea (steps 2 and 7)
  names a target; the parents already had them (074-01.b1: 2.5; 092-01: 1), and each child's plan kept the same choice.
- **It is not a defect.** With their targets both forecasts average about 10 on the bars they speak (10.2 and 12.9),
  inside the 13 others' range (4.4 to 15.0), and they are at the cap less often than any of the 13 (6 %, against 3 to
  32 %). At the standard target 10, 092-01 would be at the cap on 100 % of its bars (on/off: against step 3's rule
  "every forecast is graded"), and 074-01's run-depth part on 87 %.
- **But it is a choice the written standard does not allow:** the guide says "standardise: target 10, cap 20"; the
  validator accepts any target; and the number is guessed from what the model expects the data to look like (the
  prompt forbids settings chosen that way). 73 of the 1,908 configs step 3 wrote (in 34 runs) guess a target: 12
  different values, from 0.15 to 20.
- **The gap is in the standard's mechanism, not in these two.** The definition is "an average absolute value of 10 on
  the bars the strategy speaks"; `standardise` averages over every bar. The two agree for a component that speaks on
  every bar; for one that is 0 on most bars, or read only in a regime that picks its extremes, the average over every
  bar is far below its size when it speaks, so target 10 puts it at the cap.
- **On v8 it does not matter:** every way of scaling these two gives the same portfolio within 0.02 of Sharpe.

## The brief, corrected
074-01 does not standardise twice. Its forecast is the mean of two components: the run's depth (`run_depth`,
standardised at target 2.5, negated, kept at or below 0) and the 20-day return (`ret20`, standardised at the default
10, kept at or below 0). The research's configs (`03_test_plan/<run>/plans/<id>_config.json`) are identical to v8's on
master (checked: `diff` of the two JSON files, none).

## How it was measured (`f9_forecast_scale/`)
| Script | What it does | Check |
|---|---|---|
| `measure.py` | per strategy: the forecast on the bars it speaks (from `chart_bars.csv.gz`); the portfolio by rule 6 at 20 % a year: Sharpe, yearly (mean daily x 365, as topic 66), worst fall, each strategy's share of the risk | v8 as recorded: Sharpe 2.068, +41.4 %, worst fall 15.6 %: topic 66's row 0 |
| `rules.py` | rebuilds both forecasts from the coins' closes with the components' own formulas, under four scalings | as configured, rebuilt = the record on every bar (56,609 and 338,935 bars; largest difference 0.005, the record's rounding) |
| `rerun.py` | reruns 074-01's common record with the engine (step 4's own calls, unchanged), into a scratch folder | 074-01 as configured: `chart_bars.csv.gz` byte for byte the committed one |
| `emulate.py`, `variants.py` | a record with a new forecast, without the engine (a 4h rerun takes hours here): each event's position scaled by new ÷ old | as configured, emulated: Sharpe 2.067 against 2.068; 074-01 at target 10, emulated against the engine's rerun: Sharpe 2.050 against 2.051, worst fall 15.6 against 15.5 %, held position 0.64 against 0.63, its forecast the same on every statistic |
| `elsewhere.py` | the rule "over the bars it speaks" on the 13 others, estimated from their recorded forecasts | on 092-01 (one component) 10.1 against `rules.py`'s exact 10.0; on 074-01 (two components) 10.1 against 8.6: off by up to about 1.5 where a forecast mixes components |

The four scalings (each component, window 60, min_periods 20, cap 20):
- **as configured** (074-01's `run_depth` 2.5, `ret20` 10; 092-01 1), over every past bar;
- **target 10**, over every past bar: the literal standard;
- **10 over the bars the component is not 0**;
- **10 over the bars the strategy speaks** (its regime on, the component not 0).

## The measures
**The forecast on the bars it speaks** (`rules.json`, `measure.json`):

| | Average absolute | 10th to 90th percentile | At the cap | Bars | Held position |
|---|---|---|---|---|---|
| 074-01 as configured | 10.2 | 3.6 to 18.0 | 5.6 % | 3,218 | 0.49 |
| 074-01 at target 10 | 13.6 | 10.0 to 20.0 | 9.9 % (its run-depth part: 87 %) | 3,218 | 0.64 |
| 074-01, 10 over the non-zero bars | 10.6 | 3.9 to 18.5 | 6.2 % | 3,216 | 0.50 |
| 074-01, 10 over the bars it speaks | 8.6 | 2.7 to 16.0 | 2.7 % | 2,857 | 0.41 |
| 092-01 as configured | 12.9 | 9.7 to 17.8 | 5.8 % | 4,129 | 0.63 |
| 092-01 at target 10 | **20.0** | 20 to 20 | **100 %** | 4,129 | 0.97 |
| 092-01, 10 over the non-zero bars | 20.0 | 20 to 20 | 99.8 % | 4,129 | 0.97 |
| 092-01, 10 over the bars it speaks | 10.0 | 8.4 to 12.6 | 0.3 % | 3,861 | 0.51 |
| The 13 others (as recorded) | 4.4 to 15.0 (median 9.8) | | 3 % to 32 % | | 0.31 to 0.69 |

Why 092-01 needs it: its run count is 0 on every bar but a falling bar after a rise, so its mean over every bar is
about 0.5; the regime reads it only at 5 or more. 5 ÷ 0.5 x 10 = 100, capped at 20: every case the same size.

**The portfolio** (v8, 15 strategies, 25 coins, research windows, at 20 % a year; `measure.json`, "variants"):

| | Sharpe | Yearly | Worst fall | 074-01's share of the risk (weight 0.2) | 092-01's (weight 0.1) |
|---|---|---|---|---|---|
| v8 as recorded | **2.068** | +41.4 % | 15.6 % | 2.0 % | 8.2 % |
| both at target 10 (the literal standard) | 2.049 | +41.0 % | 14.8 % | 2.2 % | 12.7 % |
| both 10 over the non-zero bars | 2.064 | +41.3 % | 14.8 % | 1.8 % | 12.8 % |
| both 10 over the bars they speak | 2.059 | +41.2 % | 15.9 % | 1.5 % | 5.8 % |
| 074-01 alone at target 10 (engine rerun) | 2.051 | +41.0 % | 15.5 % | 2.5 % | 8.1 % |
| 092-01 alone at target 10 (emulated) | 2.065 | +41.3 % | 14.8 % | 1.7 % | 12.8 % |

All the differences are within 0.02 of Sharpe: noise. The only visible effect is 092-01's share of the risk: 8 % as
configured, 13 % on/off at target 10, 6 % over the bars it speaks.

**The other 13, under "10 over the bars the strategy speaks"** (`elsewhere.json`, estimated from their records):

| Strategy | Average absolute today | Under the rule | At the cap today → under the rule | Cases kept (first 20 per coin lost) |
|---|---|---|---|---|
| 077-01.b1 | 15.0 | 9.9 | 21 % → 0 % | 197 of 524 |
| 030-03 (…d1) | 5.0 | 8.1 | 3 % → 20 % | most |
| 018-05.b1 (1h) | 4.4 | 7.5 | 9 % → 21 % | most |
| 067-02.b1.b1.d3 | 11.5 | 10.2 | 27 % → 10 % | most |
| 031-01.g1.g1.g1.g3 | 7.4 | 9.2 | 8 % → 14 % | most |
| 026-04 (…d2, 1h) | 11.1 | 10.7 | 28 % → 11 % | 229 of 669 |
| the 7 others | 9.3 to 9.9 | 9.3 to 10.0 | small changes | most |

Its cost: a strategy waits for 20 past speaking bars on each coin before it trades. For one that speaks on 1 % of bars,
that is years of data: 077-01.b1 would lose about 60 % of its cases, 026-04 about 65 %. In the engine, the warm-up
loaded before each window would have to cover them (not tested).

## Reading: which outcome happened
**B and C, not A.** Not a defect (A): neither forecast is near 0 or stuck at the cap; they are the least capped of the 15,
near the definition's graded 10. A legitimate aim (B), reached by a number the written standard does not allow (C):
guessed by the model: 12 different values across 73 configs. The standard's mechanism has the gap: over every bar, an event
component cannot average 10 on the bars it speaks.

## Recommendation
**Leave 074-01 and 092-01 as they are, and do not build a new scaling now; write the rule down as it is applied.**
- Setting them to the standard's target 10 makes 092-01 on/off at 20 (against the graded rule) and raises its share
  of the risk from 8 % to 13 %, for no gain (Sharpe 2.049 against 2.068).
- The one rule that would remove all hand-set targets, "standardise over the bars the strategy speaks", gives no
  gain on v8 either (2.059), changes 7 of the 15 strategies by more than 1 point (these two included), needs a change of the engine (the
  operator's go) and costs rare strategies most of their early cases. A run has not shown it is needed.
- What does need fixing is the text: today the guide says "target 10", the validator accepts any, and step 3 guesses.
  The rule as it works: **target 10 by default; a component that is 0 on most bars, or read only in a regime that
  picks its extremes, is given the target that puts its usual reading when it speaks near 10, said in the plan with
  the reading it is based on.** That is what 71 of the 73 plans already say (they name the cap or the zeros).
  Proposed as a topic card for the operator (not written here: outside this brief).

**Untested:** whether the scale changes step 5's verdicts (its supporting check splits cases by forecast size: an
on/off forecast has no halves); a 4h engine rerun of 092-01 (emulated; the emulation checked against the engine on 074-01); the rule's warm-up in the
engine.

---

# Part 2: the clean rule, from strategy to portfolio (2026-12-07, evening)

Asked by the designer, for the operator ("Why not now? ... we need to see impact of clean solution and from strategy to
portfolio"; also: did the hand-set targets help these strategies win their place in the portfolio?).

## Purpose (written before the measures)
Put every v8 strategy on the same forecast scale by one rule set by code, rerun their common records, and see what
changes from the strategy (its forecast, steps 5 and 6) to the portfolio (v8's weights, and what today's rules would
choose).

## The rule, and the rule tried first
- **Tried first, built, not used: `standardise` over the bars the strategy speaks** (`over: "speaking"`, on this
  branch only, not merged: `trading-bot/strategies/registry.py`, `strategy_engine.py`, `main_strategy.py`, tests in
  `trading-bot/tests/test_standardise_over_speaking.py`). Speaking = the strategy's regime is on at the bar and the
  value is not 0 (the designer, 2026-12-07). Off, nothing changes (the proof below). Why it was not used: each window of
  the backtest restarts the strategy with the warm-up it declares (92 days for a daily strategy), and the mean needs 20
  speaking values. 074-01 speaks about once every 17 days: about 12 per window; on BTC it never traded. The history
  each v8 strategy needs for 20 speaking values: 4 days (018-05) and about 44 days (001-01, 032-01); 170 to 400 days
  for 10 of them; 722 days (011-01.b2); 5 years (077-01) and 4.6 years (026-04). The live bot would wait as long.
- **Used: the measured forecast scalar** (the designer's decision): every standardise's target = its target x k, k
  set by code so that the strategy's average absolute forecast on the bars it speaks, in its own research record,
  capped at 20, is 10 (`scalar.py`, `scalar.json`). A fixed number per strategy, as a forecast scalar is in practice;
  it reads forecast sizes, never returns.

## Expected outcomes (written before the measures)
- A. **The scale was cosmetic**: verdicts unchanged, portfolio within noise (part 1 found 0.02 of Sharpe for 074-01
  and 092-01). The hand-set targets did not decide anything.
- B. **The scale decides some verdicts**: step 5's supporting check (cases split by forecast size) or step 6 changes
  for some strategies; then the hand-set targets (or the default 10) helped or hurt them.
- C. **The scale moves the portfolio**: a strategy whose average is far from 10 today (018-05 at 4.4, 030-03 at 5.0,
  077-01 at 15) takes a very different share of the risk at the same weight, and the portfolio's Sharpe moves.

## How it was run
- The 15 configs with the measured targets, their common records made again with `common_record.record_one`
  unchanged (step 4 on the 25 portfolio coins, steps 5 and 6), by `f9_forecast_scale/rerun_v8.py --mode scalar`, into
  scratch folders. All 15 on the engine: 3 here, 12 in three extra cloud sessions (branches f9-forecast-scale-s1 to
  s3; the 1h and 4h strategies in coin shards, then assembled). Wall time about 2 hours 15 minutes (18:00 to 20:15
  UTC); the helper machines ran a daily record in 15 to 18 minutes, 092-01 (4h) in 25, a 1h record in 42 to 63.
- Each record's summary files are in `f9_forecast_scale/records/scalar/<id>/` (chart files, run.md, config, step 5
  and step 6 files, result); the windows' files stayed on the machines that ran them.
- **The proof** (option off): 074-01's common record rerun with the changed engine, every file identical to the
  committed one (`proof.json`: chart files, 465 window metrics, step 5 and step 6 results).
- **An error found and corrected during the run:** the first scalar multiplied every target by k. Three strategies
  raise a component to a power after standardising it (`signed_power`, exponent 3: 030-03, 018-05, 011-01.b2), so
  their forecast moved by about k cubed. Corrected (target x k^(1/3)); their three records made again. One step 5
  change seen with the wrong target (011-01.b2 confirmed → inconclusive: more than half its cases at the cap, so its
  supporting check's upper half was empty) disappeared with the right one.
- `part2.py` reads the records before (committed) and after: per strategy, the portfolio at v8's weights, and today's
  rules (`orchestration/combine/helper/update.py`, `select`) on v8's 122 candidates through a scratch mirror of the
  records (nothing written in `orchestration/combine`). `part2.json`.

## The measures
**Per strategy** (forecast on the bars it speaks; step 5: status and its statistic; step 6: status):

| Strategy | k | Average before → after | At the cap before → after | Step 5 before → after | Step 6 |
|---|---|---|---|---|---|
| 077-01.b1 | 0.67 | 15.0 → 11.0 | 26 % → 8 % | confirmed 2.42 → confirmed 2.42 | profitable enough, unchanged |
| 074-01.b1.d2 (target 2.5) | 0.98 | 10.2 → 10.1 | 6 % → 5 % | confirmed 2.21 → 2.21 | not profitable enough, unchanged |
| 026-04 (1h) | 0.91 | 11.0 → 10.5 | 28 % → 26 % | confirmed 5.52 → 5.49 | not profitable enough, unchanged |
| 031-01.g1.g1.g1.g3 | 1.51 | 7.4 → 10.0 | 8 % → 17 % | confirmed 2.55 → 2.79 | not profitable enough, unchanged |
| 067-02.b1.b1.d3 | 0.87 | 11.5 → 10.6 | 27 % → 21 % | confirmed 2.23 → 2.20 | profitable enough, unchanged |
| 030-03 (…d1) | 3.28 | 5.0 → 9.8 | 3 % → 32 % | confirmed 4.93 → 3.29 | not profitable enough, unchanged |
| 092-01.e1.e1.e1 (target 1) | 0.77 | 12.9 → 10.1 | 6 % → 1 % | confirmed 3.25 → 3.25 | profitable enough, unchanged |
| 031-01.g1.g1.g2.g1.d1 | 1.00 | 10.0 → 10.0 | 19 % → 19 % | confirmed 5.71 → 5.70 | profitable enough, unchanged |
| 031-01.g1 | 1.03 | 9.8 → 10.0 | 18 % → 19 % | confirmed 2.79 → 2.79 | not profitable enough, unchanged |
| 032-01 (…d2) | 1.08 | 9.5 → 10.0 | 14 % → 17 % | confirmed 4.25 → 4.19 | profitable enough, unchanged |
| 001-01 (…c1) | 1.02 | 9.9 → 10.0 | 15 % → 16 % | confirmed 7.53 → 7.00 | profitable enough, unchanged |
| 018-05.b1 (1h) | 7.03 | 4.4 → 9.5 | 9 % → 33 % | confirmed 6.09 → 4.79 | profitable enough, unchanged |
| 011-01.b2.b1.d1 | 1.11 | 9.3 → 10.0 | 13 % → 16 % | confirmed 4.89 → 4.89 | not profitable enough, unchanged |
| 011-01.b2.b2…b1 | 1.08 | 9.7 → 10.0 | 32 % → 33 % | confirmed 5.28 → 5.35 | profitable enough, unchanged |
| 026-03 (1h) | 1.02 | 9.8 → 9.95 | 4 % → 4 % | confirmed 5.70 → 5.67 | not profitable enough, unchanged |

- **No verdict changes: 15 of 15 step 5 and 15 of 15 step 6 the same.**
- The averages go from 4.4–15.0 to 9.5–11.0. Partly on/off today (at the cap on a quarter of their bars or more):
  077-01 (26 %), 026-04 (28 %), 067-02 (27 %), 011-01.b2…b1 (32 %).
- Where the scale rises a lot, the forecast reaches the cap more often and step 5's statistic falls (018-05 6.09 →
  4.79, 030-03 4.93 → 3.29): bigger is less graded, not more right.

**The portfolio, v8's books and weights, at 20 % a year:**

| | Sharpe | Yearly | Worst fall | Largest shares of the risk |
|---|---|---|---|---|
| before (committed records) | **2.068** | +41.4 % | 15.6 % | 001-01 24 %, 018-05 20 %, 032-01 15 % |
| after (measured scalar) | **1.943** | +38.9 % | 15.2 % | 018-05 27 %, 001-01 21 %, 032-01 14 % |

**Today's rules on v8's 122 candidates** (the 15 records before or after; the other 107 unchanged; today's rules
admit 16 books on the committed records, not v8's 15: rule 2 changed after v8):

| | Books | Sharpe | Yearly | Worst fall | Change |
|---|---|---|---|---|---|
| before | 16 | 2.006 | +40.1 % | 16.8 % | |
| after | 16 | 1.962 | +39.2 % | 14.3 % | 018-05 out (rule 4: now related to 001-01 in a shared box); 031-01.g1.d1 (rebound grows with volatility) in |

074-01 and 092-01 keep their place and weight (0.2 and 0.0909) before and after.

## Reading: which outcome happened
**A for the verdicts, C for the portfolio.** The scale decides no verdict (A): all 30 step 5 and step 6 answers stay
the same. It moves the portfolio (C), but not by the two hand-set targets: 074-01 and 092-01 barely change (k 0.98
and 0.77), keep their verdicts, their place and their weight. What moves it is the default target 10 on 018-05 (an
average of 4.4 today because its plunge component is cubed: a dead zone). Brought to 10, 018-05 takes 27 % of the
risk at the same weight, and the portfolio loses 0.13 of Sharpe at v8's weights, 0.04 when the rules choose again
(018-05 then leaves, related to 001-01).

**The operator's question: did the hand-set targets help these strategies pass step 5 or 6, or win their place?
No.** With their targets replaced by the measured ones, 074-01 and 092-01 are confirmed by step 5 with the same
statistic (2.21, 3.25), get the same step 6 answer, and today's rules choose them at the same weight. What a scale
did decide was elsewhere: 018-05's small forecast (the default target with a cube) kept it unrelated to 001-01 and
gave v8 its better Sharpe.

## Recommendation
**Keep v8 on its current records; use the measured scalar only to replace step 3's guessed targets in new plans.**
- For the research, the measured scalar is safe and removes the guesses (73 configs): it changed no verdict on 15
  strategies.
- For the portfolio, a strategy's scale acts as a second weight. Bringing every scale to 10 moved risk to 018-05 and
  lowered the Sharpe (2.07 → 1.94 at v8's weights). How much risk each strategy should carry is the weights'
  question (rule 5, topic 66), and topic 66 found that giving rare or small strategies more money loses at equal
  risk. Changing the scale of the portfolio's strategies should go through that question, not through this one.
- Not to merge now: the speaking option (built, proven off, not used); the measured scalar in step 3's code (a new
  build: the operator's go).

**Untested:** the measured scalar on the unseen dates (the unseen test) and on the 107 other candidates; a scalar
re-estimated as records grow (it is fixed here, from the research's own records).

---

# Part 3: the measured scale built in step 3, for new plans (2026-12-07, night)
The operator's go (relayed by the designer): step 3 sets each forecast component's target by measuring it, for new
plans only; v8 and the existing records unchanged; on this branch, not merged.
- **The card first:** `03_test_plan/card.md`, "The forecast's scale" (the business definition, the rule, what the
  measure reads and why it cannot leak), field 9 (the `Scale:` line and `<plan id>_scale.json`), the storage, what the
  step does not do; `common/forecast.md`, point 3.
- **The code:** `03_test_plan/helper/forecast_scale.py` (the measure: the bot's own AdvancedStrategy, bar by bar, on the
  plan's coins, bar size and folds, every target at 10 and the cap lifted; k; targets 10 x k^(1/p)) and
  `make_test_plan.py --scale standard|measured` (default `standard`: today's behaviour). `run_idea` does not pass it yet:
  switching it on for runs is the operator's go.
- **The tests:** `03_test_plan/helper/test_forecast_scale.py` (6): the power of a component, the targets (a cube moves
  by k^(1/3), the plan's cap kept), the measuring config, k, on real data the measured forecast is k times the one at
  target 10 and averages 10 capped, and no bar after the plan's last window is fed to the strategy.
- **The proof** (`f9_forecast_scale/prove_step3.py`, `proof_step3.json`): two saved plans' model answers replayed in place
  of the model call, on the code before and after. Option off: 8 of 8 files identical. Option on: only the targets,
  one `Scale:` line per plan and the new `_scale.json` change. The measure's forecasts equal step 4's record on BTC (119
  of 119 bars).
- **Measured on the plans' own research data** (not the 25 portfolio coins): 074-01 k 0.33 (targets 3.30 and 3.30, where
  the model had 2.5 and 10: the guessed balance between its two components is dropped), 092-01 k 0.078 (target 0.78
  for the model's 1), 030-03 target 15.3, 018-05 k 11.3 (on 6 coins, 7.0 on the 25).
