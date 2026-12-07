# T67 (2026-12-07): forecast range analysis, and progressive entry against allocation steps (measure, topic 67)

Dispatched by the operator, 2026-12-07: "assess if a forecast analysis step would be beneficial and at which
granularity: strategy, currency, ... (see if we can reuse the trades json and forecast analyzer)", and "perform
extended analysis on past recent results and share observations and standard, reusable improvements. It is not really
about weak forecasts paying or not, but forecast range analysis and comparison of transitional entry versus allocation
steps." No model call, no engine run, no shared code changed: the common records exist. Scripts and json:
`t67_forecast_ranges/` (`bars.py` reads a book, `ranges.py` the ranges, `steps.py` the test).

## Purpose
Two questions:
1. **Does the result per unit of position depend on the forecast's range, and at which granularity (strategy, coin,
   portfolio) is that pattern stable?** If it is, a forecast analysis step has something to show; if only at one
   granularity, that is where it belongs.
2. **Do positions that follow the forecast continuously ("progressive", today) earn more, at equal risk, than
   positions set in a few steps?**

## Expected outcomes (from topic 67's "Why it matters", written before; the schemes fixed before the test was run)
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| 1 | Weak forecasts carry no edge (range 0-5 earns 0 or less per unit) | ranges, by year | a dead zone would lower risk at no cost; small orders removed by design |
| 2 | Weak forecasts earn, in proportion to their size | return per unit rising with the range | progressive stays; rounding is a cost to keep small |
| 3 | Steps earn as much as progressive, with fewer orders | steps test, by year | steps could replace progressive for the live bot |
| 4 | The pattern is stable at one granularity only | the two halves of the history | the analysis belongs at that granularity, and decides nothing below it |

## The measure
- **Records:** each book's common record (25 coins, every window, `chart_bars.csv.gz`), v8's 15 books at their
  weights, v20's 17, and the 19 paying books of `loop20261203b` and `loop20261206`. Costs are in (the records are net).
- **The forecast range of a bar** is the *effective forecast* of the position held over it:
  |e| = 10 × |position| ÷ the volatility factor (the factor rebuilt from the coin's closes and the config's sizing
  block, as `strategies/registry.py` computes it). Check: where the strategy speaks, e ÷ the recorded forecast has a
  median of 1.000 (±0.002) on 13 of v8's 15 books; on the two others (032-01, 018-05) the holding rule often keeps a
  bet larger than the bar's lower forecast (e above the forecast), and 018-05 also reshapes its forecast with
  `signed_power`. Why not the
  recorded forecast: **on 6 of v8's 15 books the recorded forecast is 0 on more than half of the held bars** (up to
  98 %), because the holding rule keeps a bet after its signal bar (`common/forecast.md`, point 7). Binned by the
  recorded forecast, those positions would all fall in the "0" range.
- **Ranges:** 0-5, 5-10, 10-15, 15 and over (the analyzer's edges, both sides together). The portfolio: the coin's
  combined position (its books at their weights) as a share of its normal position (the coin's mean absolute combined
  position on its active days): under 1/3, 1/3-2/3, 2/3-1, 1-1.5, 1.5 and over.
- **Per range:** the return per unit of position per day held (bps; the position is volatility-scaled, so this is a
  return per unit of risk), the hit rate, the share of the result, the share of the risk (the range's part of the
  variance).
- **Stability:** by calendar year, and between two halves (2016-2020, 2021-2026): the correlation between halves of
  the cells' return per unit, and of their *own shape* (the cell less the range's common level and less the unit's own
  level: what a per-strategy or per-coin table would add beyond the shared pattern).
- **The steps test** (`steps.py`, the schemes fixed before running it, applied to every book alike on |e|, sign
  kept, the volatility factor applied every bar as today): P progressive; D5 0 under 5, progressive above; H 0 under 5,
  half (5) from 5 to 10, full (10) from 10; Q steps of 5 rounded down (0, 5, 10, 15, 20); B on/off (10 whenever a bet is
  held). Added after the first reading, when the orders did not fall: Hf and Bf, H and B with the position set when the
  level changes and then kept (no re-sizing in between, the fewest orders). Book returns rebuilt as position held ×
  coin return − the book's own cost per unit traded (0.11 % to 0.19 %, measured on its record) × units traded.
  Portfolio as `combine` (rule 6) and `f5_sizing/rounding.py` (one multiplier to 20 % a year per scheme). Kraken units:
  `f4_coin_choice/live_history.json` steps, `rounding.py`'s method, 500 and 2,000 USD on 25 coins.

