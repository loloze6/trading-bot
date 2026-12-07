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
