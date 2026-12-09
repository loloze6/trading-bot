# Protect a stretched rise: does halving a position on a stretched coin cut the portfolio's worst fall more than its return? (2026-12-09; written before the measure)

Date: 2026-12-09, asked by the designer's session (session_012maTgWM76oDznqZN8sKFQE). MEASURE ONLY: a simulation on
finished records and daily closes; no backtest, no model call, nothing in `trading-bot/` changed, no component built.
Script and small outputs: `protect_stretch/`, run with a venv made from `trading-bot/requirements.txt`, on branch
`protect-stretch` (from `measure-rise-breaks`, whose `runs/rise_breaks/rise_breaks.py` it reuses).

## Why (the business question)
The operator (2026-12-09): "We do not need to predict a rise break, but lower the position (and possibly reduce the
gain, yes), protecting against a rise break." A protection is insurance: it costs some return in normal times and pays
when a rise breaks. It is worth it if it cuts the portfolio's worst fall proportionally more than its return: the size
follows the worst fall (`common/sizing.md`: max drawdown factor = accepted fall 40 % ÷ (2 × worst fall at the
factors)), so a smaller worst fall gives a bigger size and the return at the accepted fall can rise.
`RISE_BREAKS_RUN.md` found the worst days sit where the coin is stretched or its swing is rising (bigger moves both
ways). This run tests one protection on the stretch.

**The question: on the live portfolio, does halving every strategy's position while its coin is stretched in the
position's direction raise Calmar, on all years and on 2022-2026, and lower the worst fall at the factors?**

The operator's rule: a protection is a **component of a strategy** that lowers the forecast, and so the position;
never a hard-coded engine rule. Here it is only simulated on existing records; nothing is built.

## The words (fixed before measuring)
- **The portfolio:** the live file `trading-bot/portfolios/v8_24coins/portfolio.json` (15 strategies, 24 coins, its
  multipliers: size 0.9357, coin factors, correlation factor), after measured costs at 538 USD, as `rise_breaks.py`'s
  `Book` reads it (copied from `worst_falls.py`). **The baseline** (no protection) must reproduce
  `runs/stage5_mock/expected_range.daily.csv.gz` ("after measured costs") and the 21.38 % worst fall at the factors;
  checked first.
- **The stretch** of a coin at a close: (close − mean of its last 20 closes) ÷ standard deviation of its last 20 closes
  (the standard Bollinger measure: the 20 closes include that close; population standard deviation, as Bollinger
  bands use). Missing when fewer than 20 closes.
- **The previous close:** the close of the daily bar of day d−1 (Kraken daily bars are labelled by their open, 00:00
  UTC, and close at 23:59:59 UTC). The record's day d return runs from that close to the close of bar d.
- **The protection acts** on a strategy's coin-day when its position at the previous close is **long and the stretch
  at the previous close is above +2**, or **short and the stretch is below −2**. Then that strategy's part of the
  coin-day (its return, its recorded trades, its position) is multiplied by **0.5**. Otherwise by 1. Applied to every
  strategy of the portfolio, per strategy and coin. A coin-day with no position at the previous close is never scaled
  (the protection scales a held position).
- **The cost of the protection's trades:** when a strategy's scale on a coin changes from one day to the next while it
  holds a position at the previous close, the change × |position| is a trade, charged at the measured cost as
  `rise_breaks.py` does (`Book.daily`'s `extra`).
- **Sensitivity (reported only, never to choose):** the same with +1.5 / −1.5.
- **The measures** (each against the baseline, on all years 2016-01-02 to 2026-08-31 and on 2022-01-01 to 2026-08-31):
  - **Calmar:** yearly return (compounded) ÷ the deepest fall of the daily equity, peak to trough;
  - **the worst fall at the factors** (factors 2 and 3, as the file's `sizing_source` measured it on the common
    records' coins, `sizing.factors`) and **the size it gives** (40 % ÷ (2 × that fall));
  - **the yearly return at the accepted fall:** the portfolio rerun with its size replaced by the size the protected
    portfolio's own worst fall at the factors gives (the multipliers × new size ÷ 0.9357; only factor 4 recomputed);
  - **Sharpe:** mean daily return ÷ its standard deviation × √365;
  - **the share of days the protection acts:** of the strategies' coin-days with a position at the previous close,
    the share scaled; and the share of portfolio days with at least one position scaled;
  - **the 5 deepest falls**: the baseline's 5 deepest distinct falls (peak to recovery, or to the end), each with its
    depth; and the protected portfolio's deepest fall inside the same dates.

Why this can't leak: the stretch of day d is computed from closes up to bar d−1 (shifted one day); the position it
reads is the record's position at that same close; the scale is decided before day d's return; nothing is fitted.

## Expected outcomes (written before the numbers)
| # | Outcome | Shown by |
|---|---|---|
| (1) It protects | Calmar higher on all years AND on 2022-26, and the worst fall at the factors lower. Then a candidate component for the research to build and judge properly |
| (2) It does not | Calmar not higher on either span. Said: whether it cut return more than fall |
| (3) Mixed | anything else (Calmar higher on one span only; Calmar higher but the worst fall at the factors not lower; or the reverse) |

**What we expect most (before the numbers): (2), leaning (3).** `RISE_BREAKS_RUN` section 4: on the days the coin is
stretched (its 20-day return in the top fifth), the strategies' mean return is **higher** (A +34 to +45 bps against +11
to +27), the bigger losing days coming with bigger winning days. Halving there should cut gain at least as much as loss;
the worst falls may still shrink a little if they start from stretched coins (2018, 2022). A +2 stretch is rarer than
a top fifth (a few % of days), so the effect on anything should be small.

## What this cannot show (written before)
- **A daily-close simulation:** the two hourly strategies (028-04, 018-05) are scaled from the position at the daily
  previous close for the whole day; a real component would act at each hour, through the forecast.
- **The cap (3 × the account) and the safety stop are not modelled** (as `expected_range.py`).
- **One fixed setting** (±2, half), plus one variation for sensitivity; no tuning.
- **The worst falls are few:** the deepest falls are a handful of episodes; a change in one of them moves Calmar.
- Only factor 4 is recomputed; a real rebuild would also recompute the coin factors and the correlation factor.
- A position opened at full size on day d−1 and halved at that close is charged one extra trade; a real component
  would open it at half size directly (a slight overcharge).