## What exists today (question 1 of the brief)
| What | Where | Holds | Usable as it is? |
|---|---|---|---|
| `ForecastAnalyzer.analyze` (the Excel workbook) | `trading-bot/performance/forecast_analyzer.py`, called by `core/backtester.py` only with `human_reports` on | trades in memory (entry and exit forecast, net P&L in USD) | **No**: needs the engine's trade objects; research runs do not write it |
| `calc_range_metrics` (its bins) | called by `reporting/run_artifact.py` for every window | each window's `metrics.json` → `forecast_bins`: per entry-forecast bin, trades, hit rate, net P&L in USD | **Yes**, already run on every coin-window of every record (research and common). Summed over windows it equals a join of the trades with their entry forecast (v8 book 031-01.g1.g1.g1.g3: 862/1,338/669/772 trades per bin, against 857/1,335/667/769 by the join; same hit rates) |
| Trades with the forecast at entry and exit | the bot's own runs: `results/runs/<id>/trades.json` (`entry_forecast`, exit fields, net P&L) | | **Yes** for the bot's runs; the research's records do not keep it |
| Trades without the forecast | `chart_trades.csv.gz` (entry and exit times, prices, net return %), `trade_diagnostics.json.gz` (MAE, MFE, exit reason) | | joined to `chart_bars.csv.gz`'s forecast at the entry bar: 3,628 of 3,641 trades matched |
| Bars with forecast, position, value | `chart_bars.csv.gz` of every record (committed for confirmed or paying books) | | **Yes**: the source used here |
| The forecasts' distribution | each window's `forecast_distribution.csv` (bars per regime and bin) | | yes, counts only (no result) |

**Limit of the analyzer's view for our books:** it bins a *trade* by the forecast at its *entry*, in USD. Our positions
are re-sized every bar (the volatility factor: the position changes on about 99 % of held bars) and held by the holding
rule after the signal; a trade's entry forecast does not say what size was held, and USD P&L mixes the size in. The bar
view (return per unit of position, by effective forecast) is the measure that matches how a forecast becomes a position.

## Observations (question 2)
### Every granularity: the return per unit rises faster than the forecast
v8's books pooled at their weights (per unit, position-days weighted):
| Range | Mean strength | bps per unit-day | Hit rate | Share of result | Share of risk |
|---|---|---|---|---|---|
| 0-5 | 3.2 | +3.0 | 49.2 % | +0.4 % | 0.9 % |
| 5-10 | 7.4 | +11.0 | 49.7 % | +4.9 % | 6.3 % |
| 10-15 | 12.3 | +23.8 | 50.1 % | +16.3 % | 16.9 % |
| 15+ | 19.3 | +54.3 | 50.3 % | +78.3 % | 76.0 % |

The 19 recent books pooled: −7.1, +3.8, +13.8, +38.3 bps (hit 48.8 % to 51.9 %); result shares −1.5 %, +2.4 %, +11.6 %,
+87.5 %.
- The forecast six times as strong (19.3 against 3.2) earns about **18 times as much per unit**; a forecast in
  proportion to the expected move would earn 6 times. Stronger forecasts are worth more than their size says.
