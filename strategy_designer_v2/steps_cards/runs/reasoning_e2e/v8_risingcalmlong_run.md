# Research run on the reasoning layer's direction: rising calm, long (campaign v8, night of 2026-12-16)

Purpose, plan and expected outcomes: `../REASONING_E2E_NIGHT_RUN.md` (written before the launch).
The direction: `reasoning/theme/v8_run/rising-calm-long.theme.txt`, box "rising calm, long"; the chain that wrote
it: `reasoning/why|need|how|box/v8_run/`.

## Results
(The run's session, 2026-12-16; branch `v8_risingcalmlong_run`. Launched as written, budget 40 USD, `--data-use 2`,
`--target-box "rising calm, long"`.)

**In one line:** the run stopped on its budget (41.38 of 40.00 USD) after 34 ideas; 8 are real and paying (step 5
confirmed, step 6 profitable enough); **the judge's `add` on the live v8 says "does not help" for all 8**: each lowers
the return at the accepted fall, on all years and on the judge part. No major improvement, no gain.

### The brief step 1 wrote (133, `01_brief/briefs/133_rising-calm-down-volume-distribution.md`)
> ---
> instruments: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ
> regime: rising calm
> side: long only
> ---
> In a rising, calm market, the way a coin's recent volume divides between its up days and its down days separates the days before it rises from the days before it falls. While most of the volume trades on up days, the next days lean upward. When the volume shifts toward down days, falls follow, even though price still sits above its long mean and the swings are still quiet.
>
> The reason, which is mine and not from a source, is distribution. In a calm uptrend, large holders who want to take profit cannot sell all at once without breaking the calm they are selling into. So they sell in pieces, mostly on days that already slip, where their orders blend in. Steady trend buyers keep lifting price on light up days. The result is a quiet shift: price barely changes, but turnover moves to the down side. That lean is a footprint of supply building before it overwhelms the buyers. The opposite lean, volume crowding into up days, shows buyers still adding, and the trend's drift goes on.
>
> This information is about where volume sits by day direction. It is not the day's close location, the size of past moves against the usual swing, the depth of pullbacks or down runs, or volume against its own average, which are what the existing strategies read.
>
> The theory is wrong if, in rising calm markets, a coin's next-day falls are no more frequent or deep after volume has leaned toward down days than after it has leaned toward up days. It is also wrong if that lean adds nothing once price's own recent path is known.

### Counts
| | Ideas tested | Step 5 confirmed | Step 6 profitable enough | Real and paying |
|---|---|---|---|---|
| The run's own brief (133) and its follow-ups | 21 | 6 | 18 | 6 |
| Taken from other runs (in the box) | 7 (6 from `loop20261206_r02_run`, 1 from `night20261210_c2a_run`) | 1 | 7 | 1 |
| This run's follow-ups of taken ideas | 6 | 1 | 5 | 1 |
| **Total** | **34** | **8** | **30** | **8** |

- Turns: 38. Four turns stopped at step 3 (missing components); the `components` step built them (4 components, below)
  and each idea was then tested (counted once in the 34).
- Step 5: confirmed 8, inconclusive 14, no effect 11, mismatch 1. Step 6: profitable enough 30, not profitable
  enough 4.
- The unseen test: not run (data use 2: `run_idea/card.md`); the common record (25 coins, 391 coin-windows) was made
  for each of the 8. On it, 6 read "confirmed" again and 2 read "inconclusive" (133-02.e1, 107-02.e2.e1.e1.e1).
- 133-01.e1 and 133-02.e2.e1 have identical common records and identical judge rows: the same strategy found twice.

