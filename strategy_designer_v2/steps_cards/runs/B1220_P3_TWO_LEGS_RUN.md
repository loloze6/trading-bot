# P3 counts a flip's two legs (2026-12-20)

Branch `b1220-p3-two-legs`, from the working branch `ccr-6624e33e-aakrpv` at `da444b6fb8a`. The operator's go
(through the designer, 2026-12-20): "Yes plus the dev related to design agreed via our discussion". Times in UTC.

## State
- **Done:** the fix (`f3456cd5e4a`); proofs (a) to (e); the readers' check. Nothing running.

## What the check is for, in plain words
P3 (the live proof's third check, `live/proof/portfolio_proof.py`, `live_preparation/02_mock_mode.md`) asks: **does the
account earn what the strategies' records say it should**, each record × its weight, before trading costs on both
sides? Before costs because the account nets the strategies' orders per coin and so pays less than the records; so each
side's own costs are added back, and what is left must be rounding to the exchange's step.

## What was wrong
On a **flip** (a position going from long to short or back), the engine closes, then opens, and the record's trade
columns (`debug_execute_portfolio_rebalance.quantity`) keep **one leg**: the opening one. P3 priced the records' costs
from that quantity, so it **missed the closing leg's cost**. A strategy that flips often showed a before-costs gap that
was the check's own arithmetic: the stage 7 mock of v8 + an hourly strategy reading the other coins, +0.82 % over 30
days (356 flips; 11 % of its traded notional missing from the records' side). The account itself was right (its target
is the sum of the instances' positions, its order target − position within a step: measured 2026-12-20,
`NIGHT_20261218_MARKET_RAW_RUN.md`, P3 sections).

## The fix (the wiring in three lines)
- A record's traded quantity is now **its position's whole change**: |allocation after × value after − allocation
  before × value before| / close: the account's own reading of an instance's position (`live/instance.py`, `_read`).
- One rule for every trade (no case for flips): on every trade that is not a flip it equals the logged quantity
  (exactly on most, within 5 basis points on the others: 3,302, 3,307 and 540 trades of three mocks measured).
- The cost formula is unchanged: quantity × filled price × fee + quantity × |filled price − close|.

## The proof
| # | What | Before (`da444b6fb8a`) | After (`f3456cd5e4a`) |
|---|---|---|---|
| a | the failing mock (`stage7_market_mock`: v8_12coins + 135-02 + the 1h strategy reading the other coins, 30 days on Kraken's own candles), P3 before costs: residual daily max / cumulative (pass: 0.0005 / 0.5 point) | 0.000823 / +0.82 % **FAIL** | **0.000243 / +0.025 % PASS** (the full replay proof: P1 204 of 204, P2 0.500, PASS) |
| b | the passing runs, P3 before costs | own-price 1h: 0.000182 / +0.0146 %; plain v8: 0.000061 / +0.0059 % | own-price 1h: 0.000182 / +0.0158 %; plain v8: 0.000061 / +0.0060 % (both PASS) |
| b | P3 after costs (shown, not a pass): the three runs | +0.1095 %, +0.1250 %, +0.0483 % | unchanged |
| c | the stage 5 rehearsal (v8_24coins, 538 USD, the 98 days before 2026-12-08; P3 before costs, stage 5's tolerance 0.0001 a day / 0.5 point) | 0.000043 / +0.0174 % PASS | **0.000043 / +0.0095 % PASS**; 16 flips, 6,507 of 2,125,754 USD traded (record units) now counted; after costs unchanged (+0.5595 %, shown) |
| d | the bot's suite at the head (`cd trading-bot && VENV -m pytest -q -n 3`) | 1,971 passed (the designer, at `da444b6fb8a`) | **1,971 passed**, 8 skipped, 0 failed |
| e | the live proof tests (`tests/test_live*.py`, `test_proof_rounding.py`) | | **84 passed** |

## Does anything else miss a flip's closing leg? (the readers' check)
| Reader | Reads | Exposed |
|---|---|---|
| P3 (`live/proof/portfolio_proof.py`) | the records' trade columns | **was**: fixed here |
| step 6's profitability (`06_profitability/helper/check_profitability.py`), the chart files (`04_backtest/helper/chart_files.py`), step 7's analysis and its recorded cost (`07_common/helper/analyse.py`) | the engine's trades log (`trades.json`) | no: the engine records both legs there (`execution_handler`: `record_trade` on the close and on the open) |
| step 5's verdict (`05_verification/helper/make_verdict.py`), step 7's analysis | the bars, with `debug_execute*` excluded by rule (`common/backtest_record.md`: "do not use ... other `debug_*` columns") | no |
| the coin choice (`live_preparation/coin_choice/helper/measure.py`, `backtest.py`) | turnover from the position's day-to-day change | no (a flip is its whole change) |
| the reasoning layer, combine, the judge | no trade quantity | no |
The engine's money is right (the balance is updated on both legs); only the record's trade columns keep one leg. No
measured case besides P3, since no other reader uses those columns.

## Risk
Low: the check reads differently, the bot does not trade differently. P3's numbers move by at most 0.0012 point on
runs without flips (b). A record without a trade gives 0 as before.

**Proof (c), how:** `live_preparation/06_live/rehearsal_fixed_candles.py` (on master) reads its fixed candles from a folder
given as an argument; that folder is not in git (no candles folder on master). The same rehearsal was run once here
(the same portfolio, money, 98 days and launch time) on Kraken's public candles (scratch `rehearsal.py`, 933 s), and P3
read on that one session with the check before the fix (the file at `da444b6fb8a`) and after it: the fix changes the
check, not the run, so one session gives the before and after.
