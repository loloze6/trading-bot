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

## Reading
(after the run)
