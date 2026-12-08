# Stage 5 build: the mock of the live portfolio on the unseen months, rehearsed (2026-12-08, branch `stage5-mock`)

(Written before the rehearsal, from the designer's brief of 2026-12-08. The reading is added below after the run.)

## Purpose
Live preparation, stage 5 (`live_preparation/05_mock_paper_trading.md`): before real money, see how the bot, as it will
trade, would have acted and earned on the months no research window covers (2026-09-01 to the day before the run), with
the final portfolio (`trading-bot/portfolios/v8_24coins/portfolio.json`) and the account's money (538 USD). The run
itself is launched on the operator's server by the hosting session; this session writes the card, builds the report
tool, writes the expected range, and rehearses the whole run here so the launch is one command with a known duration
and memory.

## How
1. The card rewritten as a specification (the six decisions of the operator, 2026-12-08; the pass written before).
2. The report tool `trading-bot/live/tools/run_report.py`: reads only a run folder's files, writes `report.md`; its
   tests; proof that nothing existing changes (it only reads).
3. The expected range for pass (b): v8's records on the 24 coins at the file's sizing, daily returns after the measured
   costs (the coin-choice tool's portfolio arithmetic, `live_preparation/coin_choice/helper/backtest.py`), every
   98-day stretch: return, Sharpe, worst fall (median, 10th and 90th percentiles, share negative), all years and from
   2022.
4. The rehearsal, exactly as on the host: `main.py run_portfolio --portfolio portfolios/v8_24coins/portfolio.json
   --mode mock --days 98 --start-value 538 --workers 1`, under `/usr/bin/time -v` (wall time, peak memory); then
   `live/proof/portfolio_proof.py RUN replay 0.0005 0.005`; then the report tool.
5. The launch sheet for the hosting session.

## Expected outcomes (state which happened)
- **E1, decisions:** P1, 360 of 360 records (15 strategies x 24 coins) identical on replay, as stage 2's mock (180 of
  180). Any difference is a defect of the bot, to be found before stage 6.
- **E2, positions and return:** P2 every coin within half a step; P3 before costs within 0.05 % a day and 0.5 point in
  total (`02_build.md`).
- **E3, profit:** inside the expected range's 10th to 90th percentile for 98 days (for reading only; no pass on it).
  Not known beforehand: could be outside on either side.
- **E4, duration and memory:** with one worker, hour by hour, 360 instances over 98 days plus their warm-up: of the
  order of one to three hours here (stage 2's hour-by-hour Test 2: 67 minutes for 180 instances over 16 months of bars
  built from hourly files); peak memory under the server's free 2.5 GB. If longer than this session can hold, part of
  it is run and the rest extrapolated, saying so.
- **E5, the cap and the stop:** the cap (3 x the account) may act on a few hours; the stop (40 % fall) is not expected
  to trip.
- **Kraken reachable from this container:** measured before writing this (the instruments list and an hourly chart
  answered).

## Reading (2026-12-08, after the run)
**What was run.** The launch sheet's three commands, here (4 cores, pinned venv): mock `stage5_rehearsal` (cut-off
2026-09-01 00:00, end 2026-12-08 00:00, 360 instances, commit d4ca1a7bf14), then the replay proof, then the report.
Raw files not committed (`trading-bot/live_runs/`); this reading and the expected range are the record.

| Outcome | Expected | Happened |
|---|---|---|
| E1 decisions | 360 of 360 | **360 of 360 identical** |
| E2 positions | within half a step | **0.500 of a step: pass, at its limit** |
| E2 return (P3) | 0.05 % a day, 0.5 point in total | **fail**, two causes below; neither the bot's |
| E3 profit | inside p10 to p90 | **+12.35 % (66.42 USD)**, Sharpe 2.82, worst fall 4.5 %: inside the range from 2022 (−4.0 % / +3.0 % / +27.9 %), above its median; holding the 24 coins −26.1 % (fall 49.8 %) |
| E4 duration, memory | 1 to 3 hours; under 2.5 GB | mock **52 min** (warm-up 31 min), **peak 1.69 GB**; proof 54 min, 0.92 GB |
| E5 cap, stop | cap a few hours; stop not tripped | **cap never acted** (leverage at most x0.76, mean x0.25); stop not tripped (worst hourly fall 5.5 %) |