- The **hit rate is flat (about 50 %) in every range**: the forecast's strength tells the size of the move, not how
  often it is right. A hit rate per range (the analyzer's main column) shows nothing here.
- **Weak forecasts (0-5)** hold 18 % (median; 0 % to 43 %) of a v8 book's held bars, and bring a median +0.6 % of its
  result (−5.8 % to +5.5 %) for 0.8 % of its risk. On the recent books: 20 % of bars, −0.9 % of result; their 0-5
  range loses on 11 of 19.

### Per strategy (bps per unit-day, by range; v8)
| Book | Bar | Recorded forecast 0 while held | Bars in 0-5 | Result in 0-5 | 0-5 | 5-10 | 10-15 | 15+ |
|---|---|---|---|---|---|---|---|---|
| 077-01.b1 choppy-agitated-width-graded-rebound | 1d | 0 % | 1 % | −0.4 % | −361 (4 bars) | +7 (60 bars) | +21 | +130 |
| 074-01.b1.d2 run-break-fade-steep-slide | 1d | 0 % | 16 % | +0.6 % | +3 | −11 | −3 | +70 |
| 026-04 heavy-weekend-falls-continue | 1h | 92 % | 18 % | +1.0 % | +55 | +145 | +136 | +349 |
| 031-01 volatile-down-day-next-day-rebound | 1d | 0 % | 37 % | +0.2 % | +2 | +27 | +88 | +147 |
| 067-02 calm-choppy-month-rise-continues | 1d | 10 % | 18 % | +0.9 % | +6 | −4 | +17 | +39 |
| 030-03 heavy-volume-bottom-close-rebound | 1d | 2 % | 43 % | +1.6 % | +10 | +48 | +75 | +170 |
| 092-01 long-run-pause-continues | 4h | 94 % | 0 % | – | – | +26 | +29 | +62 |
| 031-01 thursday-rise-into-weekend | 1d | 50 % | 22 % | +3.0 % | +35 | +34 | +56 | +109 |
| 031-01.g1 weekly-gains-carry-into-saturday | 1d | 0 % | 22 % | +5.5 % | +58 | +43 | +42 | +88 |
| 032-01 calm-chop-continuation-lean | 1d | 37 % | 20 % | −5.8 % | −14 | +5 | +13 | +20 |
| 001-01 high-rsi-trend-continuation | 1d | 0 % | 26 % | +0.4 % | +3 | +15 | +24 | +70 |
| 018-05 plunge-in-uptrend-rebounds | 1h | 60 % | 18 % | +0.2 % | +1 | +3 | +8 | +42 |
| weekend-reversal-in-rising-volatility | 1d | 50 % | 23 % | +3.1 % | +20 | −0 | +56 | +73 |
| turbulent-weekend-fall-rebound | 1d | 66 % | 18 % | +3.2 % | +47 | +41 | +53 | +72 |
| saturday-continuation-with-weekly-trend | 1h | 98 % | 16 % | −1.8 % | −11 | −2 | +12 | +97 |

The recent books' table is in `t67_forecast_ranges/ranges.json` (`recent_strategies`). Counts:
| | v8 (15 books) | Recent (19 books) |
|---|---|---|
| 15+ is the best range per unit | 15 | 17 |
| 0-5 is the worst range | 7 | 12 |
| 0-5 loses | 3 | 11 |
| Book-years with 15+ above 0-5 | 104 of 142 | 113 of 157 |

**Found on the way:** two pairs of recent books are the same book: 047-01.b1 (`loop20261203b_r04`) and 034-01.b2.b1
(`r09`), and 107-01.e2.e1 and 107-03.e1.e2 (`loop20261206_r02`): identical configs, byte-identical records. The recent
books are 17, not 19.

### Per coin (v8's books on one coin, at their weights)
24 of 25 coins earn more per unit in 15+ than in 0-5; 0-5 loses on 13 of 25 coins.

### The portfolio (v8: coin by coin the books added up, then the mean over the coins)
| The coin's combined position | Coin-days | bps per unit-day | Hit rate | Share of result | Share of risk |
|---|---|---|---|---|---|
| under 1/3 of normal | 26.6 % | −25.6 | 46.7 % | −1.7 % | 1.3 % |
| 1/3 to 2/3 | 21.9 % | +10.8 | 49.0 % | +5.9 % | 5.2 % |
| 2/3 to 1 | 15.5 % | +20.9 | 50.0 % | +10.4 % | 9.6 % |
| 1 to 1.5 | 14.2 % | +26.5 | 49.3 % | +16.4 % | 16.0 % |
| 1.5 and over | 21.9 % | +59.6 | 51.1 % | +68.8 % | 67.7 % |
- A quarter of the active coin-days hold under a third of the normal position: they lose per unit in **9 of 11 years**
  and in both halves (−14 and −30 bps), but they are 1.3 % of the risk and −1.7 % of the result. Dropping them all would
  move the Sharpe by about +3 % at most (2.07 → about 2.13), within noise (±0.3); topic 66's rounding at 100 USD (2.07 → 2.14)
  is this effect and noise.
- 1.5 and over earns more per unit than under 1/3 in 10 of 11 years.

### Which granularity is stable
| Granularity | Correlation between halves (cells) | Same sign | Own shape between halves | Reading |
|---|---|---|---|---|
| Strategy, v8 | 0.19 (57 cells) | 77 % | **−0.09** | noise beyond the shared pattern |
| Strategy, recent | 0.17 (61 cells) | 59 % | **−0.61** | noise (reverses) |
| Coin, v8 | 0.60 (48 cells) | 85 % | 0.44 | some persistence, few cells (the newer coins have no first half) |
| Pooled / portfolio | 15+ above 0-5 in 11 of 11 years; the portfolio's order of ranges holds in both halves | | | **stable** |

**The pattern is shared, and stable only when the books are pooled.** A strategy's own range table, what step 5 or 6
would read, does not repeat from one half of the history to the other: a decision taken on it would fit noise.

## The comparison (question 3): progressive against allocation steps, at equal risk (20 % a year)
v8 (15 books); v20 (17 books) gives the same order.
| Scheme | Sharpe | Yearly return | Worst fall | Units traded per coin a year | 500 USD: held coin-days at 0 units | 500 USD: orders per coin a year | 2,000 USD: at 0 units | 2,000 USD: orders |
|---|---|---|---|---|---|---|---|---|
| The record (anchor) | 2.07 | +41.3 % | 15.6 % | 36.5 | 9.9 % | 149 | 2.2 % | 175 |
| **P progressive (rebuilt)** | **2.01** | +40.1 % | 15.8 % | 36.5 | 9.9 % | 149 | 2.2 % | 175 |
| D5 dead zone at 5 | 2.01 | +40.3 % | 15.7 % | 36.1 | 7.8 % | 141 | 1.3 % | 165 |
| H 0 / half / full | 2.02 | +40.3 % | 16.0 % | 39.1 | 6.2 % | 142 | 1.4 % | 165 |
| Q steps of 5 | 1.96 | +39.1 % | 15.8 % | 38.5 | 8.0 % | 143 | 1.3 % | 167 |
| B on / off | 1.88 | +37.5 % | 18.3 % | 39.7 | 6.7 % | 147 | 2.4 % | 171 |
| Hf 0 / half / full, set positions | 2.03 | +40.7 % | 15.0 % | 36.8 | 7.5 % | 141 | 2.2 % | 163 |
| Bf on / off, set positions | 1.89 | +37.8 % | 17.3 % | 37.0 | 9.8 % | 145 | 4.3 % | 169 |
v20: P 1.92, D5 1.93, H 1.94, Q 1.81, B 1.80, Hf 1.97, Bf 1.82.

Rebuilt against recorded: per bar the correlation is 0.93 to 0.9996 by book; at the portfolio the rebuilt progressive
gives 2.01 against 2.07 recorded (the rebuild ignores the drift of the allocation within a bar). Schemes are compared
with the rebuilt P, built the same way.

Stability (v8; years 2016 to 2026; per book, Sharpe of the book alone):
| Scheme | Years above P | Books above P | Mean change per book |
|---|---|---|---|
| D5 | 7 of 11 (each within ±0.07) | 4 of 15 | −0.008 |
| H | 4 of 11 | 4 of 15 | −0.015 |
| Q | 2 of 11 | 5 of 15 | −0.025 |
| B | 2 of 11 | 4 of 15 | −0.052 |
| Hf | 5 of 11 | 6 of 15 | −0.008 |
| Bf | 1 of 11 | 5 of 15 | −0.047 |

Reading:
- **On/off (B, Bf) loses in 9 or 10 of 11 years**, on both versions, and raises the worst fall (15.8 % → 17-18 %).
  That is what the ranges predict: equal sizes give the weak forecasts as much as the strong ones.
- **Q loses too** (9 of 11 years): rounding down to 5 shrinks the strongest positions relative to the others.
- **Dead zone and 0/half/full equal progressive**: ±0.03 Sharpe, no stable sign by year or by book. Cutting the weak
  range removes 0.4 % of the result and 0.9 % of the risk: too little to see.
- **Steps do not cut the orders:** 141 to 147 orders per coin a year at 500 USD against 149, even with set positions
  (Hf). A coin carries up to 15 books whose bets start and end on different days, so the coin's combined position moves
  almost every day whatever the scheme of each book. They lower the small positions: at 500 USD 9.9 % → 6-8 % of held
  coin-days rounded to 0.

## Which outcomes happened
| # | Outcome | Happened? |
|---|---|---|
| 1 | Weak forecasts carry no edge | **Partly**: per unit, 0-5 earns little (v8 +3 bps) or loses (recent −7 bps; the portfolio's small positions −26 bps), but it is under 1 % of the risk, so removing it changes nothing measurable |
| 2 | Weak forecasts earn in proportion | **No**: the return per unit rises *faster* than the forecast (×18 for ×6); the strong ranges carry the result |
| 3 | Steps earn as much, with fewer orders | **Half**: the steps that keep the top (D5, H, Hf) earn as much; none cuts the orders; flat steps (B, Q) lose |
| 4 | Stable at one granularity only | **Yes**: stable pooled (the portfolio); noise per strategy; per coin unclear (0.44 on 48 cells) |

## Step back (question 4): would a forecast analysis step help?
| Where | Granularity | Would it decide? | Verdict |
|---|---|---|---|
| Step 5 or 6 (one strategy) | strategy | no: its own range table does not repeat between halves (−0.09, −0.61) | **no step here**; at most a line in the record, deciding nothing |
| The portfolio's version (`combine`) | the portfolio, and the books pooled | **show**: the shared pattern (return per unit by range, by year), the weight of the small positions | **yes, as a read-out** |
| Live monitoring | the portfolio | **show**: the live table against the research's (is the forecast still worth more when stronger?) | yes, later (`live_preparation/`), from `trades.json` and the bot's positions |

What it reuses: the analyzer's bin edges (`calc_range_metrics`), the records' `chart_bars.csv.gz`, the configs' sizing
block, and this folder's `bars.py` / `ranges.py`. What it does not reuse as is: `ForecastAnalyzer.analyze` (trade
objects in memory; hit rates and USD per trade, which miss the re-sizing and the holding rule).

What a practitioner would take from the measure: the forecast scale is **not calibrated**: a forecast of 20 is worth
far more than twice a forecast of 10. Progressive entry is right in direction (bigger forecast, bigger position), and
the measure says that, if anything, the strong forecasts deserve *more* than their linear share, not the weak ones
less. Changing the mapping (e.g. a power above 1) is a sizing change chosen on this history: it would need its level
fixed by a rule, not by the best score, and its own test; not proposed here.

## Recommendation (one)
**Keep progressive entry; add no allocation steps and no dead zone. Make the forecast range table a standard read-out
of each portfolio version, at the portfolio's granularity, and never a per-strategy decision.** As a rule:

> **Forecast ranges are read where they are stable: the portfolio.** Each portfolio version writes, from its books'
> common records, the return per unit of position, the shares of result and risk, per range of the effective forecast
> (0-5, 5-10, 10-15, 15+; the books pooled at their weights) and per range of the coin's combined position (under 1/3 of
> normal to 1.5 and over), over the whole history and by year. It decides nothing. A change to how a forecast becomes a
> position (steps, a dead zone, a power) is tested only when the table shows the same pattern in each half of the
> history, with its levels fixed before the test; a strategy's own range table is not read for a decision.