### The judge's `add` on the live v8 (`reasoning/judge/helper/judge.py`, change kind "add")
The 8 finds were already candidates of the register's version v32 (built by the run's own `update.py` calls); no
rebuild was needed. Change and result files: `reasoning/judge/v8_risingcalmlong_run/`. Reference ("none", v8 today):
return at the accepted fall 0.4449 a year (all years), 0.2647 (judge part); Calmar 2.563; worst fall 17.36 %. Each
candidate trades on 19 coins (its records on the portfolio's coins).

| Find (step 5) | Common record folder | Accepted-fall return, all years | Judge part | Calmar | Worst fall | Acts | Verdict |
|---|---|---|---|---|---|---|---|
| 133-01.e1 (+2.34) | `04_backtest/v8_risingcalmlong_run/common/backtests/133-01.e1_up-day-volume-intensity-tilt_1d` | 0.4393 | 0.2531 | 2.570 | 17.09 % | 2.37 % | does not help |
| 133-02.e1 (+2.05) | `04_backtest/v8_risingcalmlong_run/common/backtests/133-02.e1_volume-lean-next-day-drift_1d` | 0.4206 | 0.2445 | 2.419 | 17.39 % | 1.52 % | does not help |
| 133-02.e2.e1 (+2.34) | `04_backtest/v8_risingcalmlong_run/common/backtests/133-02.e2.e1_volume-lean-ten-day-drift_1d` | 0.4393 | 0.2531 | 2.570 | 17.09 % | 2.37 % | does not help |
| 133-02.e2.e2 (+2.39) | `04_backtest/v8_risingcalmlong_run/common/backtests/133-02.e2.e2_volume-backed-rise-continues_1d` | 0.4223 | 0.2440 | 2.438 | 17.32 % | 2.40 % | does not help |
| 133-03.e2.e1.e1 (+2.42) | `04_backtest/v8_risingcalmlong_run/common/backtests/133-03.e2.e1.e1_unusual-up-volume-share-short-lift_1d` | 0.4157 | 0.2415 | 2.400 | 17.32 % | 1.48 % | does not help |
| 133-03.e2.e2.e1.e2 (+2.84) | `04_backtest/v8_risingcalmlong_run/common/backtests/133-03.e2.e2.e1.e2_lean-versus-usual-ten-days_1d` | 0.4339 | 0.2532 | 2.519 | 17.23 % | 2.14 % | does not help |
| 107-02.e2.e1.e1.e1 (+2.08, taken) | `04_backtest/v8_risingcalmlong_run/common/backtests/107-02.e2.e1.e1.e1_calm-twenty-day-straightness_1d` | 0.4130 | 0.2350 | 2.371 | 17.42 % | 2.16 % | does not help |
| 126-02.e3.e1.e2.e1 (+4.71) | `04_backtest/v8_risingcalmlong_run/common/backtests/126-02.e3.e1.e2.e1_volume-burst-next-day-lift_1d` | 0.4282 | 0.2494 | 2.469 | 17.34 % | 0.56 % | does not help |

Seen, not explained: the reference here is 0.4449 a year at the accepted fall; the night's plan quotes v8 at "about
77 % a year at a 20 % fall". I do not know which frame each number is in; the "major" threshold (+5 points) was fixed
against the 77.

### USD by step, time, failures
| Step | USD |
|---|---|
| step 1 (brief) | 0.53 |
| step 2 (ideas) | 0.04 |
| step 3 (plans) | 8.62 |
| step 4, 6, common records (code) | 0.00 |
| step 5 (verdicts) | 6.44 |
| step 7 (lines) | 20.47 |
| `components` (4 built, 1 cut short and undone) | 5.29 |
| **Total (loop's count)** | **41.38** |

- Time: 00:37 to 13:31 UTC (12 h 54 min wall; 10.9 h of step time in `run_idea`'s table).
- Components built (standing go 2026-11-17; committed on this branch, not merged): `UpDayVolumeShareComponent`
  (form "change", extended), `BelowAverageAgitatedAgeComponent` (form "youth", extended),
  `UpDownMeanVolumeRatioComponent` (extended), `VolumeWeightedMinusMeanReturnComponent` (new). Records:
  `components/builds/`.
- Failures: none of a step. The session's background-task limit (2 h) stopped the run six times (02:37, 04:39, 06:41,
  08:40, 10:41, 12:42 UTC); each time it was restarted with the same command and resumed with brief 133 (no second
  brief: `run_brief/v8_risingcalmlong_run/journal.jsonl`, "skipped: its output exists"). Each stop cut the idea in
  progress; the loop resumed it ("its run was stopped before it finished"). One stop cut a component build: the
  `components` step undid it and built it again (1.26 USD lost).

### Reading (against the expected outcomes)
- Outcome 3 (the long side has a better chance; a find passing steps 5 and 6 is rare): the long side found 8 real and
  paying strategies, more than expected. Outcome 4: no major improvement, and no gain either: the check's first
  reading ("stronger") fails for all 8, so its second and third readings (the why chain rerun, combine's admission) were
  not run.
- 6 of the 8 read the brief's own information (where volume sits by day direction); every one, added to v8 with rule 5's
  weights, lowers the return at the accepted fall by 0.6 to 3.2 points a year. Not measured here: whether they lower
  the portfolio's exposure before the market's falls (the need's number) at all, which is what the chain asked for.