**P3, cause 1: a defect of the proof, found by this run.** `portfolio_proof.py`'s `p3` computed rule 6 as each
record's return x its weight, without the coin's multiplier (size x coin scalar x correlation factor,
`Portfolio.multiplier`), which the account applies since coin scaling (03_coin_scaling.md). Every file proven before
had a multiplier of 1. Here about 1.9: account +15.03 % before costs against +7.98 %. **Fixed on this branch**: weight x
`Portfolio.multiplier(coin)` (3 lines). Proof it changes nothing where the multiplier is 1: a fixed input (mock
`p3proof_v8_12coins_3d`, v8_12coins, 3 days, recorded candles), `proof.json` before and after the change compared
byte for byte: **identical** (P1 180 of 180, P2 0.493, P3 0.4205 % against 0.4193 %, PASS, both times); bot tests
`test_live_portfolio.py` and `test_run_report.py` 51 of 51 passed; the full bot suite 1,820 passed, 16 skipped, 2
errors (two 30-second timeouts of `test_d146_register_read_feeds_only.py` while two proofs loaded the machine; that
file alone: 18 of 18 passed). The rehearsal's proof rerun with the fix: P1 360 of 360, P2 0.500, P3 15.03 % against
15.16 % before costs, daily at most 0.093 %: FAIL on the daily tolerance only (cause 2). The report, with this proof:
`stage5_mock/rehearsal_report.md`. Shared code: merging is the operator's go.

**P3, cause 2: rounding at 538 USD.** With the multiplier: +15.03 % against +15.16 % (0.13 point; pass 0.5), but 2 of 97
days above 0.05 % (2026-11-14 0.093 %, 2026-12-04 0.070 %). Measured: each coin's gap between target and position x
the hour's price move gives −0.0930 % and −0.0696 % on those days, the whole difference. At 22.42 USD a coin one unit
of BTC (0.0001 BTC: 5 to 8 USD over the period) or NEAR (1 NEAR: 2 to 3 USD) is a large share of the coin's money; the tolerance of `02_build.md` was set on
runs at 10,000 USD. Open for the operator (the card): recommended, P3 counts the measured rounding and checks the rest.

**Step back.** The bot decides exactly as the engine (360 of 360) and holds its targets; the only differences between
the account and the records' arithmetic are rounding, measured to the hundredth of a basis point. On the unseen months
the market fell 26 % (equal weight) and the bot made +12 % with a 4.5 % worst fall, above the median of what its
records expect from 2022: one stretch, read, not judged. What a practitioner would do next: launch the same on the host
(the launch sheet), decide P3's rule for small accounts, and carry the report into stage 6's daily reading.

## P3 with the rounding (branch `p3-rounding`, 2026-12-08, after the operator's decision)
The operator approved the recommendation ("Go for all"): P3 subtracts the rounding it can measure, then checks the
residual against a tight daily tolerance, one rule for any account size. Built in `live/proof/portfolio_proof.py`:
`rounding(session)` = each coin-hour's (position after the order − target) x the price's move over the next hour, from
the session's recorded candles, summed per day; P3's tolerances check `residual` = the account's day − the rounding −
rule 6's day; the raw difference is kept beside it. Without candles (backtest mode) nothing is measured and the residual
is the raw difference (verdicts unchanged there by construction). The report tool shows the residual. Tests:
`tests/test_proof_rounding.py` (a hand-built run whose account is rule 6 plus a known rounding: measured to the cent,
residual 0; without candles, residual = raw), 3 of 3; with `test_live_portfolio.py` and `test_run_report.py`, 54 of 54.

| Proof, rerun in full | Before (raw difference) | After (residual) | Verdict |
|---|---|---|---|
| Fixed input at 10,000 USD (`p3proof_v8_12coins_3d`, v8_12coins, 3 days; `0.0005 0.005`) | daily at most 0.0010 %, total +0.0012 point | daily at most 0.0009 %, total +0.0010 point; the rounding at most 0.0002 % a day | PASS before, PASS after; `proof.json` otherwise identical (P1 180/180, P2 0.493, every earlier P3 field), three fields added |
| The rehearsal at 538 USD (`stage5_rehearsal`; `0.0001 0.005`) | daily at most 0.093 % (2 days over 0.05 %), total −0.13 point | **daily at most 0.0043 %, total +0.017 point** | **PASS** (P1 360/360, P2 0.500) |

The tolerance written in the cards: 0.01 % a day (the residual's worst day here is 0.0043 %), 0.5 point in total.
The report with this proof: `stage5_mock/rehearsal_report.md`. Limit, stated: when the cap acts, the targets in
`coins.csv` are the capped ones, so a cap's scaling shows in the residual (it never acted here).
