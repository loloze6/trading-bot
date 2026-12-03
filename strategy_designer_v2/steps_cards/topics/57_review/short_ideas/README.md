# Short ideas, a picture (2026-12-03)

The run file (purpose, words, expected outcomes written before the numbers, the reading): `../../../runs/SHORT_IDEAS_PICTURE_RUN.md`.
Readings of committed files only: no backtest, no model call, no card or code of a step changed, no final coin.

| File | What |
|---|---|
| `sides.py` | Q1: every tried record's side read from its committed `forecast_distribution.csv` (short bar: forecast ≤ -5; long: > +5; short ≥ 80 % of them, long ≤ 20 %, both between), with step 5, step 6, v8 and the regime its plan names |
| `sides.csv.gz` | its output: 1,641 records (1,548 before the night, the night's 93) |
| `rebuild.py` | Q2: a night record's daily positions rebuilt from its committed trades on the coin's price file (no cost), written as a scratch chart file that `regime_or_strategy.py --record` reads unchanged |
| `night_losses.py` | Q2: the tool's split, summed by run, box (regime at the previous close x side), target box or not, held or late label; the coins' own drift by box |
| `night_losses.json` | its output (no dates) |

**The rebuild's proof:** on 92 of the 93 night records (the 93rd, `094-01.g1…_4h`, has no committed trades), the
rebuilt return per coin and window against the engine's: median gap 0.0 points, correlation 0.94 (lowest record) to
0.99 (median 0.986). Before a fix (sizes from trades with a move under 0.5 %, capped at 2) five records were below 0.75.

**Limits:** the side counts bars, not money; positions under 5 forecast points are not counted. The rebuilt returns
leave out costs. Records are counted once per run (a replay counts again); the unique-idea counts are given beside.
Two of v8's 15 books (`paying_rerun_run`, 001-01… and 018-05…) have no step 5 verdict in their own run, so they are
not in the "tried" counts.