Why: the pattern is shared and stable when pooled, and noise per strategy; the one change it could justify today (drop
the weak range) is too small to measure (under 1 % of the risk); the flat schemes lose in most years.

**What it would cost:** about half a day: a `ranges` helper beside `orchestration/combine/helper/` (this folder's
`bars.py` + `ranges.py`, about 250 lines, reading the records and configs; no shared code), a test on a small fixed
record, a section in the combine card and a `ranges.json` in each version's folder. Risk: none to the runs (it reads
finished records). Live monitoring: later, with `live_preparation/`.

**Next questions (not measured here):**
- The orders: about 150 per coin a year at 500 USD, whatever the scheme. The standard tool is a no-trade band on the
  coin's combined position (trade only when the target moves by more than a set share of the normal position); to be
  measured with topic 66's rounding.
- The calibration: whether a forecast mapping that gives the strong range more than its linear share holds on the
  final coins, with its level set by a rule before the test.
- The two pairs of identical recent books (one idea's config written twice under two names).

## Files
- `t67_forecast_ranges/bars.py`: a book's bars with the effective forecast (the one reader).
- `t67_forecast_ranges/ranges.py` → `ranges.json`: the range tables (per book, per coin, pooled, portfolio, by year,
  halves, the trades view).
- `t67_forecast_ranges/steps.py` → `steps_v8.json`, `steps_v20.json`: the schemes, by year and by book, the proof of
  the rebuild.
- Run: `VENV_PYTHON ranges.py`; `VENV_PYTHON steps.py` (about 1 minute each; a cache of the books' bars in
  `/tmp/t67_cache`).
